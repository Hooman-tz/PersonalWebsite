---
title: "Raman imaging, and how to choose a method"
summary: "A Raman image is a spectrum at every point of a sample. What sets its resolution and its recording time, how to see below a surface or below the diffraction limit, and a summary table for the whole series."
date: 2027-01-01
series: 9
draft: false
---

A single Raman spectrum says what is in the laser spot. Move the spot over a grid, record a spectrum at each point, and the result is a chemical image: a map of where each component is, made without stains or labels. Delhaye and Dhamelincourt described the first laser Raman microprobe and microscope in 1975.[^delhaye]

The data are a cube with two spatial axes and one spectral axis. A modest map of 100 by 100 points with 1000 spectral channels holds ten million numbers. Two questions decide whether the cube is worth recording: how fine the detail can be, and how long it takes.

## How fine

A microscope objective cannot focus light to a point. The smallest spot it can make is set by diffraction, and two features closer than about 0.61*λ*/NA cannot be told apart, where NA is the numerical aperture of the objective.[^opilik] Figure 1a plots that distance. With a 532 nm laser and a dry objective of NA 0.9 it is 361 nm. With 785 nm it is 532 nm. An oil-immersion objective of NA 1.4 brings 532 nm light down to 232 nm.

<figure>
<img src="/images/writing/raman-imaging.svg" alt="Left, the smallest resolved distance against numerical aperture for 532 and 785 nanometre lasers, falling from over a micrometre at low aperture to a few hundred nanometres at high aperture. Right, the time to record a map against the number of points, for dwell times of one second, ten milliseconds and one microsecond." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) The diffraction-limited lateral resolution, 0.61<em>λ</em>/NA, for two laser wavelengths. (b) The time needed to record a map, as the number of points multiplied by the time spent at each one. Both axes in (b) are logarithmic.</figcaption>
</figure>

Those are best cases for a thin, flat, transparent sample. Along the optical axis the resolution is several times worse, and in a scattering sample such as tissue or powder the light spreads and the sampled volume grows. The step between points should also be smaller than the spot, or the map will miss features between them.

## How long

A point-by-point map takes the number of points multiplied by the time at each one (Figure 1b). Spontaneous Raman scattering is weak, so a good spectrum typically needs between a fraction of a second and several seconds. At one second per point a 256 by 256 map takes 18 hours. At 10 ms per point it takes 11 minutes, and the spectra are correspondingly noisier.

There are three ways to shorten it.[^stewart] Line scanning spreads the laser into a line and uses the long axis of the detector for position, so a whole row of spectra is read at once. Wide-field imaging lights the entire field and records one image per wavenumber through a tunable filter, which is efficient when only a few bands matter. Coherent methods change the scattering itself: an SRS microscope spends about a microsecond per point and records the same 256 by 256 frame in under a tenth of a second, for one band at a time (part 8).

Long maps have their own failure modes. Focus drifts as the sample surface rises and falls, fluorescence varies from point to point, and a crash at hour ten loses the run. I have written separately about [the software side of that problem](/writing/a-raman-instrument-that-scans-on-its-own/).

## From a cube to a picture

The simplest image plots the area of one band at each point, which shows where one compound is. It works when that band belongs to one component only.

When bands overlap, multivariate methods use the whole spectrum. Principal component analysis and cluster analysis group points with similar spectra without being told what to look for. Curve resolution methods go further and estimate the spectra of the pure components along with their maps. All of them will find patterns in noise and background if given the chance, so cosmic-ray removal and a consistent background treatment (part 4) come first.

## Below the surface

A confocal microscope can focus some way into a clear sample and hardly at all into a turbid one. Spatially offset Raman spectroscopy, SORS, reaches further. Light that has scattered many times inside the sample emerges away from the point where the laser entered, so collecting at an offset of a few millimetres favours photons from deeper layers. Comparing spectra at several offsets separates the surface from what lies beneath.

Matousek and co-workers introduced it with a powder layer hidden under a millimetre of another powder.[^matousek] It has since been used to identify pharmaceuticals through their packaging,[^eliasson] and it is being developed for measuring bone and tissue through skin.[^mosca]

## Below the diffraction limit

Part 6 described how a metal nanostructure concentrates light into a few nanometres. Tip-enhanced Raman spectroscopy, TERS, uses a single sharp metal tip, held by a scanning probe microscope, as a movable hot spot. The resolution is then set by the tip, and the first demonstration in 2000 resolved features far smaller than the wavelength.[^stockle] Under ultrahigh vacuum at low temperature, the method has since mapped the vibrations within a single molecule.[^zhang] TERS is slow, and its results depend strongly on the tip. It remains a specialist technique.

## Resonance Raman

One more variant belongs in the list. If the laser wavelength falls within an electronic absorption band of the molecule, the vibrations coupled to that transition are enhanced by several orders of magnitude.[^efremov] This makes it possible to pick one chromophore, such as a haem group or a carotenoid, out of a complex mixture. The deep-ultraviolet instrument on the Perseverance rover uses the same idea at 248.6 nm to look for aromatic organic molecules in Martian rocks.[^bhartia] The risks are fluorescence and photodamage, since the sample is now absorbing the laser.

