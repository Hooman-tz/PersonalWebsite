---
title: "Inside a Raman instrument, and how to choose the laser"
summary: "Four jobs, a handful of parts and one decision that shapes everything else: which laser wavelength to use for your sample."
date: 2027-01-01
series: 3
draft: false
---

A Raman instrument is trying to hear a whisper next to a loudspeaker. The laser light bouncing back is enormously brighter than the Raman light you want, and they travel the same path. Almost every part in the instrument is there to deal with that.

It has four jobs: light the sample with one colour, collect what comes back, throw away the unshifted laser light and sort the rest by wavelength (Figure 1a).

<figure>
<img src="/images/writing/raman-instrument.svg" alt="Top, a schematic of a Raman instrument: laser, laser-line filter, dichroic mirror, objective and sample, then a long-pass filter, lens, slit, grating and CCD. Bottom, the wavelength range the Raman spectrum occupies for 532, 785 and 1064 nanometre lasers, with silicon detectors stopping near 1100 nanometres." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) A simplified dispersive Raman instrument. The same objective delivers the laser and collects the scattered light. (b) Where the Stokes spectrum lands for three common lasers. Dark bars mark 400–1800 cm<sup>−1</sup> and light bars the range out to 3500 cm<sup>−1</sup>.

</figcaption>
</figure>

## The laser

Raman and Krishnan used sunlight, and for decades afterwards the usual source was a mercury lamp and exposures that ran for hours. Theodore Maiman demonstrated the first laser in 1960,[^maiman] and two years later Porto and Wood used a ruby laser to record Raman spectra.[^porto]

A laser gives you one narrow, stable colour, so peaks stay sharp and stay put, and it focuses to a spot about a micrometre across.

## Choosing the wavelength

This is the decision you actually get to make, and it is a trade between three things.

**Signal.** Shorter wavelengths scatter far more strongly (the fourth-power law from part 2).

**Fluorescence.** Visible light excites electronic transitions in many real samples, and the resulting glow can swamp the spectrum (part 4). Near-infrared photons usually have too little energy to do that.

**Detector.** Raman light comes out at longer wavelengths than the laser (Figure 1b). With a 532 nm laser everything out to 3500 cm<sup>−1</sup> falls below 654 nm, where silicon detectors work well. With 785 nm the fingerprint region is fine, but C–H and O–H stretches land beyond 1000 nm, near silicon's limit. With 1064 nm silicon sees nothing, so you need an InGaAs detector or a Fourier-transform instrument.[^hirschfeld]

As a starting point: 532 nm for minerals, inorganics and carbon materials, 785 nm for organic and biological samples, and 1064 nm when a sample glows at everything shorter.

## Getting rid of the laser light

Early instruments used two or three monochromators in a row, which worked and wasted most of the signal. Holographic notch filters, introduced around 1990, could block the laser line and pass most of the Raman light.[^carrabba] That made a single efficient spectrograph possible and is a large part of why Raman instruments shrank to bench size.[^adar]

Today a dichroic mirror and a long-pass filter usually do the job. How close to the laser line the filter cuts sets the lowest shift you can record, often 50–200 cm<sup>−1</sup>. A second filter on the laser side removes stray emission from the laser that would show up as false peaks.

## Sorting and counting

A slit, a diffraction grating and a cooled charge-coupled device (CCD) finish the job. Each column of pixels receives a different wavelength, so the whole spectrum arrives at once.[^mccreery]

You can buy resolution with a narrower slit, a finer grating or a longer spectrograph, and you pay in light, spectral range or size. A few cm<sup>−1</sup> is enough for most liquids and solids. The detector is cooled because heat creates electrons that look like light. You will also see occasional sharp spikes from cosmic rays; software removes them by comparing repeated exposures.

## Reaching the sample

Most analytical instruments look back along the laser path, often through a microscope. A pinhole makes it confocal, which rejects light from above and below the focus, and this is how spectra were first recorded from single living cells.[^puppels] Fibre probes take the measurement into a reactor or onto a production line. Handheld units trade resolution and sensitivity for portability.

## Calibrate before you compare

The shift axis is usually calibrated with neon or argon emission lines and then checked against a compound with well-known peaks, such as cyclohexane or polystyrene.[^hutsebaut]

Peak heights need correcting as well, because filters, gratings and detectors favour some wavelengths over others. Recording a source with a known spectrum gives you the correction. Skip it and relative heights from two instruments will not agree, which matters a great deal if you plan to share a model or a library between them.

## What to take away

- Pick the laser for your sample: signal favours short wavelengths, fluorescence favours long ones.
- Check that your detector reaches the bands you care about.
- Calibrate both axes before comparing spectra from different instruments.

*Next: [the fluorescence problem](/writing/why-raman-needs-help/).*

[^maiman]: Maiman, T. H. Stimulated Optical Radiation in Ruby. *Nature* **1960**, *187*, 493–494. DOI: [10.1038/187493a0](https://doi.org/10.1038/187493a0)
[^porto]: Porto, S. P. S.; Wood, D. L. Ruby Optical Maser as a Raman Source. *J. Opt. Soc. Am.* **1962**, *52*, 251. DOI: [10.1364/JOSA.52.000251](https://doi.org/10.1364/JOSA.52.000251)
[^hirschfeld]: Hirschfeld, T.; Chase, B. FT-Raman Spectroscopy: Development and Justification. *Appl. Spectrosc.* **1986**, *40*, 133–137. DOI: [10.1366/0003702864509538](https://doi.org/10.1366/0003702864509538)
[^carrabba]: Carrabba, M. M.; Spencer, K. M.; Rich, C.; Rauh, D. The Utilization of a Holographic Bragg Diffraction Filter for Rayleigh Line Rejection in Raman Spectroscopy. *Appl. Spectrosc.* **1990**, *44*, 1558–1561. DOI: [10.1366/0003702904417715](https://doi.org/10.1366/0003702904417715)
[^adar]: Adar, F.; Delhaye, M.; DaSilva, E. Evolution of Instrumentation for Detection of the Raman Effect as Driven by Available Technologies and by Developing Applications. *J. Chem. Educ.* **2007**, *84*, 50. DOI: [10.1021/ed084p50](https://doi.org/10.1021/ed084p50)
[^mccreery]: McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*; Wiley: New York, 2000. DOI: [10.1002/0471721646](https://doi.org/10.1002/0471721646)
[^puppels]: Puppels, G. J.; de Mul, F. F. M.; Otto, C.; Greve, J.; Robert-Nicoud, M.; Arndt-Jovin, D. J.; Jovin, T. M. Studying Single Living Cells and Chromosomes by Confocal Raman Microspectroscopy. *Nature* **1990**, *347*, 301–303. DOI: [10.1038/347301a0](https://doi.org/10.1038/347301a0)
[^hutsebaut]: Hutsebaut, D.; Vandenabeele, P.; Moens, L. Evaluation of an Accurate Calibration and Spectral Standardization Procedure for Raman Spectroscopy. *Analyst* **2005**, *130*, 1204. DOI: [10.1039/b503624k](https://doi.org/10.1039/b503624k)
