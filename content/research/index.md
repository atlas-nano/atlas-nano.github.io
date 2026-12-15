---
title: Research
date: 2026-12-11
type: research

# Intro next to the approach figure (approach-cycle.png in this folder).
intro: "We use molecular simulation to connect three descriptions of a material: its electronic structure, its atomic structure and its thermodynamics, each informing the others. Most of our work meets experiment through spectroscopy."

# Research areas, in order. `short` is the name used on the Publications page (its Research area filter) and in each
# publication's `research_areas` list; a paper is listed under every area it is tagged with. Papers without
# `research_areas` fall back to `keywords` (an area claims a paper whose title contains any keyword, case-insensitive).
# `figure` is an image in this folder. The four newest papers are listed, numbered as on the Publications page.
areas:
  - id: liquids
    short: Liquids
    title: "Condensed Phase Structure and Thermodynamics"
    figure: liquid-thermodynamics.png
    text: "We develop fast, accurate routes to the structure and thermodynamics of liquids from simulation. Recent work compares structural and dynamical estimators of the excess entropy of water across its phase diagram, and introduces SCOPE, a workflow that recovers speciation free energies in concentrated electrolytes despite finite simulation sizes and predicts the solubility of LiCl."
    caption: "Left: the SCOPE workflow for concentrated electrolytes (J. Chem. Phys. 2026, doi:10.1063/5.0322052; arXiv:2601.17244). Right: the phase diagram of CO₂ from simulation (dashed) against experiment (solid) (J. Chem. Phys. 2021, doi:10.1063/5.0054314)."
    keywords: ["entropy", "free energ", "phase diagram", "finite concentration", "two-phase thermodynamic", "liquid water", "of liquids", "thermodynamics of"]
  - id: interfaces
    short: Interfaces
    title: "Molecular Interfaces"
    figure: nanoparticle-interfaces.png
    text: "We study how molecules organize where phases meet: ligands and biomolecules on metal surfaces and nanoparticles, and water at graphitic and hydrophobic surfaces. Combining simulation with single-molecule imaging and vibrational spectroscopy, we have resolved how bulky isocyanide ligands adsorb on gold and copper surfaces, and how peptides, salts and polymers drive gold nanoparticles to aggregate and redisperse."
    caption: "Left: m-terphenyl isocyanide ligands at different binding sites on reconstructed Au(111), with their scanning-probe images (J. Am. Chem. Soc. 2024, doi:10.1021/jacs.4c00002, CC BY 4.0). Right: probing how cationic peptides overcome electrostatic repulsion to assemble gold nanoparticles (Aggregate 2025, doi:10.1002/agt2.70043, CC BY 4.0)."
    keywords: ["nanoparticle", "ligand", "isocyanide", "quantum dot", "au(111)", "peptide", "aggregation", "biosensing", "dendrimer", "dna", "glycosylase", "protein", "endothelial", "nanocrystal", "graphitic", "graphene", "hydrophobic", "confine", "air–water", "air-water"]
  - id: e-chem
    short: E-Chem
    title: "Photo and Electrochemistry"
    figure: interfacial-spectroscopy.png
    text: "We study chemistry at electrified interfaces and on catalyst surfaces. Operando, interface-sensitive X-ray absorption combined with first-principles simulation shows how the electric double layer is structured at electrodes, and the atom-transfer mechanism by which copper electrodeposits on gold. With atomically sharp ferroelectric BaTiO₃ films we have shown how switching the polarization changes surface electronic states and hydrogen-evolution activity, and we identify the active states of MoS₂ during CO₂ reduction."
    caption: "Oxygen K-edge X-ray absorption of water at a Pt electrode: theory (left) for pure water and low and high sulfate concentration, simulated double-layer structures (centre), and experiment (right) at open circuit, +0.5 V and +1.1 V."
    keywords: ["electrode", "electrodeposition", "double layer", "solid/liquid", "solid–liquid", "catal", "water splitting", "hydrogen evolution", "batio3", "batio₃", "barium titanate", "ferroelectric", "co₂ reduction", "co2 reduction", "photo"]
  - id: e-storage
    short: E-Storage
    title: "Electrolytes and Energy Storage"
    figure: energy-storage.png
    text: "We work out how ions are solvated, paired and transported in battery electrolytes (liquids, solid-state metal–organic frameworks and organo-ionic solids) and how that sets performance. Recent work includes anion-screening rules for fast-charging lithium-ion cells, ligands that free sodium ions to move in organo-ionic solids, and oxidative-stability predictions that account for solvation."
    caption: "Sulfur K-edge X-ray absorption of the lithium polysulfide Li₂S₈, separating terminal and internal sulfur atoms (left); a solvent-separated ion pair with strong Li⁺–solvent binding (right)."
    keywords: ["lithium", "li-ion", "li metal", "li+", "battery", "batteries", "electrolyte", "polysulfide", "solvation", "fast-charging", "ion transport", "vehicular transport", "organo-ionic"]
  - id: spectroscopy
    short: Spectroscopy
    title: "Core-level and Vibrational Spectroscopy"
    figure: nonlinear-xray.png
    text: "We develop theory for core-level and vibrational spectroscopies and use it to read atomic structure from experiment. It runs from X-ray absorption of electrolytes and interfaces to nonlinear X-ray second harmonic generation measured at free-electron lasers, which is sensitive to surfaces: with it we have examined the hydrogen-bond network at the surface of liquid water, and we use real-time time-dependent density functional theory to calculate how deep the signal reaches. Vibrational spectra from simulation identify how molecules bind at surfaces."
    caption: "X-ray second harmonic generation: two 189.5 eV free-electron-laser photons give a 379 eV signal (left), measured in reflection from a polar crystal (right)."
    keywords: ["second harmonic", "nonlinear", "non-linear", "free-electron", "extreme ultraviolet", "x-ray absorption", "core-level", "x-ray spectroscop", "xas", "vibrational", "infrared", "raman", "sum frequency", "sum-frequency"]
---
