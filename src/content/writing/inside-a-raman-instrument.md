---
title: "Inside a Raman instrument"
summary: "Every Raman instrument has a laser, a way to remove the laser light, a spectrograph and a detector. How each part works, and why the choice of laser wavelength decides so much."
date: 2027-01-01
series: 3
draft: false
---

A Raman instrument has four jobs. It has to light the sample with one colour, collect what comes back, throw away the unshifted laser light, and sort the small remainder by wavelength. Figure 1a shows the usual arrangement. The parts are simple, and most of the design effort goes into the fact that the wanted signal is many orders of magnitude weaker than the light that produced it.

<figure>
<img src="/images/writing/raman-instrument.svg" alt="Top, a schematic of a backscattering Raman instrument: laser, laser-line filter, dichroic mirror, objective and sample, then a long-pass filter, lens, slit, grating and CCD. Bottom, bars showing the wavelength range that the Raman spectrum occupies for 532, 785 and 1064 nanometre lasers, with a line at 1100 nanometres where silicon detectors stop responding." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) A dispersive Raman instrument in the backscattering geometry, simplified. The same objective delivers the laser and collects the scattered light. (b) Where the Stokes spectrum lands for three common lasers, calculated from the definition of the Raman shift. Dark bars mark the fingerprint region and light bars the range out to 3500 cm<sup>−1</sup>.</figcaption>
</figure>

## The laser

Raman and Krishnan used sunlight, and for the next thirty years the standard source was a mercury lamp, with exposures that ran for hours. The laser changed that. Theodore Maiman demonstrated the first one in 1960,[^maiman] and within two years Porto and Wood had used a ruby laser to record Raman spectra.[^porto]

A laser suits the job for three reasons. Its light is a single narrow line, so every Raman band is as sharp as the sample allows. Its wavelength is stable, so the shift axis stays put. And it can be focused to a spot about a micrometre across, which puts a great deal of light on a small amount of sample.

## Which wavelength

Part 2 ended with the fourth-power law: a shorter wavelength gives more Raman signal. Two things push the other way.

The first is fluorescence. Visible light excites electronic transitions in many real samples, and the fluorescence that follows can swamp the spectrum (part 4). Near-infrared photons have too little energy to excite most of those transitions.

The second is the detector. The scattered light lands at longer wavelengths than the laser, and how far depends on the laser (Figure 1b). With 532 nm excitation the whole spectrum out to 3500 cm<sup>−1</sup> fits between 532 and 654 nm, where silicon detectors work best. With 785 nm the fingerprint region falls between 810 and 914 nm, which silicon still handles, but the C–H and O–H stretches land beyond 1000 nm, where silicon is close to its limit near 1100 nm. With 1064 nm nothing falls within silicon's range. Those instruments need an InGaAs detector, or a Fourier-transform design that uses an interferometer in place of the grating.[^hirschfeld]

This is why 785 nm became the common compromise for organic and biological samples, 532 nm the choice for inorganic materials and carbon, and 1064 nm the one for samples that fluoresce at everything shorter.

## Removing the laser line

Rayleigh scattering and stray reflections return to the instrument at the laser wavelength, far brighter than the Raman light and only a few nanometres away from it. If that light reaches the detector, it buries the spectrum.

Early instruments solved this with two or three monochromators in series, which worked and wasted most of the signal. Holographic notch filters, introduced around 1990, blocked the laser line by several orders of magnitude while passing most of the Raman light.[^carrabba] That allowed a single, efficient spectrograph, and it is a large part of why Raman instruments shrank from optical tables to benchtop boxes.[^adar] Today the same job is usually done by a dichroic mirror and a long-pass edge filter (Figure 1a). How close to the laser line the filter cuts sets the lowest shift the instrument can record, often somewhere between 50 and 200 cm<sup>−1</sup>.

A second filter sits on the laser side. It removes weak emission from the laser at other wavelengths, which would otherwise show up as false bands.

## Sorting and counting

The filtered light is focused on a slit, spread by a diffraction grating, and imaged on a cooled CCD. Each column of pixels receives a different wavelength, so the whole spectrum is recorded at once.[^mccreery]

