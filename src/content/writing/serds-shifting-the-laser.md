---
title: "SERDS: move the laser a little and subtract"
summary: "Raman peaks follow the laser colour and fluorescence stays where it is. See that on a measured sample, and learn what shifted-excitation Raman difference spectroscopy can and cannot fix."
date: 2027-01-01
series: 5
draft: false
---

Part 4 left you with a small Raman signal on a large hill of fluorescence, and a software fit that has to guess where the hill ends and the peaks begin. There is a way to make the sample tell you.

Measure it twice, with the laser at two slightly different wavelengths. The Raman peaks move with the laser. The fluorescence stays put. Whatever moved is Raman.

## See it on a real sample

Figure 1 shows green paper measured this way on our lab's instrument, as published on [serds.ca](https://serds.ca). In panel a the two spectra lie almost on top of each other, except that the peaks are displaced by about 10 cm<sup>−1</sup>. Subtracting one from the other (panel b) cancels what they share. Each Raman band survives as an up-down pair, and from those pairs a normal-looking spectrum can be rebuilt (panel c).

<figure>
<img src="/images/writing/serds-measured.svg" alt="Measured spectra of green paper. Top, two spectra taken with laser wavelengths about 10 wavenumbers apart, with peaks displaced between them. Middle, their difference, with up and down pairs at each band. Bottom, the reconstructed Raman spectrum with the background gone." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> SERDS on green paper, measured. (a) Two separate measurements, one per excitation wavelength, with intensities matched. (b) Their difference. (c) Reconstruction by a neural network. Each panel has its own vertical scale. Data: Grant Lab, serds.ca.

</figcaption>
</figure>

## Why the two behave differently

A Raman band sits a fixed distance from the laser (part 2), so when the laser moves, the band moves by the same amount.

Fluorescence forgets the laser colour. After absorbing, the molecule relaxes to the bottom of its excited state before it emits, so the emission looks the same whichever nearby wavelength excited it.[^lakowicz] A 10 cm<sup>−1</sup> step is about 0.6 nm at 785 nm, far narrower than an absorption band, so the amount of fluorescence hardly changes either. Stray room light and fixed patterns in the detector are shared by both measurements and cancel too. Shreve, Cherepy and Mathies introduced the method in 1992.[^shreve]

## Rebuilding the spectrum

The difference looks like a derivative, and most people want peaks. The direct route is to integrate it. Published methods refine this, from simple reconstructions[^matousek] to linear methods that use the measured laser lines[^zhao] and strategies for very strong fluorescence.[^gebrekidan]

Figure 2 uses simulated data, where the right answer is known, so you can check the rebuilt spectrum against the truth.

<figure>
<img src="/images/writing/serds-simulated.svg" alt="Simulation. Top, two nearly identical spectra dominated by a broad background. Middle, their difference, with an up and down feature at each band. Bottom, the spectrum rebuilt by integration, plotted over the true Raman spectrum." loading="lazy" />
<figcaption>

<strong>Figure 2.</strong> A simulation with fluorescence about 19 times the height of the strongest band. (a) Two spectra with the laser shifted by 10 cm<sup>−1</sup>. (b) Their difference. (c) The spectrum rebuilt by integration, over the true spectrum.

</figcaption>
</figure>

The rebuilt peaks come out a little lower and broader, because taking copies 10 cm<sup>−1</sup> apart and integrating smooths over that width. The baseline also wanders slightly, since integration adds up noise from left to right. Some analyses skip the rebuilding and give the difference spectrum straight to a model.

## The same trick on other real samples

One good example can be luck, so Figure 3 shows four samples from our lab. In every conventional spectrum the fluorescence sets the overall shape, and the Raman bands are small bumps or cannot be seen at all. The difference spectra are centred on zero, with up-down pairs where bands were hiding.

<figure>
<img src="/images/writing/serds-samples.svg" alt="Four measured samples: orange paper, oak leaf, wood pulp and red wine. On the left, each conventional spectrum is a broad fluorescence hill. On the right, each SERDS difference spectrum is flat around zero with sharp up and down features at the bands." loading="lazy" />
<figcaption>

<strong>Figure 3.</strong> Conventional spectra (left) and SERDS difference spectra (right) of four samples, measured. The orange paper is the sample in part 4. Each panel has its own vertical scale. Data: Grant Lab, serds.ca.

</figcaption>
</figure>

The red wine is the honest case. Its fluorescence is so strong that the noise left after subtraction is large, and only the sharpest features stand clearly above it, such as the one near 880 cm<sup>−1</sup>, where ethanol has a strong band.

## Choosing the shift

Too small a shift and the two copies of a peak nearly cancel. Too large and neighbouring pairs overlap. Zhao, Carrabba and Allen found the best shift to be comparable to the width of the main peaks,[^zhao] which for liquids and solids is typically around 10 cm<sup>−1</sup>.

## What SERDS does not fix

Subtraction removes the fluorescence and keeps its shot noise. In fact the difference of two spectra carries the noise of both, larger than either by a factor of $\sqrt{2}$. The simulation looks clean because each spectrum holds millions of counts per point. With ten thousand times less light, the strongest peak would hold 10 counts against noise of about 20. You still need photons.

The other requirement is that the background stays the same between the two exposures. Bleaching, unequal laser powers or a moving sample all survive the subtraction. Hardware has chipped away at this: diode lasers with two resonators on one chip can alternate up to 100 times a second,[^maiwald] a detector that shuffles charge in step with the lasers has reached 1000 Hz on moving samples,[^sowoidnich] and recording at several wavelengths lets you solve for both parts together.[^cooper]

