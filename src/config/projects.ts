// Featured projects, shared by the home, work and CV pages.

export const featured = [
  {
    name: "Spectra Insight",
    url: "https://spectra-in.site",
    host: "spectra-in.site",
    kind: "Product I'm building",
    summary:
      "An open commons for spectral data. Upload the file your instrument wrote, process it with every step recorded and replayable, match unknowns against an open reference library, and publish with an accession number.",
    forCustomers: "Built around what users of spectrometers actually need: raw files in, traceable results out.",
    tags: ["Product", "Data platform", "Spectral library", "Full stack"],
  },
  {
    name: "serds.ca",
    url: "https://serds.ca",
    host: "serds.ca",
    kind: "Grant Lab, UBC",
    summary:
      "The lab's home for fluorescence-free Raman: SERDS, hyperspectral Raman imaging, and chemometrics and machine learning on the spectra. It includes live before-and-after comparisons, a chemical-map demo and a spectrum library.",
    forCustomers: "It explains a hard technique so a non-specialist can see what it does in one screen.",
    tags: ["SERDS", "Raman imaging", "Chemometrics", "Science communication"],
  },
  {
    name: "PulpBrain",
    url: null,
    host: null,
    kind: "Industry application",
    summary:
      "Reads the structure and chemistry of pulp fibers from Raman spectra without destroying them, so quality can be assessed quickly. Raman plus machine learning, for pulp and paper.",
    forCustomers: "An industrial customer's question turned into a measurement and a model.",
    tags: ["Raman", "Machine learning", "Pulp & paper"],
  },
] as const;

// Methods I work with, grouped so a hiring manager can scan them.
export const skills = [
  {
    group: "Programming",
    items: ["Python", "TypeScript and JavaScript", "SQL (PostgreSQL, MySQL)", "FastAPI and Flask", "React and Next.js", "Desktop GUIs (PyQt, PySide)", "Docker", "Git, automated tests and CI"],
  },
  {
    group: "Automation and instrument control",
    items: ["Laser, spectrometer and stage control", "Serial and USB devices", "Automated grid and well-plate scans", "Autofocus and auto-exposure", "Raspberry Pi", "Measurement-to-analysis pipelines", "Vehicle data logging"],
  },
  {
    group: "Data and ML",
    items: ["Chemometrics", "Baseline and fluorescence removal", "Multivariate curve resolution (MCR)", "Spectral unmixing", "Clustering and UMAP", "Regression and classification models"],
  },
  {
    group: "Instruments",
    items: ["Raman spectroscopy", "SERDS (shifted-excitation Raman)", "Hyperspectral Raman imaging", "iSCAT microscopy", "Custom optical setups", "3D-printed fixtures and parts"],
  },
  {
    group: "With people",
    items: ["Explaining methods to non-specialists", "Technical writing", "Collaborating across labs and industry"],
  },
] as const;
