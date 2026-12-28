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
  targetRoles: ["Field application scientist", "Technical sales", "Service engineer", "Lab automation", "Scientific software"],
  // The brand spelled out: Hugh REworks SPECTroscopy. Heard aloud: "huge respect".
  motto: "Hugh reworks spectroscopy",
  description:
    "Hugh (Hooman) Tavakolizadeh: analytical chemist in Vancouver who builds, automates and explains Raman instruments. PhD candidate at UBC, looking for field application, technical sales, service, lab automation and scientific software roles.",
  // Leave empty to hide the email button. Add it once inbound mail works.
  email: "",
  links: {
    linkedin: "https://www.linkedin.com/in/hoomantz/",
    scholar: "https://scholar.google.com/citations?user=SuGflW4AAAAJ&hl=en",
    github: "https://github.com/Hooman-tz",
    labName: "Grant Lab, UBC Chemistry",
    labUrl: "https://chem.ubc.ca/ed-grant",
    serds: "https://serds.ca",
  },
} as const;

// Peer-reviewed papers I'm an author on. Titles match the DOI records.
export const papers = [
  {
    title: "Detection of non-protein nitrogen (NPN) milk adulterants using Raman spectroscopy with machine learning",
    authors: "Poursorkh, Solomatova, Tavakolizadeh, Cole, Shokatian, Grant",
    venue: "Food Control",
    year: 2026,
    doi: "10.1016/j.foodcont.2025.111737",
  },
  {
    title: "Fusing Raman Spectra with Fiber Metrics in Machine Learning Models That Predict the Physical–Mechanical Properties of Paper",
    authors: "Poursorkh, Tavakolizadeh, Christy, Tsai, Bicho, Grant",
    venue: "Analytical Chemistry",
    year: 2025,
    doi: "10.1021/acs.analchem.5c01768",
  },
] as const;