## From our lab

I do my PhD in Edward Grant's group at UBC, which builds two-laser SERDS instruments. The work below is ours, so read it as what we have tried rather than independent confirmation.

Our common-mode rejection method removes the background the two spectra share without a baseline fit tuned to each dataset. It was described on more than 900 soils,[^zarei] and used for soil organic carbon[^brown] and, in a preprint I contributed to, for adulterants in milk.[^poursorkh] I have also written about [the software that runs the instrument](/writing/a-raman-instrument-that-scans-on-its-own/).

## What to take away

- Raman peaks follow the laser and fluorescence does not, so subtracting two shifted spectra separates them without guessing a baseline.
- A shift of about one peak width works well.
- SERDS removes the background shape. The noise still depends on how much light you collected.

*Next: [SERS, which makes the signal itself larger](/writing/sers-borrowing-a-metal-surface/).*

[^lakowicz]: Lakowicz, J. R. *Principles of Fluorescence Spectroscopy*, 3rd ed.; Springer: New York, 2006. DOI: [10.1007/978-0-387-46312-4](https://doi.org/10.1007/978-0-387-46312-4)
[^shreve]: Shreve, A. P.; Cherepy, N. J.; Mathies, R. A. Effective Rejection of Fluorescence Interference in Raman Spectroscopy Using a Shifted Excitation Difference Technique. *Appl. Spectrosc.* **1992**, *46*, 707–711. DOI: [10.1366/0003702924125122](https://doi.org/10.1366/0003702924125122)
[^matousek]: Matousek, P.; Towrie, M.; Parker, A. W. Simple Reconstruction Algorithm for Shifted Excitation Raman Difference Spectroscopy. *Appl. Spectrosc.* **2005**, *59*, 848–851. DOI: [10.1366/0003702054280757](https://doi.org/10.1366/0003702054280757)
[^zhao]: Zhao, J.; Carrabba, M. M.; Allen, F. S. Automated Fluorescence Rejection Using Shifted Excitation Raman Difference Spectroscopy. *Appl. Spectrosc.* **2002**, *56*, 834–845. DOI: [10.1366/000370202760171491](https://doi.org/10.1366/000370202760171491)
[^gebrekidan]: Gebrekidan, M. T.; Knipfer, C.; Stelzle, F.; Popp, J.; Will, S.; Braeuer, A. A Shifted-Excitation Raman Difference Spectroscopy (SERDS) Evaluation Strategy for the Efficient Isolation of Raman Spectra from Extreme Fluorescence Interference. *J. Raman Spectrosc.* **2016**, *47*, 198–209. DOI: [10.1002/jrs.4775](https://doi.org/10.1002/jrs.4775)
[^maiwald]: Maiwald, M.; Sumpf, B.; Tränkle, G. Rapid and Adjustable Shifted Excitation Raman Difference Spectroscopy Using a Dual-Wavelength Diode Laser at 785 nm. *J. Raman Spectrosc.* **2018**, *49*, 1765–1775. DOI: [10.1002/jrs.5456](https://doi.org/10.1002/jrs.5456)
[^sowoidnich]: Sowoidnich, K.; Towrie, M.; Maiwald, M.; Sumpf, B.; Matousek, P. Shifted Excitation Raman Difference Spectroscopy with Charge-Shifting Charge-Coupled Device (CCD) Lock-In Detection. *Appl. Spectrosc.* **2019**. DOI: [10.1177/0003702819859352](https://doi.org/10.1177/0003702819859352)
[^cooper]: Cooper, J. B.; Abdelkader, M.; Wise, K. L. Sequentially Shifted Excitation Raman Spectroscopy: Novel Algorithm and Instrumentation for Fluorescence-Free Raman Spectroscopy in Spectral Space. *Appl. Spectrosc.* **2013**, *67*, 973–984. DOI: [10.1366/12-06852](https://doi.org/10.1366/12-06852)
[^zarei]: Zarei, M.; Larose, M.; Solomatova, N. V.; Shokatian, S.; Grant, E. Common-Mode Rejection Shifted-Excitation Raman Difference Spectroscopy (CMR-SERDS) Preserves Broad Structure Predictive of Soil Organic Carbon. *J. Raman Spectrosc.* **2026**, *57*, 1901–1911. DOI: [10.1002/jrs.70183](https://doi.org/10.1002/jrs.70183)
[^brown]: Brown, G. W.; Solomatova, N. V.; Yamaoka, N. K.; Cole, C.; Prescott, P.; Kowal, M. D.; Melo, L.; Larose, M.; Shokatian, S.; Grant, E. Quantification of Soil Organic Carbon by Shifted-Excitation Raman Difference Spectroscopy with Machine Learning and Common Mode Rejection. *Anal. Chem.* **2026**, *98*, 11020–11029. DOI: [10.1021/acs.analchem.5c06692](https://doi.org/10.1021/acs.analchem.5c06692)
[^poursorkh]: Poursorkh, Z.; Solomatova, N.; Larose, M.; Tavakolizadeh, H.; Cole, C.; Prescott, P.; Yamaoka, N.; Shokatian, S.; Grant, E. Common Mode Rejection-SERDS Enhances Fluorescence Suppression and Machine Learning Quantification of Milk Adulterants. *SSRN* **2026**, preprint. DOI: [10.2139/ssrn.7008723](https://doi.org/10.2139/ssrn.7008723)
