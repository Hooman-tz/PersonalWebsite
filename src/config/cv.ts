// Everything on the CV, in one place. The CV page, Work page and the PDF resume read from here.
// Publication titles and author lists match their Crossref/DOI records (checked 2026-12-17).

export const summary =
  "Analytical chemist and software developer finishing a PhD at UBC (expected 2027), with five years of hands-on Raman spectroscopy, optical instrumentation and machine learning on spectra. I've taken methods from the bench to an industry partner, written the software that runs the instruments and processes the data, and explained the results to non-specialists. Looking for a field application scientist, technical sales, service engineer, lab automation or scientific software role, ideally in spectroscopy or analytical instruments.";

export const highlights = [
  "Second author of an Analytical Chemistry paper with Canfor Pulp Innovation: Raman and fiber-metric models that predict 20 paper properties.",
  "Co-author on detecting milk adulterants with Raman and machine learning (Food Control, 2026), and on a follow-up SERDS preprint.",
  "Co-developed EPD-iSCAT, a label-free single-particle mass photometry method (ACS Nano, 2024).",
  "Built and run Spectra Insight, an open platform for spectral data, and serds.ca for the Grant Lab.",
];

export type Job = { when: string; title: string; org: string; where?: string; bullets: string[] };

export const experience: Job[] = [
  {
    when: "Sep 2021 – present",
    title: "PhD Researcher, Raman Spectroscopy and Machine Learning",
    org: "Grant Lab, Department of Chemistry, University of British Columbia",
    where: "Vancouver, BC",
    bullets: [
      "Industry project with Canfor Pulp Innovation (Mitacs and NSERC funded): fused Raman spectra with PulpEye fiber metrics in machine-learning models that predict the physical–mechanical properties of paper.",
      "Developed a Raman + machine-learning method to assess the crystallinity index of bleached pulp without destroying the sample.",
      "Applied SERDS and common-mode-rejection SERDS with machine learning to detect non-protein nitrogen adulterants in milk.",
      "Worked on fluorescence mitigation with deep-UV Raman, and on SERS-enhanced iSCAT mass photometry of cellulose nanocrystals on metallic nanoarrays.",
      "Co-developed electrophoretic-deposition iSCAT (EPD-iSCAT) for label-free imaging and mass photometry of single nanoparticles.",
      "Built the lab's public SERDS site (serds.ca) and data tooling for preprocessing, unmixing and modelling spectra.",
    ],
  },
  {
    when: "Ongoing",
    title: "Founder and Developer, Spectra Insight",
    org: "spectra-in.site",
    bullets: [
      "Designed and built an open commons for spectral data: upload instrument files, process them with every step recorded and replayable, match unknowns against an open reference library, and publish with accession numbers.",
      "Run the full stack myself (FastAPI, PostgreSQL, Next.js), from the processing pipeline to deployment.",
    ],
  },
  {
    when: "Sep 2019 – Feb 2021",
    title: "Research Assistant, Chemometrics Lab",
    org: "Department of Chemistry, Sharif University of Technology",
    where: "Tehran",
    bullets: [
      "NMR-based untargeted metabolomics of breast cancer with multivariate classification (supervisor: Prof. Hadi Parastar). Published in Chemometrics and Intelligent Laboratory Systems, 2022.",
    ],
  },
  {
    when: "Mar 2020 – Jul 2020",
    title: "Teaching Assistant, Fundamentals of Analytical Chemistry",
    org: "Sharif University of Technology",
    bullets: ["Taught undergraduates to use Microsoft Excel for analytical chemistry calculations and data analysis."],
  },
];

// Lab and industry software, shown above Experience.
export const software = [
  { kind: "Instrument control", name: "SERDS Raman control software", org: "Grant Lab", text: "Python and JavaScript web app that runs the lab's two-laser Raman instrument: lasers, spectrometer, motion stage and camera. Automates grid and well-plate scans, autofocus, exposure and laser power balancing, with live processing, a crash-and-hang supervisor and tests on every push." },
  { kind: "Desktop app", name: "PulpBrain", org: "UBC and Canfor", text: "Co-developed Python application that imports Raman spectra, stores them in MySQL beside fiber measurements, and predicts paper properties such as tensile index with XGBoost models." },
  { kind: "In development", name: "Time-gated Raman software", org: "Grant Lab", text: "Control, acquisition and analysis in Python for a pulsed-laser Raman system with a single-photon detector, developed against a simulated detector." },
  { kind: "Edge device", name: "Raspberry Pi collector", org: "Grant Lab", text: "Acquisition-only build of the SERDS software that runs scans from a Raspberry Pi at the instrument." },
];

export const leadership: Job[] = [
  {
    when: "May 2018 – May 2019",
    title: "Leader, Scientific Association of the Chemistry Department",
    org: "Sharif University of Technology",
    bullets: ["Organized scientific seminars on current chemistry topics, plus cultural events for the department."],
  },
  {
    when: "May 2017 – May 2018",
    title: "Public Relations, Chemistry Student Union",
    org: "Sharif University of Technology",
    bullets: ["Connected students with their union. Also wrote and translated chemistry news and infographics for the department's Elixir magazine (2018)."],
  },
];

