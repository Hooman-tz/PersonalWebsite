---
title: "Raman mapping and imaging, and how to pick a method"
summary: "A Raman map is a spectrum at every point. Point mapping, line scanning and wide-field imaging, what limits detail and speed, and a table to choose a method."
date: 2027-01-01
series: 9
draft: false
---

A single spectrum tells you what is under the laser. Often the real question is where things are: is the drug spread evenly through the tablet, which grain in the rock is calcite, where do the fibres end and the filler begin?

Move the spot over a grid, record a spectrum at each point and you get a chemical map, with no stains or labels. Delhaye and Dhamelincourt described a laser Raman microprobe and microscope in 1975.[^delhaye]

## Mapping or imaging? Three ways to collect

The words are often used loosely. "Mapping" usually means the sample or the beam is stepped from place to place, and "imaging" that many places are recorded at once.[^stewart] There are three common arrangements (Figure 1a).

<figure>
<img src="/images/writing/raman-mapping.svg" alt="Top, grids showing point mapping with one lit cell, line scanning with one lit column and wide-field imaging with every cell lit. Bottom left, simulated spectra of two compounds with one band shaded. Bottom right, a simulated map of that band showing two round grains." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) Three ways to collect; the lit area is what is recorded at one time. (b) Spectra at two points of a simulated sample, offset for clarity. (c) The map made from the shaded band. Points 1 and 2 are where the spectra in (b) come from.

</figcaption>
</figure>

**Point mapping** focuses the laser to a spot, records a full spectrum, moves and repeats. It is the simplest and the usual choice for a Raman microscope, and it is the slowest.

**Line scanning** spreads the laser into a line. The camera records a spectrum for every point along the line at the same time, so the sample only has to move in one direction.

**Wide-field imaging** lights the whole area and photographs it through a tunable filter, one band at a time.[^stewart] It is quick when you need only a few bands and wasteful when you need the whole spectrum.

To build the picture in Figure 1c, take one band that belongs to the compound you care about and colour each point by its height there. Two grains of compound A appear in a background of compound B.

## A real one: a green rock

Figure 1 uses a made-up sample. Figure 2 is a measurement from our lab: a green rock, mapped at 831 points with a full SERDS spectrum (part 5) at each one.

<figure>
<img src="/images/writing/raman-mapping-measured.svg" alt="A photograph of a green rock and four maps of the same rock, showing where calcite, brucite, a layered double hydroxide and a serpentine mineral were found. Below, the four spectral signatures, each with up and down features at different wavenumbers." loading="lazy" />
<figcaption>

<strong>Figure 2.</strong> (a) Photograph and component maps of one rock, measured. Brightness is each component's share of the spectral signal, which is different from its fraction by mass. (b) The signature recovered for each component, in the colour of its map. Names were assigned by comparison with the RRUFF mineral library, and the layered double hydroxide assignment is tentative. Data: Grant Lab, serds.ca.

</figcaption>
</figure>

A curve resolution method (MCR-ALS) split the 831 spectra into a few recurring signatures and worked out each one's share of the signal at every point. The signatures were then matched to a reference library. The photograph shows pale and green patches, but not what they are made of. The maps put a name on each region.

Two things decide whether a map is worth recording: how fine it can be and how long it takes.

## How fine

A lens cannot focus light to a point. Two features closer than about $0.61\lambda/\mathrm{NA}$ blur together, where NA is the numerical aperture of the objective.[^opilik] With a 532 nm laser and an NA of 0.9 that is 361 nm. With 785 nm it is 532 nm (Figure 3a).

<figure>
<img src="/images/writing/raman-imaging.svg" alt="Left, smallest resolved distance against numerical aperture for 532 and 785 nanometre lasers. Right, time to record a map against the number of points, for one second, ten milliseconds and one microsecond per point." loading="lazy" />
<figcaption>

<strong>Figure 3.</strong> (a) Diffraction-limited lateral resolution for two lasers. (b) Recording time, the number of points multiplied by the time at each. Both axes in (b) are logarithmic.

</figcaption>
</figure>

Treat those as best cases for a thin, flat, clear sample. Depth resolution is several times worse, and in powders or tissue the light spreads out. Keep the step between points smaller than the spot or you will skip over things.

## How long

For point mapping, multiply the number of points by the time per point (Figure 3b). A 256 by 256 map takes 18 hours at one second per point and 11 minutes at 10 ms per point, with noisier spectra.

Line scanning and wide-field imaging cut that time, provided the sample can take the extra laser power spread over a larger area. Coherent methods (part 8) go further: an SRS microscope at about a microsecond per point records that 256 by 256 frame in under a tenth of a second, for one band.

Long maps also fail in practical ways. Focus drifts, fluorescence varies from point to point and a crash at hour ten loses the run. I have written about [handling that in software](/writing/a-raman-instrument-that-scans-on-its-own/).

## From numbers to a picture

The simplest image, as in Figure 1c, plots the height or area of one peak. That works when that peak belongs to one compound only. When peaks overlap, use the whole spectrum: principal component analysis and clustering group similar points, and curve resolution estimates the spectrum and map of each component. All of them will happily find patterns in noise and background, so remove spikes and treat the baseline consistently first.

## Seeing deeper, or finer

**Below the surface.** In spatially offset Raman spectroscopy (SORS) you collect light a few millimetres away from where the laser enters. That light has wandered deeper before escaping. Matousek and co-workers demonstrated it with a powder hidden under another powder.[^matousek] It can identify medicines through their packaging[^eliasson] and is being developed for measuring bone and tissue through skin.[^mosca]

**Below the diffraction limit.** Tip-enhanced Raman spectroscopy (TERS) uses the SERS effect at the end of one sharp metal tip and scans it over the sample. The tip sets the resolution, far finer than the wavelength,[^stockle] and under ultrahigh vacuum at low temperature it has mapped vibrations within a single molecule.[^zhang] It is slow and depends heavily on the tip.

**One molecule in a crowd.** If the laser matches an electronic absorption of a molecule, its vibrations are boosted by orders of magnitude. This resonance Raman effect can pull a haem group or a carotenoid out of a complex mixture.[^efremov] The Perseverance rover uses a 248.6 nm laser to look for aromatic organic molecules in Martian rocks.[^bhartia]

## Choosing a method

Start at the top row and move down only when something specific goes wrong.

| If you need | Try | Main cost | Part |
|---|---|---|---|
| A full spectrum, simply | Visible-laser Raman | Fluorescence in many real samples | 2, 3 |
| Less fluorescence | Near-infrared or FT-Raman | Weaker scattering | 3, 4 |
| Peaks out of a strong background | SERDS | Two laser lines; noise remains | 5 |
| Trace amounts | SERS | Must stick to metal; hard to quantify | 6 |
| To reject slow glow | Time-gated Raman | Pulsed laser, fast detector | 7 |
| Fast images | SRS or CARS | Two ultrafast lasers; one band at a time | 8 |
| Depth | SORS | Coarser detail | 9 |
| Nanometre detail | TERS | Slow; depends on the tip | 9 |
| One chromophore | Resonance Raman | Damage and fluorescence | 9 |

## What to take away

- Resolution is set by wavelength and objective; time by points and dwell.
- Decide what question the map has to answer before choosing its size.
- Clean the spectra before you trust the pattern.

*This is the last part. The series starts with [how to read a spectrum](/writing/what-a-spectrum-tells-you/).*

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
