---
title: "How Raman scattering works"
summary: "A small share of scattered light changes colour by exactly the energy of a molecular vibration. Where that shift comes from, why it is weak, and what the two halves of a Raman spectrum mean."
date: 2027-01-01
series: 2
draft: false
---

In March 1928 C. V. Raman and K. S. Krishnan reported that when a liquid scatters light, a faint part of the scattered light has changed colour.[^raman] They used sunlight and coloured glass filters. Grigory Landsberg and Leonid Mandelstam saw the same effect in quartz that year, working independently in Moscow.[^landsberg] Adolf Smekal had predicted it from quantum theory five years earlier.[^smekal] Raman received the Nobel Prize in Physics in 1930, and the effect kept his name.

## Where the shift comes from

Light is an oscillating electric field. When it passes a molecule it pushes the electrons one way and the nuclei the other, and so induces a small dipole that oscillates at the light's frequency. How large that dipole is for a given field is the molecule's polarizability, *α*.

An oscillating dipole radiates. If *α* were constant, the radiated light would have the same frequency as the incoming light. This is Rayleigh scattering, and it accounts for almost all the scattered light.

A molecule also vibrates, and for many vibrations the polarizability changes as the bonds stretch and bend. The induced dipole is then modulated at the vibrational frequency, in the way a radio carrier is modulated by a signal. The result is two weak sidebands, one below the laser frequency by the vibrational frequency and one above it.[^long]

The quantum picture gives the same answer (Figure 1a). The photon lifts the molecule to a short-lived virtual state, which is a distortion of the electron cloud and not one of the molecule's own levels. If the molecule returns to the level it started from, the photon leaves unchanged. If it returns one vibrational level higher, the photon leaves with less energy: Stokes scattering. If it started in an excited vibrational level and returns to the ground level, the photon leaves with more: anti-Stokes scattering.

<figure>
<img src="/images/writing/raman-effect.svg" alt="Left, an energy level diagram of Rayleigh, Stokes and anti-Stokes scattering through a virtual state. Right, a calculated spectrum with three Stokes bands at 218, 314 and 459 wavenumbers and three weaker anti-Stokes bands mirrored on the other side of the laser line." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) Rayleigh, Stokes and anti-Stokes scattering. Upward arrows are the laser photon and downward arrows the scattered photon. (b) The three low-frequency bands of carbon tetrachloride on both sides of a 532 nm laser line, calculated for 295 K. Band positions are the known ones; the Stokes heights are illustrative. The number above each anti-Stokes band is its calculated intensity relative to its Stokes partner.</figcaption>
</figure>

## The Raman shift

A Raman spectrum is plotted against the Raman shift, the difference in wavenumber between the laser and the scattered light:

<p class="eq">Δ<em>ν̃</em> = 1/<em>λ</em><sub>laser</sub> − 1/<em>λ</em><sub>scattered</sub></p>

The shift belongs to the molecule and does not depend on the laser. A band at 1000 cm<sup>−1</sup> appears at 561.9 nm with a 532 nm laser and at 851.9 nm with a 785 nm laser, and it is the same band. This is why spectra from different instruments can be compared, and it is the property that shifted-excitation methods use in part 5.

## Why anti-Stokes is weaker

Anti-Stokes scattering needs a molecule that is already vibrating. Part 1 showed that at room temperature nearly all molecules sit in the lowest vibrational level, so few can take part. The ratio of the two intensities for a band at shift *ν̃* is[^long]

<p class="eq"><em>I</em><sub>anti-Stokes</sub>/<em>I</em><sub>Stokes</sub> = [(<em>ν̃</em><sub>0</sub> + <em>ν̃</em>)/(<em>ν̃</em><sub>0</sub> − <em>ν̃</em>)]<sup>4</sup> exp(−<em>hcν̃</em>/<em>kT</em>)</p>

where *ν̃*<sub>0</sub> is the laser wavenumber. For the three carbon tetrachloride bands in Figure 1b the ratio is 0.38 at 218 cm<sup>−1</sup>, 0.25 at 314 cm<sup>−1</sup> and 0.13 at 459 cm<sup>−1</sup>. By 1600 cm<sup>−1</sup> it has fallen below one in a thousand. Most instruments therefore record only the Stokes side. The ratio is still useful, because it depends on temperature and little else, so a pair of bands can act as a thermometer for the spot under the laser.