export const education = [
  {
    when: "Sep 2021 – 2027 (expected)",
    degree: "PhD, Chemistry",
    org: "University of British Columbia",
    detail: "Supervisor: Prof. Edward Grant. Coursework: advanced machine learning in chemistry, advanced molecular spectroscopy, crystal structure analysis, chemical identification of 3D-printed polymers.",
  },
  {
    when: "Sep 2016 – Feb 2021",
    degree: "BSc, Applied Chemistry",
    org: "Sharif University of Technology",
    detail: "Supervisor: Prof. Hadi Parastar. GPA 3.69/4 (major 3.92/4). Electives in chemometrics, biochemistry, and cellular and molecular biology.",
  },
];

// summary: what the paper reports, in plain words. Shown on the Work page only.
export type Paper = { title: string; authors: string; venue: string; year: number; doi: string; summary?: string; kind?: "preprint" };

export const publications: Paper[] = [
  {
    title: "Detection of non-protein nitrogen (NPN) milk adulterants using Raman spectroscopy with machine learning",
    authors: "Z. Poursorkh, N. Solomatova, H. Tavakolizadeh, C. Cole, S. Shokatian, E. Grant",
    venue: "Food Control",
    year: 2026,
    doi: "10.1016/j.foodcont.2025.111737",
    summary:
      "Detects and quantifies melamine, urea and ammonium sulfate in laboratory-spiked milk from Raman spectra. The best model, support vector regression, had errors (RMSE) of 27 to 30 ppm.",
  },
  {
    title: "Fusing Raman Spectra with Fiber Metrics in Machine Learning Models That Predict the Physical–Mechanical Properties of Paper",
    authors: "Z. Poursorkh, H. Tavakolizadeh, A. Christy, W. Tsai, P. Bicho, E. Grant",
    venue: "Analytical Chemistry",
    year: 2025,
    doi: "10.1021/acs.analchem.5c01768",
    summary:
      "Combines Raman spectra with online fiber measurements from more than 500 production pulp samples to predict 20 paper properties. For many of them, the best models' errors are comparable to those of wet-lab tests.",
  },
  {
    title: "Electrophoretic Deposition Interferometric Scattering Mass Photometry",
    authors: "M. D. Kowal, T. M. Seifried, C. C. Brouwer, H. Tavakolizadeh, E. Olsén, E. Grant",
    venue: "ACS Nano",
    year: 2024,
    doi: "10.1021/acsnano.3c09221",
    summary:
      "Applies about +1 V to a conductive coverslip to draw charged nanoparticles from solution into the microscope's focal plane. Deposition stops when the voltage is removed, so the user decides when to measure.",
  },
  {
    title: "Untargeted metabolomics based on nuclear magnetic resonance spectroscopy and multivariate classification techniques for identifying metabolites associated with breast cancer patients",
    authors: "P. Esmaeili, M. Khalilvand, H. Tavakolizadeh, H. Parastar",
    venue: "Chemometrics and Intelligent Laboratory Systems",
    year: 2022,
    doi: "10.1016/j.chemolab.2022.104519",
    summary:
      "Uses proton NMR and multivariate classification to distinguish breast cancer patients from healthy controls, and identifies 13 metabolites that drive the separation, including lactic acid, cysteine and glucose.",
  },
];

export const preprints: Paper[] = [
  {
    title: "Common Mode Rejection-SERDS Enhances Fluorescence Suppression and Machine Learning Quantification of Milk Adulterants",
    authors: "Z. Poursorkh, N. Solomatova, M. Larose, H. Tavakolizadeh, C. Cole, P. Prescott, N. Yamaoka, S. Shokatian, E. Grant",
    venue: "SSRN preprint",
    year: 2026,
    doi: "10.2139/ssrn.7008723",
    kind: "preprint",
  },
];

// Fill these in with specifics, then they appear on the CV automatically.
// Each: { when, title, org, bullets: [] }.
export const talks: Job[] = [];
export const awards: { when: string; name: string; detail?: string }[] = [];

export const skills = [
  {
    group: "Instruments and techniques",
    items: ["Raman spectroscopy", "SERDS and CMR-SERDS", "Hyperspectral Raman imaging", "Deep-UV Raman", "iSCAT microscopy and mass photometry", "FT-IR", "UV-Vis", "Chromatography", "NMR data analysis"],
  },
  {
    group: "Data and software",
    items: ["Python", "MATLAB", "Machine learning (regression, classification)", "Chemometrics", "Data fusion", "MCR and spectral unmixing", "Design of experiments", "Excel", "LaTeX", "Web apps and data platforms"],
  },
  {
    group: "Programming",
    items: ["TypeScript and JavaScript", "SQL (PostgreSQL, MySQL)", "FastAPI and Flask", "React and Next.js", "Desktop GUIs (PyQt, PySide)", "Docker", "Git, automated tests and CI"],
  },
  {
    group: "Automation and instrument control",
    items: ["Laser, spectrometer and stage control", "Serial and USB devices", "Automated scanning and autofocus", "Raspberry Pi"],
  },
  {
    group: "Customer-facing",
    items: ["Explaining methods to non-specialists", "Teaching and training", "Technical writing", "Industry collaboration", "Event and seminar organization"],
  },
];

export const languages = ["English (professional; TOEFL iBT 101)", "Persian (native)", "Spanish (elementary)"];

export const training = [
  "Winter School of Chemometrics: three days of theory and hands-on data processing",
  "Introduction to Computational Chemistry (Gaussian): enthalpies, molecular orbitals, and predicted IR, NMR and UV spectra",
  "Neuroscience and Cognitive Sciences: a six-month interdisciplinary school",
];

export const interests = ["Classic BMWs and vehicle data", "3D printing", "Hiking and photography", "Formula 1", "Philosophy"];
