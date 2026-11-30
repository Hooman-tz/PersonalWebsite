// Single source of truth for name, copy and links. Edit here, not in the pages.

export const site = {
  name: "Hooman Tavakolizadeh",
  shortName: "HTZ",
  tagline: "Photons in. Patterns out.",
  description:
    "Hooman Tavakolizadeh builds Raman instruments and machine-learning pipelines that turn noisy light measurements into chemistry. PhD candidate in physical analytical chemistry, UBC.",
  // Leave empty to hide the email button. Add it once you want inbound mail.
  email: "",
  links: {
    linkedin: "https://www.linkedin.com/in/hoomantz/",
    scholar: "https://scholar.google.com/citations?user=SuGflW4AAAAJ&hl=en",
    labName: "Grant Lab, UBC Chemistry",
    labUrl: "https://chem.ubc.ca/ed-grant",
    serds: "https://serds.ca",
  },
} as const;
