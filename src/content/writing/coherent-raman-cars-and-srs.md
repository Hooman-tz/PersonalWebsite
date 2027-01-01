---
title: "CARS and SRS: two lasers that push molecules in step"
summary: "Ordinary Raman imaging is slow. Driving a vibration with two synchronized pulses makes it fast enough for living tissue. Here is how the two main methods work and differ."
date: 2027-01-01
series: 8
draft: false
---

You want a chemical image of a piece of tissue, 256 by 256 points. At one second per point, ordinary Raman microscopy needs 18 hours, and your sample will not wait.

The problem is that spontaneous Raman scattering leaves it to chance. Coherent methods stop waiting and drive the vibration on purpose.

## Push at the right rhythm

Think of pushing a child on a swing. Push at the swing's own rhythm and the motion builds.

To do this to a bond you use two pulsed beams: a pump at frequency $\omega_\mathrm{p}$ and a lower-frequency "Stokes" beam at $\omega_\mathrm{S}$. Overlapped in time and focused on one spot, their combined intensity beats at the difference, $\omega_\mathrm{p} - \omega_\mathrm{S}$. Tune that difference to a molecular vibration and the beat pushes it. All the molecules in the focus now vibrate in step, and they interact with light far more strongly than molecules vibrating at random. You can read the result in two ways (Figure 1a).

<figure>
<img src="/images/writing/coherent-raman.svg" alt="Left, energy level diagrams for spontaneous Raman, stimulated Raman scattering and coherent anti-Stokes Raman scattering. Right, line shapes: a symmetric SRS band, and CARS bands that become lopsided with a dip on one side as the nonresonant background grows." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) Spontaneous Raman, stimulated Raman scattering (SRS) and coherent anti-Stokes Raman scattering (CARS). Solid arrows are laser photons. (b) Calculated line shapes for a vibration with a half-width of 5 cm<sup>−1</sup>. The CARS curves have a nonresonant background of 0, 0.5 and 1.5 times the peak resonant amplitude, lightest to darkest.

</figcaption>
</figure>

## CARS: look for a new colour

In CARS a second pump photon scatters off the driven vibration and leaves at $2\omega_\mathrm{p} - \omega_\mathrm{S}$. That is bluer than both lasers, so a filter picks it out easily, and one-photon fluorescence, which is always redder than the excitation, stays out of the way.

Maker and Terhune observed the effect in 1965,[^maker] Duncan, Reintjes and Manuccia built a microscope on it in 1982,[^duncan] and Zumbusch, Holtom and Xie made three-dimensional imaging practical in 1999.[^zumbusch]

The catch is a background that has nothing to do with your vibration. Electrons in everything at the focus, water included, produce light at the same colour. It mixes with the real signal and bends the peak: the maximum shifts and a dip appears beside it (Figure 1b). So a CARS spectrum does not match an ordinary Raman spectrum. The signal also grows with the square of concentration, which is good for dense things such as lipid droplets and poor for dilute ones.[^evans]

## SRS: look for a tiny change in the lasers

Every time a molecule is driven into its vibration, one pump photon disappears and one Stokes photon appears. SRS measures that loss or gain. The effect was identified in 1962, soon after the laser.[^eckhardt]

The change is often smaller than one part in ten thousand and buried in laser noise. The fix is neat: switch one beam on and off millions of times a second and use a lock-in amplifier to find the same flicker appearing on the other. Ploetz and co-workers demonstrated SRS microscopy in 2007,[^ploetz] Freudiger and co-workers showed in 2008 that fast modulation made it sensitive enough for biology,[^freudiger] and two years later the same group imaged living skin at video rate.[^saar]

SRS behaves the way a chemist would hope. Its spectrum has the same shape as ordinary Raman, the signal is proportional to concentration and there is no CARS-type background,[^cheng] although effects such as two-photon absorption can add one in some samples.

## The price

You need two synchronized picosecond or femtosecond lasers kept precisely overlapped. In the basic form you get one vibration at a time, often the CH<sub>2</sub> stretch of lipids near 2850 cm<sup>−1</sup>; a full spectrum means retuning or a broadband setup.[^camp] And it is not a trace method: it images abundant things such as lipids, proteins and water.

Where it shines is fresh tissue. Stimulated Raman histology images surgical specimens in two bands and colours them to look like stained slides, within minutes and with no dyes.[^orringer] Combined with a neural network, it has been tested for diagnosing brain tumours during surgery.[^hollon]

You may also meet "pump–probe Raman" meaning something else: femtosecond stimulated Raman spectroscopy, where a first pulse starts a reaction and a Raman measurement follows at a chosen delay.[^kukura] That experiment resolves time, and the microscope resolves space.

## What to take away

- Coherent Raman drives a vibration with two lasers, which makes imaging much faster.
- CARS gives a new colour with a distorting background. SRS gives ordinary Raman line shapes.
- Both suit abundant molecules and one or a few bands at a time.

