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
    kind: "Industry project · Canfor Pulp Innovation",
    summary:
      "Raman spectra fused with PulpEye fiber metrics in machine-learning models that predict the strength and other physical–mechanical properties of paper, plus a Raman method for pulp crystallinity. Published in Analytical Chemistry, 2025.",
    forCustomers: "An industrial partner's question turned into a measurement and a model.",
    tags: ["Raman", "Machine learning", "Pulp & paper"],
  },
] as const;
