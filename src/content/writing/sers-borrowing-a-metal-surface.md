---
title: "SERS: borrowing a metal surface"
summary: "Molecules on nanostructured silver or gold can scatter a million times more Raman light. Where the enhancement comes from, why it reaches only a few nanometres, and why it is hard to make quantitative."
date: 2027-01-01
series: 6
draft: false
---

The methods in parts 4 and 5 remove what hides the Raman signal. Surface-enhanced Raman scattering, SERS, goes after the other side of the ratio and makes the signal itself larger, by factors that can reach a million or more.

## An accident with a silver electrode

In 1974 Fleischmann, Hendra and McQuillan recorded unexpectedly strong Raman spectra of pyridine on a silver electrode that had been roughened electrochemically.[^fleischmann] They put it down to the larger surface area, which holds more molecules.

Three years later two groups showed that area could not account for it. Jeanmaire and Van Duyne,[^jeanmaire] and separately Albrecht and Creighton,[^albrecht] worked out that each adsorbed molecule was scattering about 10<sup>5</sup> to 10<sup>6</sup> times more than it would in solution. The surface was changing the scattering itself.

## Where the enhancement comes from

Most of it is electromagnetic.[^moskovits] The conduction electrons in a small particle of silver or gold can oscillate together, and at the right wavelength the light drives that oscillation resonantly. This is a localized surface plasmon. The particle then acts as an antenna, concentrating the light's electric field into a thin shell around itself, strongest at sharp features and along the direction of the field (Figure 1b).

A molecule in that shell is enhanced twice. The stronger local field induces a larger dipole, and the particle then helps that dipole radiate. Each step scales with the square of the field enhancement, so the Raman signal scales roughly with its fourth power. A tenfold increase in field gives something like ten thousand times more signal.[^stiles]

A second, smaller contribution is chemical. A molecule bonded to the metal can exchange charge with it, which changes its polarizability. This effect depends on the particular molecule and surface.

<figure>
<img src="/images/writing/sers-distance.svg" alt="Left, three curves of SERS signal against distance from the metal surface, for particle radii of 10, 20 and 40 nanometres, all falling steeply within 10 nanometres. Right, a map of the field around a spherical metal particle, strongest at the two poles along the field direction." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) How the SERS signal from a layer of molecules falls with its distance from a spherical particle, calculated from the (1 + <em>d</em>/<em>a</em>)<sup>−10</sup> dependence given by Stiles et al. (ref 5), where <em>a</em> is the particle radius. (b) Schematic of the fourth power of the field around a small sphere, with the light polarized along <em>E</em>. The scale is illustrative.</figcaption>
</figure>

## The enhancement is a surface effect

