---
title: "Why Raman spectra need help: the fluorescence problem"
summary: "In many real samples the Raman spectrum sits on a fluorescence background that can be thousands of times brighter. Why that happens, why subtracting it is not enough, and what the fixes are."
date: 2026-11-29
updated: 2027-01-01
series: 4
draft: false
---

Parts 2 and 3 described a weak signal and an instrument built to catch it. In a clean, colourless sample that is the whole story. In soil, milk, plant tissue, pigments, crude oil and most things that were once alive, the laser also excites fluorescence, and the Raman bands end up as small ripples on a broad, bright slope.

## Why fluorescence wins

Fluorescence starts with real absorption. A molecule takes up the laser photon, moves to an excited electronic state, loses a little energy to its surroundings, and emits a photon at a longer wavelength a few nanoseconds later.[^lakowicz] The emission is broad, tens to hundreds of nanometres wide, and it falls on the same side of the laser as the Stokes Raman bands.

The two processes differ enormously in strength. A dye with a molar absorptivity of 10<sup>5</sup> L mol<sup>−1</sup> cm<sup>−1</sup> has an absorption cross-section of about 4 × 10<sup>−16</sup> cm<sup>2</sup>. A typical Raman cross-section is of the order of 10<sup>−30</sup> cm<sup>2</sup> per steradian.[^mccreery] The gap is more than ten orders of magnitude, and the fluorescent species does not need to be the thing you are measuring. An impurity at parts per million can outshine the bulk of the sample.

## Why subtraction is not enough

The fluorescence background is smooth, so an obvious step is to fit a curve under the spectrum and subtract it. That removes the shape of the background. It cannot remove the noise.

Photons arrive at random, and a detector that collects *N* of them on average sees that number fluctuate by about √*N*. This shot noise belongs to every photon counted, wanted or not. If a Raman band contributes *S* counts and the background under it contributes *B*, the best possible signal-to-noise ratio is *S*/√(*S* + *B*).

<figure>
<img src="/images/writing/shot-noise.svg" alt="Three simulated spectra after ideal background subtraction. With no fluorescence the four bands are clean. With fluorescence 100 times the band height they are barely visible in noise. With 1000 times, they are lost." loading="lazy" />
<figcaption><strong>Figure 1.</strong> A simulated spectrum whose strongest band holds 1000 counts, recorded with three levels of fluorescence and then corrected by subtracting the exact background. Only shot noise is included. The signal-to-noise ratio is for the strongest band.</figcaption>
</figure>

Figure 1 shows what that means. With no background, a band of 1000 counts has a signal-to-noise ratio of 32. Under a background 100 times higher the ratio falls to 3.2, and under one 1000 times higher it falls to 1.0, even though the background was subtracted perfectly. Counting longer helps slowly, because the ratio grows only with the square root of time. Recovering the first spectrum from the second would take an exposure 100 times longer.

A fluorescence fix is worth having in proportion to how much unwanted light it keeps off the detector. Methods that act before detection improve the noise, and methods that act afterwards only tidy the baseline.

## Fixes that act on the light

**Move the laser to the near-infrared.** Photons at 785 or 1064 nm cannot reach most electronic transitions, so less fluorescence is excited. The cost is the fourth-power law from part 2, a factor of about 4.7 in signal at 785 nm and 16 at 1064 nm relative to 532 nm, plus the detector limits described in part 3.

**Move it to the deep ultraviolet.** Below about 250 nm the whole Raman spectrum fits into a narrow window at shorter wavelengths than most fluorescence, so the two no longer overlap. Asher and Johnson showed this on coal liquid, a sample that fluoresces intensely under visible light.[^asher] Ultraviolet excitation can also resonate with electronic transitions and strengthen particular bands. The costs are expensive optics and a real risk of burning the sample.

**Bleach the sample first.** Many fluorophores are destroyed by prolonged exposure, so leaving the laser on for minutes can lower the background. It takes time, it is unpredictable, and the light that bleaches the impurity may also change the sample.

**Separate the two in time.** Raman scattering ends with the laser pulse, and fluorescence lingers for nanoseconds. A fast enough detector can keep one and reject the other. Part 7 covers this.