*Next: [Raman imaging, and how to choose a method](/writing/raman-imaging-and-choosing-a-method/).*

[^maker]: Maker, P. D.; Terhune, R. W. Study of Optical Effects Due to an Induced Polarization Third Order in the Electric Field Strength. *Phys. Rev.* **1965**, *137*, A801–A818. DOI: [10.1103/PhysRev.137.A801](https://doi.org/10.1103/PhysRev.137.A801)
[^duncan]: Duncan, M. D.; Reintjes, J.; Manuccia, T. J. Scanning Coherent Anti-Stokes Raman Microscope. *Opt. Lett.* **1982**, *7*, 350. DOI: [10.1364/OL.7.000350](https://doi.org/10.1364/OL.7.000350)
[^zumbusch]: Zumbusch, A.; Holtom, G. R.; Xie, X. S. Three-Dimensional Vibrational Imaging by Coherent Anti-Stokes Raman Scattering. *Phys. Rev. Lett.* **1999**, *82*, 4142–4145. DOI: [10.1103/PhysRevLett.82.4142](https://doi.org/10.1103/PhysRevLett.82.4142)
[^evans]: Evans, C. L.; Xie, X. S. Coherent Anti-Stokes Raman Scattering Microscopy: Chemical Imaging for Biology and Medicine. *Annu. Rev. Anal. Chem.* **2008**, *1*, 883–909. DOI: [10.1146/annurev.anchem.1.031207.112754](https://doi.org/10.1146/annurev.anchem.1.031207.112754)
[^eckhardt]: Eckhardt, G.; Hellwarth, R. W.; McClung, F. J.; Schwarz, S. E.; Weiner, D.; Woodbury, E. J. Stimulated Raman Scattering from Organic Liquids. *Phys. Rev. Lett.* **1962**, *9*, 455–457. DOI: [10.1103/PhysRevLett.9.455](https://doi.org/10.1103/PhysRevLett.9.455)
[^ploetz]: Ploetz, E.; Laimgruber, S.; Berner, S.; Zinth, W.; Gilch, P. Femtosecond Stimulated Raman Microscopy. *Appl. Phys. B: Lasers Opt.* **2007**, *87*, 389–393. DOI: [10.1007/s00340-007-2630-x](https://doi.org/10.1007/s00340-007-2630-x)
[^freudiger]: Freudiger, C. W.; Min, W.; Saar, B. G.; Lu, S.; Holtom, G. R.; He, C.; Tsai, J. C.; Kang, J. X.; Xie, X. S. Label-Free Biomedical Imaging with High Sensitivity by Stimulated Raman Scattering Microscopy. *Science* **2008**, *322*, 1857–1861. DOI: [10.1126/science.1165758](https://doi.org/10.1126/science.1165758)
[^saar]: Saar, B. G.; Freudiger, C. W.; Reichman, J.; Stanley, C. M.; Holtom, G. R.; Xie, X. S. Video-Rate Molecular Imaging in Vivo with Stimulated Raman Scattering. *Science* **2010**, *330*, 1368–1370. DOI: [10.1126/science.1197236](https://doi.org/10.1126/science.1197236)
[^cheng]: Cheng, J.-X.; Xie, X. S. Vibrational Spectroscopic Imaging of Living Systems: An Emerging Platform for Biology and Medicine. *Science* **2015**, *350*, aaa8870. DOI: [10.1126/science.aaa8870](https://doi.org/10.1126/science.aaa8870)
[^camp]: Camp, C. H., Jr.; Cicerone, M. T. Chemically Sensitive Bioimaging with Coherent Raman Scattering. *Nat. Photonics* **2015**, *9*, 295–305. DOI: [10.1038/nphoton.2015.60](https://doi.org/10.1038/nphoton.2015.60)
[^orringer]: Orringer, D. A.; et al. Rapid Intraoperative Histology of Unprocessed Surgical Specimens via Fibre-Laser-Based Stimulated Raman Scattering Microscopy. *Nat. Biomed. Eng.* **2017**, *1*, 0027. DOI: [10.1038/s41551-016-0027](https://doi.org/10.1038/s41551-016-0027)
[^hollon]: Hollon, T. C.; et al. Near Real-Time Intraoperative Brain Tumor Diagnosis Using Stimulated Raman Histology and Deep Neural Networks. *Nat. Med.* **2020**, *26*, 52–58. DOI: [10.1038/s41591-019-0715-9](https://doi.org/10.1038/s41591-019-0715-9)
[^kukura]: Kukura, P.; McCamant, D. W.; Mathies, R. A. Femtosecond Stimulated Raman Spectroscopy. *Annu. Rev. Phys. Chem.* **2007**, *58*, 461–488. DOI: [10.1146/annurev.physchem.58.032806.104456](https://doi.org/10.1146/annurev.physchem.58.032806.104456)
