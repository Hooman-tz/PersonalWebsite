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
    "Hugh (Hooman) Tavakolizadeh: analytical chemist in Vancouver who builds, automates and explains Raman instruments. PhD candidate at UBC (expected 2027), looking for field application, technical sales, service, lab automation and scientific software roles.",
  // Primary email (used for buttons), plus the university address shown beside it.
  email: "hooman.tzn@gmail.com",
  workEmail: "hooman@chem.ubc.ca",
  links: {
    linkedin: "https://www.linkedin.com/in/hoomantz/",
    scholar: "https://scholar.google.com/citations?user=SuGflW4AAAAJ&hl=en",
    github: "https://github.com/Hooman-tz",
    labName: "Grant Lab, UBC Chemistry",
    labUrl: "https://chem.ubc.ca/ed-grant",
    serds: "https://serds.ca",
  },
} as const;

// Peer-reviewed papers live in cv.ts (publications), shared by every page.
export { publications as papers } from "./cv";