## Choosing a method

The table gathers the series into one place. Most problems start in the first row, and move down only when something specific goes wrong.

| Method | What it adds | Main cost | Part |
|---|---|---|---|
| Spontaneous Raman, visible laser | Full spectrum, simple instrument, strongest scattering | Fluorescence in many real samples | 2, 3 |
| Near-infrared or FT-Raman | Less fluorescence excited | Weaker scattering, detector limits | 3, 4 |
| SERDS | Cancels background without a fitted baseline | Two laser lines; shot noise remains | 5 |
| SERS | Signal larger by many orders of magnitude | Analyte must adsorb; hard to quantify | 6 |
| Time-gated Raman | Rejects slow fluorescence and ambient light | Pulsed laser, fast detector | 7 |
| Resonance Raman | Selects one chromophore | Absorption, damage, fluorescence | 9 |
| SRS and CARS | Imaging at up to video rate | Two ultrafast lasers; one band at a time | 8 |
| SORS | Spectra from millimetres below a surface | Lower spatial resolution | 9 |
| TERS | Resolution of nanometres | Slow; depends on the tip | 9 |

The rows can be combined. The charge-shifting SERDS work cited in part 5, for example, was also applied to subsurface measurements with SORS.

*This is the last part of the series. It starts with [what a spectrum tells you](/writing/what-a-spectrum-tells-you/).*

[^delhaye]: Delhaye, M.; Dhamelincourt, P. Raman Microprobe and Microscope with Laser Excitation. *J. Raman Spectrosc.* **1975**, *3*, 33–43. DOI: [10.1002/jrs.1250030105](https://doi.org/10.1002/jrs.1250030105)
[^opilik]: Opilik, L.; Schmid, T.; Zenobi, R. Modern Raman Imaging: Vibrational Spectroscopy on the Micrometer and Nanometer Scales. *Annu. Rev. Anal. Chem.* **2013**, *6*, 379–398. DOI: [10.1146/annurev-anchem-062012-092646](https://doi.org/10.1146/annurev-anchem-062012-092646)
[^stewart]: Stewart, S.; Priore, R. J.; Nelson, M. P.; Treado, P. J. Raman Imaging. *Annu. Rev. Anal. Chem.* **2012**, *5*, 337–360. DOI: [10.1146/annurev-anchem-062011-143152](https://doi.org/10.1146/annurev-anchem-062011-143152)
[^matousek]: Matousek, P.; Clark, I. P.; Draper, E. R. C.; Morris, M. D.; Goodship, A. E.; Everall, N.; Towrie, M.; Finney, W. F.; Parker, A. W. Subsurface Probing in Diffusely Scattering Media Using Spatially Offset Raman Spectroscopy. *Appl. Spectrosc.* **2005**, *59*, 393–400. DOI: [10.1366/0003702053641450](https://doi.org/10.1366/0003702053641450)
[^eliasson]: Eliasson, C.; Matousek, P. Noninvasive Authentication of Pharmaceutical Products through Packaging Using Spatially Offset Raman Spectroscopy. *Anal. Chem.* **2007**, *79*, 1696–1701. DOI: [10.1021/ac062223z](https://doi.org/10.1021/ac062223z)
[^mosca]: Mosca, S.; Conti, C.; Stone, N.; Matousek, P. Spatially Offset Raman Spectroscopy. *Nat. Rev. Methods Primers* **2021**, *1*, 21. DOI: [10.1038/s43586-021-00019-0](https://doi.org/10.1038/s43586-021-00019-0)
[^stockle]: Stöckle, R. M.; Suh, Y. D.; Deckert, V.; Zenobi, R. Nanoscale Chemical Analysis by Tip-Enhanced Raman Spectroscopy. *Chem. Phys. Lett.* **2000**, *318*, 131–136. DOI: [10.1016/S0009-2614(99)01451-7](https://doi.org/10.1016/S0009-2614(99)01451-7)
[^zhang]: Zhang, R.; Zhang, Y.; Dong, Z. C.; Jiang, S.; Zhang, C.; Chen, L. G.; Zhang, L.; Liao, Y.; Aizpurua, J.; Luo, Y.; Yang, J. L.; Hou, J. G. Chemical Mapping of a Single Molecule by Plasmon-Enhanced Raman Scattering. *Nature* **2013**, *498*, 82–86. DOI: [10.1038/nature12151](https://doi.org/10.1038/nature12151)
[^efremov]: Efremov, E. V.; Ariese, F.; Gooijer, C. Achievements in Resonance Raman Spectroscopy. *Anal. Chim. Acta* **2008**, *606*, 119–134. DOI: [10.1016/j.aca.2007.11.006](https://doi.org/10.1016/j.aca.2007.11.006)
[^bhartia]: Bhartia, R.; et al. Perseverance's Scanning Habitable Environments with Raman and Luminescence for Organics and Chemicals (SHERLOC) Investigation. *Space Sci. Rev.* **2021**, *217*, 58. DOI: [10.1007/s11214-021-00812-z](https://doi.org/10.1007/s11214-021-00812-z)


