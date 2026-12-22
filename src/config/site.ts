// Single source of truth for name, copy and links. Edit here, not in the pages.

export const site = {
  name: "Hugh Tavakolizadeh",
  // Legal name, shown beside the preferred one so searches for either find the site.
  legalName: "Hooman Tavakolizadeh",
  shortName: "hugh re·spect",
  tagline: "Analytical chemist, Raman spectroscopy",
  role: "Analytical chemist · Raman spectroscopy · Vancouver",
  location: "Vancouver, BC, Canada",
  // The roles this site is pitching for. Shown on the home, CV and contact pages.
  targetRoles: ["Field application scientist", "Technical sales", "Service engineer"],
  // Huge respect (heard) / Hugh re-spect (read): Hugh re-working spectroscopy.
  motto: "Huge respect. Hugh re-spect.",
  description:
    "Hugh (Hooman) Tavakolizadeh: analytical chemist in Vancouver who builds, runs and explains Raman instruments. PhD candidate at UBC, looking for field application scientist, technical sales and service engineer roles.",
  // Leave empty to hide the email button. Add it once inbound mail works.
  email: "",
  links: {
    linkedin: "https://www.linkedin.com/in/hoomantz/",
    scholar: "https://scholar.google.com/citations?user=SuGflW4AAAAJ&hl=en",
    labName: "Grant Lab, UBC Chemistry",
    labUrl: "https://chem.ubc.ca/ed-grant",
    serds: "https://serds.ca",
  },
} as const;

// Peer-reviewed papers I'm an author on, newest first. Titles match the DOI records.
// Summaries stick to what each paper reports. The home page shows the first two.
export const papers = [
  {
    title: "Detection of non-protein nitrogen (NPN) milk adulterants using Raman spectroscopy with machine learning",
    authors: "Poursorkh, Solomatova, Tavakolizadeh, Cole, Shokatian, Grant",
    venue: "Food Control",
    year: 2026,
    doi: "10.1016/j.foodcont.2025.111737",
    summary:
      "Finds and measures melamine, urea and ammonium sulfate in lab-spiked milk from its Raman spectrum. The best regression model measured each one to within about 30 ppm (RMSE).",
  },
  {
    title: "Fusing Raman Spectra with Fiber Metrics in Machine Learning Models That Predict the Physical–Mechanical Properties of Paper",
    authors: "Poursorkh, Tavakolizadeh, Christy, Tsai, Bicho, Grant",
    venue: "Analytical Chemistry",
    year: 2025,
    doi: "10.1021/acs.analchem.5c01768",
    summary:
      "Combines Raman spectra with online fiber measurements from more than 500 production pulp samples to predict 20 paper properties. For many of them, the error is comparable to the wet-lab test.",
  },
  {
    title: "Electrophoretic Deposition Interferometric Scattering Mass Photometry",
    authors: "Kowal, Seifried, Brouwer, Tavakolizadeh, Olsén, Grant",
    venue: "ACS Nano",
    year: 2024,
    doi: "10.1021/acsnano.3c09221",
    summary:
      "Puts about +1 V on a conductive coverslip to pull charged nanoparticles into the microscope's focal plane. Deposition stops when the voltage is removed, so the user decides when to measure.",
  },
  {
    title: "Untargeted metabolomics based on nuclear magnetic resonance spectroscopy and multivariate classification techniques for identifying metabolites associated with breast cancer patients",
    authors: "Esmaeili, Khalilvand, Tavakolizadeh, Parastar",
    venue: "Chemometrics and Intelligent Laboratory Systems",
    year: 2022,
    doi: "10.1016/j.chemolab.2022.104519",
    summary:
      "Uses proton NMR and multivariate classification to separate breast cancer patients from healthy controls, and picks out 13 metabolites behind the difference, including lactic acid, cysteine and glucose.",
  },
] as const;

// Not peer reviewed yet. Move an entry into `papers` once it is published.
export const preprints = [
  {
    title: "Common Mode Rejection-SERDS Enhances Fluorescence Suppression and Machine Learning Quantification of Milk Adulterants",
    authors: "Poursorkh, Solomatova, Larose, Tavakolizadeh, Cole, Prescott, Yamaoka, Shokatian, Grant",
    venue: "SSRN",
    year: 2026,
    doi: "10.2139/ssrn.7008723",
  },
] as const;