The field around the particle falls off quickly, and the fourth power of a quantity that falls off quickly falls off faster still. For a layer of molecules at distance *d* from a sphere of radius *a*, the signal goes as (1 + *d*/*a*)<sup>−10</sup>.[^stiles] Figure 1a plots it. For a particle 20 nm in radius the signal is down to 61% at 1 nm from the surface and to 11% at 5 nm.

So SERS reports on the first layer or two of molecules, and everything further away is effectively invisible. That has practical consequences in both directions. A molecule that binds to the metal, such as a thiol or an amine, can be detected at very low concentration in a mixture. A molecule that does not bind may give nothing, however much of it is in solution. Chemists get around this with surface coatings that capture the analyte, and the coating becomes part of the method.

The surface also helps with fluorescence. An excited molecule close to a metal can hand its energy to the metal before it has time to emit, so fluorescence from adsorbed molecules is quenched while their Raman signal is amplified.

## Hot spots

The enhancement is far from uniform. It is highest in the gaps between particles that nearly touch, where the field is squeezed into a nanometre-scale volume. Fang, Seong and Dlott measured the spread on a silver-coated nanosphere surface. Local enhancement factors ran from about 3 × 10<sup>4</sup> to 4 × 10<sup>10</sup>. The hottest sites made up 63 of every million, and they produced 24% of the total signal.[^fang]

That distribution explains the excitement of 1997, when two groups reported Raman spectra from single molecules.[^nie]<sup>,</sup>[^kneipp] It also explains the main difficulty. A signal dominated by rare sites depends on how many of those sites a particular substrate happens to have, and on whether the analyte finds them.

The early single-molecule papers quoted enhancement factors as high as 10<sup>14</sup>. Le Ru and co-workers later measured the numbers carefully and concluded that the largest single-molecule factors are of the order of 10<sup>10</sup>, and that 10<sup>7</sup> is enough to detect one molecule. They also set out several definitions of the enhancement factor, which give different numbers for the same substrate.[^leru] When a paper quotes an enhancement factor, check which definition it used.

## Using it

SERS substrates come in three broad kinds: colloidal silver or gold particles, which are cheap and are often aggregated with salt to create gaps; roughened or nanostructured metal films; and particles assembled or fabricated into regular arrays, which give up some enhancement for better uniformity.

Three cautions apply to most SERS measurements.[^langer]

- The spectrum is of the adsorbed molecule. Bands can shift and change in relative height compared with the ordinary Raman spectrum, because bonding and orientation at the surface matter.
- Intensities vary from spot to spot and batch to batch. Quantitative work usually needs an internal standard, many sampled spots, or both.
- The laser has to match the plasmon. A substrate tuned for 785 nm may do little at 532 nm.

SERS remains the most sensitive form of Raman spectroscopy, and it asks for as much attention to the substrate chemistry as to the spectrometer. The same physics applied to a single sharp metal tip gives tip-enhanced Raman, which appears in part 9.

*Next: [time-gated Raman](/writing/time-gated-raman/).*

[^fleischmann]: Fleischmann, M.; Hendra, P. J.; McQuillan, A. J. Raman Spectra of Pyridine Adsorbed at a Silver Electrode. *Chem. Phys. Lett.* **1974**, *26*, 163–166. DOI: [10.1016/0009-2614(74)85388-1](https://doi.org/10.1016/0009-2614(74)85388-1)
[^jeanmaire]: Jeanmaire, D. L.; Van Duyne, R. P. Surface Raman Spectroelectrochemistry. *J. Electroanal. Chem. Interfacial Electrochem.* **1977**, *84*, 1–20. DOI: [10.1016/S0022-0728(77)80224-6](https://doi.org/10.1016/S0022-0728(77)80224-6)
[^albrecht]: Albrecht, M. G.; Creighton, J. A. Anomalously Intense Raman Spectra of Pyridine at a Silver Electrode. *J. Am. Chem. Soc.* **1977**, *99*, 5215–5217. DOI: [10.1021/ja00457a071](https://doi.org/10.1021/ja00457a071)
[^moskovits]: Moskovits, M. Surface-Enhanced Spectroscopy. *Rev. Mod. Phys.* **1985**, *57*, 783–826. DOI: [10.1103/RevModPhys.57.783](https://doi.org/10.1103/RevModPhys.57.783)
[^stiles]: Stiles, P. L.; Dieringer, J. A.; Shah, N. C.; Van Duyne, R. P. Surface-Enhanced Raman Spectroscopy. *Annu. Rev. Anal. Chem.* **2008**, *1*, 601–626. DOI: [10.1146/annurev.anchem.1.031207.112814](https://doi.org/10.1146/annurev.anchem.1.031207.112814)
[^fang]: Fang, Y.; Seong, N.-H.; Dlott, D. D. Measurement of the Distribution of Site Enhancements in Surface-Enhanced Raman Scattering. *Science* **2008**, *321*, 388–392. DOI: [10.1126/science.1159499](https://doi.org/10.1126/science.1159499)
[^nie]: Nie, S.; Emory, S. R. Probing Single Molecules and Single Nanoparticles by Surface-Enhanced Raman Scattering. *Science* **1997**, *275*, 1102–1106. DOI: [10.1126/science.275.5303.1102](https://doi.org/10.1126/science.275.5303.1102)
[^kneipp]: Kneipp, K.; Wang, Y.; Kneipp, H.; Perelman, L. T.; Itzkan, I.; Dasari, R. R.; Feld, M. S. Single Molecule Detection Using Surface-Enhanced Raman Scattering (SERS). *Phys. Rev. Lett.* **1997**, *78*, 1667–1670. DOI: [10.1103/PhysRevLett.78.1667](https://doi.org/10.1103/PhysRevLett.78.1667)
[^leru]: Le Ru, E. C.; Blackie, E.; Meyer, M.; Etchegoin, P. G. Surface Enhanced Raman Scattering Enhancement Factors: A Comprehensive Study. *J. Phys. Chem. C* **2007**, *111*, 13794–13803. DOI: [10.1021/jp0687908](https://doi.org/10.1021/jp0687908)
[^langer]: Langer, J.; et al. Present and Future of Surface-Enhanced Raman Scattering. *ACS Nano* **2020**, *14*, 28–117. DOI: [10.1021/acsnano.9b04224](https://doi.org/10.1021/acsnano.9b04224)