## Which vibrations appear

A vibration appears in the Raman spectrum if it changes the polarizability. It appears in the infrared spectrum if it changes the dipole moment. The two rules pick out different vibrations, so the two spectra complement each other.[^hollas]

Carbon dioxide shows it cleanly. In the symmetric stretch both oxygen atoms move outward together. The dipole stays zero while the electron cloud swells and shrinks, and the vibration appears near 1388 cm<sup>−1</sup> in the Raman spectrum only. In the antisymmetric stretch one bond shortens as the other lengthens. Now the dipole changes and the polarizability, to first order, does not, and the band appears at 2349 cm<sup>−1</sup> in the infrared only. For any molecule with a centre of symmetry, no vibration is active in both.

Two practical consequences follow. Symmetric, electron-rich bonds such as C=C, S–S and aromatic rings scatter strongly, which is why Raman suits carbon materials, polymers and minerals. Water has a large dipole and a small polarizability change, so it absorbs infrared strongly and scatters weakly. A Raman spectrum of a solute in water is mostly a spectrum of the solute.

Most of the bands that identify a compound fall between about 400 and 1800 cm<sup>−1</sup>, the fingerprint region, with C–H, N–H and O–H stretches higher up, from about 2800 to 3600 cm<sup>−1</sup>. Published tables list the assignments for common materials.[^butler]

## The price

Raman scattering is weak. The differential cross-section of a typical band of a common liquid, excited with visible light, is of the order of 10<sup>−30</sup> to 10<sup>−29</sup> cm<sup>2</sup> per molecule per steradian.[^mccreery] An absorption band in the infrared, or a fluorescence transition, is stronger by many orders of magnitude.

The scattered power also depends steeply on colour: it grows with the fourth power of the scattered light's frequency.[^long] Moving the laser from 532 to 785 nm makes the same band about 4.7 times weaker, and moving to 1064 nm makes it 16 times weaker. That trade, against the advantages of longer wavelengths, shapes most choices about instruments, which is the subject of the next part.

*Next: [inside a Raman instrument](/writing/inside-a-raman-instrument/).*

[^raman]: Raman, C. V.; Krishnan, K. S. A New Type of Secondary Radiation. *Nature* **1928**, *121*, 501–502. DOI: [10.1038/121501c0](https://doi.org/10.1038/121501c0)
[^landsberg]: Landsberg, G.; Mandelstam, L. Eine neue Erscheinung bei der Lichtzerstreuung in Krystallen. *Naturwissenschaften* **1928**, *16*, 557–558. DOI: [10.1007/BF01506807](https://doi.org/10.1007/BF01506807)
[^smekal]: Smekal, A. Zur Quantentheorie der Dispersion. *Naturwissenschaften* **1923**, *11*, 873–875. DOI: [10.1007/BF01576902](https://doi.org/10.1007/BF01576902)
[^long]: Long, D. A. *The Raman Effect: A Unified Treatment of the Theory of Raman Scattering by Molecules*; Wiley: Chichester, U.K., 2002. DOI: [10.1002/0470845767](https://doi.org/10.1002/0470845767)
[^hollas]: Hollas, J. M. *Modern Spectroscopy*, 4th ed.; Wiley: Chichester, U.K., 2004.
[^butler]: Butler, H. J.; Ashton, L.; Bird, B.; Cinque, G.; Curtis, K.; Dorney, J.; Esmonde-White, K.; Fullwood, N. J.; Gardner, B.; Martin-Hirsch, P. L.; Walsh, M. J.; McAinsh, M. R.; Stone, N.; Martin, F. L. Using Raman Spectroscopy to Characterize Biological Materials. *Nat. Protoc.* **2016**, *11*, 664–687. DOI: [10.1038/nprot.2016.036](https://doi.org/10.1038/nprot.2016.036)
[^mccreery]: McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*; Wiley: New York, 2000. DOI: [10.1002/0471721646](https://doi.org/10.1002/0471721646)
