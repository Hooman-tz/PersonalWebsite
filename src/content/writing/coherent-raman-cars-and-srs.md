---
title: "Pump and probe: CARS and SRS microscopy"
summary: "Two synchronized laser pulses can drive a vibration instead of waiting for it to scatter. That makes Raman imaging fast enough for living tissue. How CARS and SRS work, and how their signals differ."
date: 2027-01-01
series: 8
draft: false
---

Everything so far has been spontaneous Raman scattering: one laser goes in, and a few photons happen to scatter with a shift. For a single spectrum that is fine. For an image it is slow, since a map of 256 by 256 points at one second each takes 18 hours.

Coherent Raman methods attack the speed. They use two laser beams to drive a chosen vibration, so that all the molecules in the focus scatter together.

## Driving a vibration with two colours

Take two pulsed beams, a pump at frequency *ω*<sub>p</sub> and a second beam at a lower frequency *ω*<sub>S</sub>, called the Stokes beam because it sits where Stokes scattering would appear. Overlap them in time and focus them to the same spot. Their combined intensity beats at the difference frequency, *ω*<sub>p</sub> − *ω*<sub>S</sub>.

When that difference matches a molecular vibration, the beat pushes the vibration in step with itself, and every molecule in the focus oscillates with the same phase. In spontaneous scattering each molecule acts alone, with random phase. The driven, in-phase vibration interacts with the light far more strongly, and the result can be read in two ways (Figure 1a).

<figure>
<img src="/images/writing/coherent-raman.svg" alt="Left, energy level diagrams for spontaneous Raman, stimulated Raman scattering and coherent anti-Stokes Raman scattering. Right, calculated line shapes: a symmetric SRS band, and CARS bands that become more lopsided, with a dip on one side, as the nonresonant background grows." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) Spontaneous Raman scattering, stimulated Raman scattering (SRS) and coherent anti-Stokes Raman scattering (CARS). Solid arrows are laser photons, and the dotted arrow is a spontaneously scattered one. (b) Calculated line shapes for one vibration with a half-width of 5 cm<sup>−1</sup>. The CARS curves are for a nonresonant background of 0, 0.5 and 1.5 times the peak resonant amplitude, lightest to darkest, each normalized to its own maximum.</figcaption>
</figure>

## CARS: new light at a new colour

In coherent anti-Stokes Raman scattering, a second pump photon scatters off the driven vibration and leaves with extra energy, at 2*ω*<sub>p</sub> − *ω*<sub>S</sub>. That is bluer than both input beams, so it is easy to separate with a filter, and bluer than any one-photon fluorescence, which always appears on the red side.

Maker and Terhune observed the effect in 1965.[^maker] Duncan, Reintjes and Manuccia built a microscope around it in 1982,[^duncan] and the method took off in 1999 when Zumbusch, Holtom and Xie showed three-dimensional imaging with tightly focused near-infrared beams.[^zumbusch]

CARS has one built-in problem. The electrons of everything in the focus, including water, respond to the three fields and produce light at the same anti-Stokes frequency whether or not a vibration is in resonance. This nonresonant background interferes with the resonant signal. The measured line shape is the square of their sum, and it comes out lopsided, with its peak pulled to one side and a dip on the other (Figure 1b). In the calculated curves the peak moves by 2 cm<sup>−1</sup> when the background is half the resonant amplitude and by nearly 4 cm<sup>−1</sup> when it is one and a half times. CARS spectra therefore do not match spontaneous Raman spectra directly. The signal also grows with the square of concentration, which favours dense species such as lipid droplets and makes dilute ones hard to see.[^evans]

## SRS: a small change in the beams themselves

Stimulated Raman scattering looks at the two input beams. Each time a molecule is driven into its vibration, one pump photon is lost and one Stokes photon is gained. At resonance the pump comes out slightly weaker and the Stokes beam slightly stronger. The effect was identified in 1962, soon after the laser, when organic liquids in an intense ruby laser beam emitted new lines shifted by their Raman frequencies.[^eckhardt]

In a microscope the change is tiny, often less than one part in ten thousand of the beam, and it sits under laser noise that is much larger. The solution is a pump–probe measurement. One beam is switched on and off at megahertz frequencies, where the laser is quiet, and a lock-in amplifier picks out the matching modulation that appears on the other beam. Ploetz and co-workers demonstrated SRS microscopy with femtosecond pulses in 2007,[^ploetz] and Freudiger and co-workers showed in 2008 that megahertz modulation made it sensitive enough for biological imaging.[^freudiger] Two years later the same group reached video rate on living skin.[^saar]

The SRS signal has three convenient properties. No energy is exchanged away from a vibrational resonance, so there is no nonresonant background of the CARS kind, although other pump–probe effects such as two-photon absorption can add a background in some samples. The line shape is the same as in spontaneous Raman (Figure 1b), so existing spectra and assignments carry over. And the signal is proportional to concentration, which makes images straightforward to quantify.[^cheng]

## What you give up

A coherent Raman microscope needs two picosecond or femtosecond lasers, synchronized and overlapped in space and time. It is more expensive and harder to keep aligned than a spontaneous Raman microscope.

In its basic form it also measures one vibration at a time. Where a spontaneous spectrum gives every band at once, an SRS image is a map of one band, often the CH<sub>2</sub> stretch of lipids near 2850 cm<sup>−1</sup>. Recording a spectrum means tuning a laser and imaging again, or using broadband pulses and more elaborate detection.[^camp]

And it is not a trace method. The molecules that coherent Raman images well are the abundant ones: lipids, proteins, water, and drugs or labelled molecules at high local concentration.

## What it is used for

Speed and the absence of labels suit fresh tissue. Stimulated Raman histology images unprocessed surgical specimens in two bands and colours them to resemble the stained sections that pathologists read, within minutes and without freezing, sectioning or dyes.[^orringer] Combined with a neural network, it has been tested for diagnosing brain tumours during an operation.[^hollon]

"Pump–probe Raman" also has a second meaning. In femtosecond stimulated Raman spectroscopy a first pulse starts a photochemical reaction and a stimulated Raman measurement follows at a chosen delay, giving vibrational spectra of molecules as they react.[^kukura] The optics are related and the purpose differs: that experiment resolves time, and the microscope resolves space.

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
