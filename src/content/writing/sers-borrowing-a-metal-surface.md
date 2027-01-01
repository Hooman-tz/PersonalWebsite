---
title: "SERS: making a faint signal loud with silver and gold"
summary: "Molecules on roughened silver or gold can scatter a million times more Raman light. Why that happens, why it only works very close to the metal, and what to watch for."
date: 2027-01-01
series: 6
draft: false
---

Suppose the molecule you want is there at a tiny concentration. A normal Raman measurement sees the solvent and nothing else. Put a few silver or gold nanoparticles in the drop, and the same molecule can suddenly give a clear spectrum. This is surface-enhanced Raman scattering (SERS).

## It was found by accident, then misread

In 1974 Fleischmann, Hendra and McQuillan saw unexpectedly strong spectra of pyridine on a silver electrode they had roughened.[^fleischmann] They put it down to the larger surface area holding more molecules.

Three years later Jeanmaire and Van Duyne,[^jeanmaire] and separately Albrecht and Creighton,[^albrecht] showed that area could not explain it. Each molecule on the surface was scattering roughly 100 000 to 1 000 000 times more than in solution.

## The metal acts as an antenna

In a tiny particle of silver or gold the free electrons can slosh back and forth together, and light of the right colour drives them strongly. This is called a localized surface plasmon. It concentrates the light's electric field into a thin shell around the particle (Figure 1b).[^moskovits]

A molecule in that shell wins twice: the stronger field drives a bigger induced dipole, and the particle helps that dipole radiate. The result is that the signal grows roughly as the fourth power of the field, $|E|^4$, so a field 10 times stronger gives about 10 000 times more signal.[^stiles] A smaller chemical effect, from charge exchange between a bonded molecule and the metal, adds to it.

<figure>
<img src="/images/writing/sers-distance.svg" alt="Left, SERS signal against distance from the surface for particle radii of 10, 20 and 40 nanometres, all falling steeply within 10 nanometres. Right, the field around a spherical metal particle, strongest at the poles along the field direction." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) Signal against distance from a sphere of radius $a$, calculated from $(1 + d/a)^{-10}$ as given by Stiles et al. (b) Schematic of the fourth power of the field around a small sphere, with light polarized along $E$.

</figcaption>
</figure>

## You have to be touching, or very nearly

The field dies quickly with distance, and its fourth power dies faster still. For molecules a distance $d$ from a sphere of radius $a$, the signal goes as $(1 + d/a)^{-10}$.[^stiles] On a particle 20 nm in radius you keep 61% at 1 nm from the surface and 11% at 5 nm.

So SERS reports on the first layer or two of molecules. A compound that sticks to the metal, such as a thiol or an amine, can be picked out of a mixture at very low concentration. A compound that does not stick may give nothing at all, however much is in solution. Coatings that capture the target get round this, and then the coating is part of your method.

Closeness to metal has a bonus: it quenches fluorescence from the adsorbed molecules, because they hand their energy to the metal before they can emit.

## Hot spots, and why numbers vary

The strongest enhancement sits in the gaps between particles that almost touch. Fang, Seong and Dlott measured the spread on a silver-coated surface: local enhancement ran from about 3 × 10<sup>4</sup> to 4 × 10<sup>10</sup>, and the hottest 63 sites in every million produced 24% of the signal.[^fang]

This is how spectra from single molecules became possible, reported by two groups in 1997.[^nie]<sup>,</sup>[^kneipp] It is also why two substrates, or two spots on one substrate, can give very different intensities. Early single-molecule papers quoted factors up to 10<sup>14</sup>. Careful measurements by Le Ru and co-workers put the largest at about 10<sup>10</sup> and found 10<sup>7</sup> enough to detect one molecule.[^leru] When you see an enhancement factor, check how it was defined.

## Before you trust a SERS result

You can use colloidal particles (cheap, often clumped with salt to make gaps), roughened films or ordered arrays (less enhancement, better uniformity). Whichever you choose:[^langer]

- Compare with care. Peaks can shift and change in relative height because the molecule is bonded and oriented on the surface.
- Quantify with an internal standard, many spots or both.
- Match the laser to the substrate. One tuned for 785 nm may do little at 532 nm.

## What to take away

- SERS can raise the signal by a factor of a million or more, mostly through the metal's electric field.
- It only sees molecules within a few nanometres of the surface.
- The substrate deserves as much attention as the spectrometer.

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