**Separate them by how they respond to the laser wavelength.** Raman bands follow the laser exactly and fluorescence barely moves. This is the basis of shifted-excitation Raman difference spectroscopy, the subject of part 5.

**Put the molecule on a metal surface.** Surface enhancement raises the Raman signal by many orders of magnitude and the metal quenches fluorescence from adsorbed molecules. Part 6 covers what that costs.

## Fixes that act on the data

When the background has already been recorded, the remaining option is to estimate it. The common methods fit a low-order polynomial under the bands,[^lieber] or a smooth curve that is penalized for rising above the data, as in asymmetric least squares built on the Whittaker smoother[^eilers] and its adaptive variants.[^zhang]

These methods are quick and need no extra hardware, and for moderate backgrounds they work well. They have two weaknesses besides the noise. Each has parameters, such as the polynomial order or the stiffness of the curve, and different settings give different spectra from the same data. They also assume the background is smoother than any Raman feature. A broad band, or a background with structure of its own, breaks that assumption, and the fit then removes signal or leaves background behind.

A review by Wei, Chen and Liu compares the instrumental and computational approaches in more detail.[^wei]

| Approach | What it relies on | Main cost |
|---|---|---|
| Near-infrared laser | Fewer electronic transitions are excited | Weaker scattering; detector limits |
| Deep-ultraviolet laser | Raman bands fall below the fluorescence | Sample damage; expensive optics |
| Photobleaching | Fluorophores are destroyed by light | Time; may alter the sample |
| Time gating | Raman is prompt and fluorescence is slow | Pulsed laser and fast detector |
| Shifted excitation | Raman follows the laser and fluorescence does not | Two laser lines; shot noise remains |
| Surface enhancement | Metal amplifies Raman and quenches fluorescence | Analyte must reach the surface |
| Baseline fitting | Background is smoother than the bands | Shot noise remains; depends on settings |

*Next: [SERDS, the shifted-excitation method](/writing/serds-shifting-the-laser/).*

*This article was rewritten in January 2027 as part of the series. An earlier correction, from December 2026, still applies: the first version said that SERDS came from the Grant Lab. Shreve, Cherepy and Mathies introduced it in 1992, as part 5 describes.*

[^lakowicz]: Lakowicz, J. R. *Principles of Fluorescence Spectroscopy*, 3rd ed.; Springer: New York, 2006. DOI: [10.1007/978-0-387-46312-4](https://doi.org/10.1007/978-0-387-46312-4)
[^mccreery]: McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*; Wiley: New York, 2000. DOI: [10.1002/0471721646](https://doi.org/10.1002/0471721646)
[^asher]: Asher, S. A.; Johnson, C. R. Raman Spectroscopy of a Coal Liquid Shows That Fluorescence Interference Is Minimized with Ultraviolet Excitation. *Science* **1984**, *225*, 311–313. DOI: [10.1126/science.6740313](https://doi.org/10.1126/science.6740313)
[^lieber]: Lieber, C. A.; Mahadevan-Jansen, A. Automated Method for Subtraction of Fluorescence from Biological Raman Spectra. *Appl. Spectrosc.* **2003**, *57*, 1363–1367. DOI: [10.1366/000370203322554518](https://doi.org/10.1366/000370203322554518)
[^eilers]: Eilers, P. H. C. A Perfect Smoother. *Anal. Chem.* **2003**, *75*, 3631–3636. DOI: [10.1021/ac034173t](https://doi.org/10.1021/ac034173t)
[^zhang]: Zhang, Z.-M.; Chen, S.; Liang, Y.-Z. Baseline Correction Using Adaptive Iteratively Reweighted Penalized Least Squares. *Analyst* **2010**, *135*, 1138. DOI: [10.1039/b922045c](https://doi.org/10.1039/b922045c)
[^wei]: Wei, D.; Chen, S.; Liu, Q. Review of Fluorescence Suppression Techniques in Raman Spectroscopy. *Appl. Spectrosc. Rev.* **2015**, *50*, 387–406. DOI: [10.1080/05704928.2014.999936](https://doi.org/10.1080/05704928.2014.999936)