Three choices trade against each other here. A narrower slit gives better resolution and less light. A grating with more lines per millimetre spreads the spectrum further, which improves resolution and shortens the range that fits on the detector. A longer spectrograph improves resolution and makes the instrument larger. Most analytical instruments settle for a resolution of a few cm<sup>−1</sup>, which is narrower than typical bands of liquids and solids.

The detector is cooled because thermal electrons are indistinguishable from signal, and with exposures of seconds to minutes they add up. CCDs also register cosmic rays as sharp spikes one or two pixels wide. Software removes them, usually by comparing repeated exposures.

## Getting light to the sample

The backscattering microscope in Figure 1a is the most common geometry. Adding a pinhole at an intermediate focus makes it confocal: light from above and below the focal plane is blocked, so the spectrum comes from a volume about a micrometre across. That made it possible to record spectra from single living cells.[^puppels]

Fibre-optic probes move the sampling point away from the instrument, into a reactor or onto a production line. Handheld instruments put a small laser and spectrograph in one unit and give up resolution and sensitivity for size.

## Calibration

The shift axis depends on two numbers, the laser wavelength and the wavelength falling on each pixel. The pixel axis is usually calibrated with the emission lines of a neon or argon lamp, and the whole axis is then checked against a compound with well-known bands, such as cyclohexane or polystyrene.[^hutsebaut]

The intensity axis needs correcting too. Gratings, filters and the detector all respond differently at different wavelengths, so the raw spectrum is the true one multiplied by an instrument response curve. Recording a source with a known spectrum gives that curve. Without this step, relative band heights from two instruments, or two lasers, cannot be compared.

*Next: [the fluorescence problem](/writing/why-raman-needs-help/).*

[^maiman]: Maiman, T. H. Stimulated Optical Radiation in Ruby. *Nature* **1960**, *187*, 493–494. DOI: [10.1038/187493a0](https://doi.org/10.1038/187493a0)
[^porto]: Porto, S. P. S.; Wood, D. L. Ruby Optical Maser as a Raman Source. *J. Opt. Soc. Am.* **1962**, *52*, 251. DOI: [10.1364/JOSA.52.000251](https://doi.org/10.1364/JOSA.52.000251)
[^hirschfeld]: Hirschfeld, T.; Chase, B. FT-Raman Spectroscopy: Development and Justification. *Appl. Spectrosc.* **1986**, *40*, 133–137. DOI: [10.1366/0003702864509538](https://doi.org/10.1366/0003702864509538)
[^carrabba]: Carrabba, M. M.; Spencer, K. M.; Rich, C.; Rauh, D. The Utilization of a Holographic Bragg Diffraction Filter for Rayleigh Line Rejection in Raman Spectroscopy. *Appl. Spectrosc.* **1990**, *44*, 1558–1561. DOI: [10.1366/0003702904417715](https://doi.org/10.1366/0003702904417715)
[^adar]: Adar, F.; Delhaye, M.; DaSilva, E. Evolution of Instrumentation for Detection of the Raman Effect as Driven by Available Technologies and by Developing Applications. *J. Chem. Educ.* **2007**, *84*, 50. DOI: [10.1021/ed084p50](https://doi.org/10.1021/ed084p50)
[^mccreery]: McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*; Wiley: New York, 2000. DOI: [10.1002/0471721646](https://doi.org/10.1002/0471721646)
[^puppels]: Puppels, G. J.; de Mul, F. F. M.; Otto, C.; Greve, J.; Robert-Nicoud, M.; Arndt-Jovin, D. J.; Jovin, T. M. Studying Single Living Cells and Chromosomes by Confocal Raman Microspectroscopy. *Nature* **1990**, *347*, 301–303. DOI: [10.1038/347301a0](https://doi.org/10.1038/347301a0)
[^hutsebaut]: Hutsebaut, D.; Vandenabeele, P.; Moens, L. Evaluation of an Accurate Calibration and Spectral Standardization Procedure for Raman Spectroscopy. *Analyst* **2005**, *130*, 1204. DOI: [10.1039/b503624k](https://doi.org/10.1039/b503624k)
