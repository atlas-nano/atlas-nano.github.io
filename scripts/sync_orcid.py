#!/usr/bin/env python3
"""Sync publications from an ORCID record into a Hugo Blox site.

For every work on the ORCID record that has a DOI and is not yet on the site, write
content/publication/<slug>/index.md in the same front-matter format as the existing entries,
taking authors, journal, date and abstract from Crossref (ORCID rarely carries full author lists).

Lab members are linked automatically: an author whose name matches any entry in a profile's
`authors:` alias list (content/authors/<Folder>/_index.md) is written with that profile's
display `title`, so Hugo puts the paper on that person's page. Add new spellings to the
profile's `authors:` list, not to this script.

New entries are tagged with `research_areas` (the Research page's short names) by matching each area's
`keywords` against the title and abstract: up to three areas, most matches first. The areas and keywords
are read from content/research/index.md (built-in copy below until that page exists). Auto-tags are listed
in the summary for checking; a paper with no match is left untagged.

Existing entries are never rewritten, except that --normalize-authors also swaps alias spellings
in their `authors:` lists for the display name (e.g. "T. A. Pascal" -> "Tod Pascal").

Usage:  python scripts/sync_orcid.py --orcid 0000-0003-2096-1143 [--normalize-authors] [--dry-run]
Writes a summary to stdout (and to $GITHUB_STEP_SUMMARY when set). Standard library only.
"""
import argparse, difflib, html, json, os, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request

UA = 'atlas-site-orcid-sync/1.0 (Hugo Blox publications sync)'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PUB = os.path.join(ROOT, 'content', 'publication')
AUTH = os.path.join(ROOT, 'content', 'authors')
RESEARCH = os.path.join(ROOT, 'content', 'research', 'index.md')

# Fallback for research-area tagging when content/research/index.md is absent (same short names and keywords).
AREAS_FALLBACK = [
    ('Liquids', ["entropy", "free energ", "phase diagram", "finite concentration", "two-phase thermodynamic", "liquid water", "of liquids", "thermodynamics of"]),
    ('Interfaces', ["nanoparticle", "ligand", "isocyanide", "quantum dot", "au(111)", "peptide", "aggregation", "biosensing", "dendrimer", "dna", "glycosylase", "protein", "endothelial", "nanocrystal", "graphitic", "graphene", "hydrophobic", "confine", "air–water", "air-water"]),
    ('E-Chem', ["electrode", "electrodeposition", "double layer", "solid/liquid", "solid–liquid", "catal", "water splitting", "hydrogen evolution", "batio3", "batio₃", "barium titanate", "ferroelectric", "co₂ reduction", "co2 reduction", "photo"]),
    ('E-Storage', ["lithium", "li-ion", "li metal", "li+", "battery", "batteries", "electrolyte", "polysulfide", "solvation", "fast-charging", "ion transport", "vehicular transport", "organo-ionic"]),
    ('Spectroscopy', ["second harmonic", "nonlinear", "non-linear", "free-electron", "extreme ultraviolet", "x-ray absorption", "core-level", "x-ray spectroscop", "xas", "vibrational", "infrared", "raman", "sum frequency", "sum-frequency"]),
]


def load_areas():
    """[(short, [keywords])] from content/research/index.md (`short:` and `keywords: [...]` per area)."""
    try:
        fm = open(RESEARCH, encoding='utf-8').read().split('---')[1]
    except (OSError, IndexError):
        return AREAS_FALLBACK
    out = []
    for short, kw in re.findall(r'^\s+short:\s*(.+?)\s*$.*?^\s+keywords:\s*(\[.*?\])\s*$', fm, re.M | re.S):
        try:
            out.append((short.strip('"\''), json.loads(kw)))
        except ValueError:
            pass
    return out or AREAS_FALLBACK


def tag_areas(title, abstract, areas):
    """Up to three area short names whose keywords occur in the title or abstract, most matches first."""
    text = (title + ' ' + abstract).lower()
    hits = [(sum(text.count(k.lower()) for k in kw), i, short) for i, (short, kw) in enumerate(areas)]
    return [short for n, i, short in sorted(hits, key=lambda h: (-h[0], h[1])) if n][:3]


