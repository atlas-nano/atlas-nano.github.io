---
# Leave the homepage title empty to use the site title
title:
date: 2022-10-24
type: landing

sections:
  - block: splash
    content:
      eyebrow: Molecular simulation · UC San Diego
      title_lead: Matter,
      title_accent: computed.
      text: |
        The **ATLAS Materials Physics Lab** has been a center of excellence for molecular simulations research, teaching, and practice since its founding in 2018.
      actions:
        - text: Read the research →
          url: /research/
          style: primary
        - text: Meet the team
          url: /people/
          style: outline
      affiliations:
        - name: UC San Diego MRSEC
          sub: Materials Research Science and Engineering Center
          url: https://mrsec.ucsd.edu/
        - name: SPEC
          sub: Sustainable Power and Energy Center · Franklin Antonio Hall
          url: https://spec.ucsd.edu/
        - name: Chemical & Nano Engineering
          sub: Jacobs School of Engineering
          url: https://cne.ucsd.edu/
        - name: Materials Science & Engineering
          sub: Graduate program
          url: https://matsci.ucsd.edu/
        - name: Halıcıoğlu Data Science Institute
          sub: UC San Diego
          url: https://datascience.ucsd.edu/
        - name: Chemistry & Biochemistry
          sub: School of Physical Sciences
          url: https://chemistryandbiochemistry.ucsd.edu/
      lab_life_url: /lab-life/
      publications_url: /publication/
      slide_count: 5
      # Shown only until the Lab Life page exists; then its five newest events are used.
      slides:
        - image: group-photo.jpg
          title: Welcome to the group
          text: We like to eat!
        - image: group-dinner.jpg
          title: Yum!
          text: Spring Quarter Lab Social
        - image: ucsd-grant-for-mrsec-4.jpg
          title: Materials science research at UC San Diego
          text: Students and faculty shaping the nano- and bio-materials that make life better, healthier and safer.
        - image: FAHinner.jpg
          title: New office in Franklin Antonio Hall
          text: Office space in the SPEC collaboratory in Franklin Antonio Hall.
      results_count: 8
      areas:
        - label: "Interfacial spectroscopy"
          keywords: ["electrode", "electrodeposition", "double layer", "air–water", "air-water", "surface structure of water", "solid electrolyte surface", "solid/liquid", "solid–liquid", "aqueous carbonate"]
        - label: "Energy storage"
          keywords: ["lithium", "li-ion", "li metal", "li+", "battery", "batteries", "electrolyte", "polysulfide", "solvation", "fast-charging", "ion transport", "vehicular transport", "organo-ionic"]
        - label: "Nanoparticle interfaces"
          keywords: ["nanoparticle", "ligand", "isocyanide", "quantum dot", "au(111)", "peptide", "aggregation", "biosensing", "dendrimer", "dna", "glycosylase", "protein", "endothelial", "nanocrystal"]
        - label: "Liquids"
          keywords: ["entropy", "free energ", "phase diagram", "finite concentration", "two-phase thermodynamic", "liquid water", "of liquids", "thermodynamics of"]
        - label: "X-ray spectroscopy"
          keywords: ["second harmonic", "nonlinear", "non-linear", "free-electron", "extreme ultraviolet", "x-ray absorption", "core-level", "x-ray spectroscop", "xas"]
        - label: "Catalysis"
          keywords: ["catal", "water splitting", "hydrogen evolution", "batio", "ferroelectric", "co₂ reduction", "co2 reduction"]
    design:
      css_class: splash-section
      spacing:
        padding: ['0', '0', '0', '0']
  
  - block: collection
    content:
      title: Latest News
      subtitle:
      text:
      count: 5
      filters:
        author: ''
        category: ''
        exclude_featured: false
        publication_type: ''
        tag: ''
      offset: 0
      order: desc
      page_type: announcements
    design:
      view: card
      columns: '1'
  
  - block: markdown
    content:
      title:
      subtitle: ''
      text:
    design:
      columns: '1'
      background:
        image: 
          filename: FuturisticBuilding.png
          filters:
            brightness: 1
          parallax: false
          position: center
          size: cover
          text_color_light: true
      spacing:
        padding: ['20px', '0', '20px', '0']
      css_class: fullscreen
  
  - block: markdown
    content:
      title:
      subtitle:
      text: |
        {{% cta cta_link="./people/" cta_text="Meet the team →" %}}
    design:
      columns: '1'
---