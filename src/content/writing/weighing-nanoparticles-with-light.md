---
title: "Weighing nanoparticles with light"
summary: "Mass photometry sizes single particles as they land on glass, but you have to wait for them to land. A small voltage lets you decide when they do."
date: 2026-12-31
project: "ACS Nano, 2024"
draft: false
---

A nanoparticle 50 nanometres wide is too small to see clearly in an ordinary light microscope, but it does scatter a little light. Interferometric scattering microscopy (iSCAT) mixes that light with the reflection from the glass underneath. The two interfere, and the particle shows up as a small spot without any fluorescent label.

The strength of the spot grows in proportion to the particle's volume. Calibrate it with particles of known size and you can estimate the mass of each one, which is why the technique is also called mass photometry.[^young]

![Ratiometric microscopy image of nanoparticles, scale bar 1 micrometre](/images/ratiometric-image.webp)

*Ratiometric image of nanoparticles. Scale bar 1 µm.*

## Waiting for particles to land

A particle is measured when it lands on the coverslip and sticks. In a normal experiment it gets there by diffusion, which is a slow, random walk. In a dilute solution very few arrive, and you have no say in when.

## Adding a voltage

We used a coverslip coated with indium tin oxide, a transparent material that conducts electricity. At about +1 V, the coating draws charged particles out of the solution and holds them in the microscope's focal plane. Remove the voltage and the deposition stops. We called the method electrophoretic deposition iSCAT, or EPD-iSCAT.

We tested it with 50 nm polystyrene particles at 0.1 nM. The deposition rate also stayed proportional to the concentration in solution, so counting landings can tell you how much is there.

Being able to switch the measurement on and off makes it possible to follow a solution that changes slowly: take a reading, wait, and take another.

Matthew Kowal is the first author of the paper, which appeared in *ACS Nano*.[^paper]

[^young]: Young, G.; et al. Quantitative Mass Imaging of Single Biological Macromolecules. *Science* **2018**, *360*, 423–427. DOI: [10.1126/science.aar5839](https://doi.org/10.1126/science.aar5839)
[^paper]: Kowal, M. D.; Seifried, T. M.; Brouwer, C. C.; Tavakolizadeh, H.; Olsén, E.; Grant, E. Electrophoretic Deposition Interferometric Scattering Mass Photometry. *ACS Nano* **2024**, *18*, 10388–10396. DOI: [10.1021/acsnano.3c09221](https://doi.org/10.1021/acsnano.3c09221)