def get_json(url, accept='application/json', tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={'Accept': accept, 'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if i == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if i == tries - 1:
                raise
        time.sleep(2 ** i)


def norm(name):
    """Comparable form of a person's name: no accents, punctuation or spacing differences."""
    s = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', s)


def load_profiles():
    """alias (normalized) -> display title, from every content/authors/*/_index.md."""
    alias = {}
    if not os.path.isdir(AUTH):
        return alias
    for folder in sorted(os.listdir(AUTH)):
        f = os.path.join(AUTH, folder, '_index.md')
        if not os.path.isfile(f):
            continue
        fm = open(f, encoding='utf-8').read().split('---')[1]
        t = re.search(r'^title:\s*["\']?(.+?)["\']?\s*$', fm, re.M)
        if not t:
            continue
        title = t.group(1).strip()
        names = [title]
        m = re.search(r'^authors:\s*\n((?:\s*-\s*.+\n)+)', fm, re.M)
        if m:
            names += [re.sub(r'^\s*-\s*', '', l).strip().strip('"\'') for l in m.group(1).splitlines() if l.strip()]
        for n in names:
            if ' ' in n.strip():          # skip bare usernames such as "Tod": too ambiguous
                alias[norm(n)] = title
    return alias


def canonical(name, alias):
    return alias.get(norm(name), name)


def family(name):
    return norm(name.replace(',', ' ').split()[-1]) if name.split() else ''


def near_misses(names, alias):
    """Names sharing a family name with a lab member but matching no alias: for a human to check."""
    fams = {}
    for k, title in alias.items():
        last = title.replace(',', ' ').split()[-1]
        for part in [last] + last.split('-'):        # "Silva-Buarque" also matches "Buarque" and "Silva"
            if len(norm(part)) > 2:
                fams.setdefault(norm(part), set()).add(title)
    return sorted({'%s (member? %s)' % (n, ' / '.join(sorted(fams[family(n)])))
                   for n in names if norm(n) not in alias and family(n) in fams})


def existing_entries():
    """(set of lower-case DOIs, set of normalized titles, list of index.md paths) already on the site."""
    dois, titles, files = set(), set(), []
    for d in os.listdir(PUB):
        f = os.path.join(PUB, d, 'index.md')
        if not os.path.isfile(f):
            continue
        files.append(f)
        fm = open(f, encoding='utf-8').read()
        m = re.search(r'^doi:\s*["\']?([^"\'\s]+)', fm, re.M)
        if m:
            dois.add(m.group(1).lower())
        t = re.search(r'^title:\s*"(.*)"\s*$', fm, re.M)
        if t:
            titles.add(norm(t.group(1)))
    return dois, titles, files


def seen_title(t, titles):
    """True when t matches a title already on the site, allowing small wording/subscript differences."""
    n = norm(t)
    return n in titles or any(difflib.SequenceMatcher(None, n, x).ratio() >= 0.9 for x in titles if abs(len(x) - len(n)) < 20)


def orcid_works(orcid):
    d = get_json('https://pub.orcid.org/v3.0/%s/works' % orcid)
    out, nodoi = [], []
    for g in d.get('group', []):
        s = g['work-summary'][0]
        title = ((s.get('title') or {}).get('title') or {}).get('value', '')
        ids = (g.get('external-ids') or {}).get('external-id', [])
        doi = next((e['external-id-value'] for e in ids if e['external-id-type'] == 'doi'), None)
        year = (((s.get('publication-date') or {}).get('year')) or {}).get('value')
        if doi:
            out.append({'doi': doi.strip().lower().replace('https://doi.org/', ''), 'title': title, 'year': year})
        else:
            nodoi.append({'title': title, 'year': year})
    return out, nodoi


def crossref(doi):
    d = get_json('https://api.crossref.org/works/' + urllib.parse.quote(doi, safe='/'))
    return d['message'] if d else None


def clean_text(s):
    s = re.sub(r'<[^>]+>', '', s or '')
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def slug_for(doi):
    s = doi.split('/', 1)[-1].lower()
    return re.sub(r'[^a-z0-9._-]+', '-', s).strip('-') or 'pub'


def yq(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def entry(msg, doi, alias, areas):
    preprint = msg.get('type') == 'posted-content'
    title = clean_text((msg.get('title') or [''])[0])
    authors = []
    for a in msg.get('author', []):
        n = ' '.join(x for x in (a.get('given'), a.get('family')) if x) or a.get('name', '')
        if n:
            authors.append(canonical(n, alias))
    parts = ((msg.get('published') or msg.get('issued') or {}).get('date-parts') or [[None]])[0]
    y, m, d = (parts + [1, 1])[:3] if parts and parts[0] else (None, 1, 1)
    journal = clean_text((msg.get('container-title') or [''])[0])
    if preprint:
        server = {'10.26434': 'ChemRxiv', '10.48550': 'arXiv', '10.1101': 'bioRxiv', '10.21203': 'Research Square',
                  '10.2139': 'SSRN'}.get(doi.split('/')[0])
        journal = (journal or server or clean_text((msg.get('institution') or [{}])[0].get('name', ''))) + ' (preprint)' \
            if (journal or server) else 'Preprint'
    abstract = re.sub(r'^abstract\b[\s:.]*', '', clean_text(msg.get('abstract')), flags=re.I)   # Crossref often prefixes 'Abstract'
    lines = ['---', 'title: ' + yq(title), 'authors:'] + ['- ' + a for a in authors]
    if y:
        lines.append('date: "%04d-%02d-%02dT00:00:00Z"' % (y, m or 1, d or 1))
    tags = tag_areas(title, abstract, areas)
    if tags:
        lines.append('research_areas: [%s]' % ', '.join(tags))
    lines.append('doi: ' + yq(doi))
    if abstract:
        lines.append('abstract: ' + yq(abstract))
    lines += ['publication: ' + yq(journal), 'publication_types: ["%s"]' % ('article' if preprint else 'article-journal'), '---', '']
    return '\n'.join(lines), title, y, authors, tags


def normalize_existing(files, alias, dry):
    changed = []
    for f in files:
        txt = open(f, encoding='utf-8', newline='').read()      # keep CRLF files CRLF
        parts = txt.split('---', 2)
        if len(parts) < 3:
            continue
        fm = parts[1]
        m = re.search(r'^authors:[ \t]*\r?\n((?:[ \t]*- .+\r?\n)+)', fm, re.M)
        if not m:
            continue
        def fix(l):
            body = l.rstrip('\r\n'); eol = l[len(body):]
            lead, name = re.match(r'([ \t]*- )(.*)$', body).groups()
            q = name.strip()[:1] if name.strip()[:1] in '"\'' else ''
            return lead + q + canonical(name.strip().strip('"\''), alias) + q + eol
        new_block = ''.join(fix(l) for l in m.group(1).splitlines(True))
        if new_block != m.group(1):
            changed.append(os.path.relpath(f, ROOT))
            if not dry:
                open(f, 'w', encoding='utf-8', newline='').write('---' + fm.replace(m.group(1), new_block, 1) + '---' + parts[2])
    return changed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--orcid', required=True)
    ap.add_argument('--normalize-authors', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    alias = load_profiles()
    areas = load_areas()
    dois, titles, files = existing_entries()
    works, nodoi = orcid_works(a.orcid)
    added, skipped, seen_names, preprints = [], [], [], []
    for w in works:
        if w['doi'] in dois:
            continue
        msg = crossref(w['doi'])
        if not msg:
            skipped.append((w, 'not found on Crossref'))
            continue
        doi = w['doi']
        # A preprint that has since been published: import the journal version instead.
        pub = next((r['id'].lower() for r in (msg.get('relation') or {}).get('is-preprint-of', [])
                    if r.get('id-type') == 'doi'), None)
        if msg.get('type') == 'posted-content' and pub:
            if pub in dois:
                continue                                   # published version already on the site
            pmsg = crossref(pub)
            if pmsg:
                msg, doi = pmsg, pub
                preprints.append((w, pub))
        text, title, year, authors, tags = entry(msg, doi, alias, areas)
        if seen_title(title, titles):
            skipped.append((w, 'title already on the site under another DOI'))
            continue
        slug = slug_for(doi)
        while os.path.exists(os.path.join(PUB, slug)):
            slug += '-1'
        if not a.dry_run:
            os.makedirs(os.path.join(PUB, slug))
            open(os.path.join(PUB, slug, 'index.md'), 'w', encoding='utf-8').write(text)
        dois.add(doi); dois.add(w['doi']); titles.add(norm(title))
        seen_names += authors
        members = sorted({x for x in authors if norm(x) in alias})
        added.append((year, title, doi, slug, members, tags))
        time.sleep(0.2)   # be polite to Crossref
    renamed = normalize_existing(files, alias, a.dry_run) if a.normalize_authors else []
    out = ['## ORCID sync %s%s' % (a.orcid, ' (dry run)' if a.dry_run else ''),
           '%d works on ORCID with a DOI, %d already on the site, %d added.' % (len(works), len(works) - len(added) - len(skipped), len(added)), '']
    for y, t, d, s, mem, tags in sorted(added, key=lambda x: -(x[0] or 0)):
        out.append('- %s — %s (doi:%s) → `content/publication/%s/`; lab authors: %s; research areas (auto, please check): %s'
                   % (y, t, d, s, ', '.join(mem) or 'none matched', ', '.join(tags) or 'none — add research_areas by hand'))
    if preprints:
        out += ['', '### Preprints imported as their published version'] + ['- %s → doi:%s' % (w['doi'], p) for w, p in preprints]
    if skipped:
        out += ['', '### Skipped'] + ['- %s — %s: %s' % (w['year'], w['title'] or w['doi'], why) for w, why in skipped]
    if nodoi:
        out += ['', '### On ORCID without a DOI (not imported; add by hand if wanted)'] + ['- %s — %s' % (w['year'], w['title']) for w in nodoi]
    nm = near_misses(seen_names, alias)
    if nm:
        out += ['', '### Possible lab members not linked (add the spelling to their profile `authors:` list if it is them)'] + ['- ' + x for x in nm]
    if renamed:
        out += ['', '### Author names normalized to profile names'] + ['- ' + r for r in renamed]
    out.append('\nNew entries carry no PDF links or figures: add `links:` by hand where the PDFs are allowed.')
    report = '\n'.join(out)
    print(report)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8').write(report + '\n')


if __name__ == '__main__':
    sys.exit(main())
