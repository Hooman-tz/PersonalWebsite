---
title: "SERDS: shift the laser, keep the chemistry"
summary: "Shifted-excitation Raman difference spectroscopy records a sample with two slightly different laser wavelengths and subtracts. The Raman bands survive and the fluorescence cancels. How it works, and where it stops working."
date: 2027-01-01
series: 5
draft: false
---

Part 4 sorted fluorescence fixes into those that act on the light and those that act on the data. Shifted-excitation Raman difference spectroscopy, SERDS, sits between them. It needs a second laser line, and it uses the extra measurement to tell Raman from background with almost no assumptions about what the background looks like.

## The idea

Part 2 showed that a Raman band sits at a fixed distance from the laser. Move the laser by 10 cm<sup>−1</sup> and every band moves with it by exactly 10 cm<sup>−1</sup>.

Fluorescence behaves differently. Once a molecule has absorbed a photon it relaxes to the lowest level of the excited state before it emits, so the emission spectrum does not depend on precisely which wavelength was absorbed.[^lakowicz] A shift of 10 cm<sup>−1</sup> is about 0.6 nm at 785 nm, far smaller than the width of an absorption band, so the amount of fluorescence hardly changes either.

Record two spectra with the laser at two nearby wavelengths and subtract one from the other. The fluorescence, the stray room light and the fixed pattern of the detector are the same in both, and they cancel. Each Raman band is left as a positive lobe beside a negative one. Shreve, Cherepy and Mathies introduced the method in 1992.[^shreve]

<figure>
<img src="/images/writing/serds-simulated.svg" alt="Three stacked panels. Top, two nearly identical simulated spectra dominated by a broad background, with small bumps that are offset between the two. Middle, their difference, flat except for a derivative-shaped feature at each band. Bottom, the spectrum rebuilt from the difference, plotted over the true Raman spectrum." loading="lazy" />
<figcaption><strong>Figure 1.</strong> A simulated SERDS measurement with shot noise. (a) Two spectra recorded with the laser shifted by 10 cm<sup>−1</sup>. The fluorescence at the strongest band is about 19 times the band height. (b) Their difference. (c) The spectrum rebuilt by integrating the difference, over the true Raman spectrum.</figcaption>
</figure>

Figure 1 runs through it on simulated data. In panel a the Raman bands are bumps of a few percent on a large background. In panel b the background is gone, including its slow ripple, and nothing had to be fitted.

## Getting a spectrum back

The difference spectrum resembles a first derivative, and most people want to look at bands. Integrating the difference is the most direct way to rebuild them (Figure 1c). Published algorithms refine that step in several ways, from simple reconstructions[^matousek] to linear methods that use the measured laser lines[^zhao] and fitting strategies designed for very strong fluorescence.[^gebrekidan]

Two features of Figure 1c are worth noticing. The rebuilt bands are a little lower and broader than the true ones. Subtracting two copies 10 cm<sup>−1</sup> apart and integrating is the same as smoothing over 10 cm<sup>−1</sup>. The baseline also wanders slightly, because integration adds up the noise in the difference from left to right. Both effects are the price of the reconstruction, and they are a reason some analyses skip it and feed the difference spectrum straight into a model.

## Choosing the shift

If the shift is too small, the two copies of each band nearly cancel and little signal is left. If it is too large, the lobes of neighbouring bands overlap and the fluorescence may no longer match. Zhao, Carrabba and Allen found that the best shift is comparable to the width of the main Raman bands.[^zhao] For liquids and solids that is typically around 10 cm<sup>−1</sup>.

## What SERDS does not fix

Subtraction cancels the background. It cannot cancel the shot noise that arrived with it, which is the argument from part 4. The difference of two spectra carries the noise of both, so it is noisier than either by a factor of √2. In Figure 1 the bands rebuild cleanly because each spectrum holds millions of counts per point. With ten thousand times less light, the strongest band would hold 10 counts against noise of about 20, and the same subtraction would show nothing. SERDS still needs enough photons.

The method also relies on the background being identical in the two exposures. A real background can drift: the sample photobleaches, the laser power differs slightly between the two lines, or the sample moves. Anything that changes between the exposures survives the subtraction.

Hardware has mostly been developed to close that gap. Diode lasers now carry two resonators on one chip, giving two closely spaced lines that can be alternated up to 100 times a second.[^maiwald] A detector that shuffles charge back and forth in step with the lasers has pushed the alternation to 1000 Hz, which helped with samples that moved during the measurement.[^sowoidnich] Another route is to record at more than two laser wavelengths and solve for the Raman and fluorescence parts together.[^cooper]

## Work from my own group

I do my PhD in Edward Grant's lab at UBC, which builds two-laser SERDS instruments. The papers below are ours, so read them as what we have tried, not as independent confirmation.

The group's recent work is on the processing step. Common-mode rejection removes the broad background that the two shifted spectra share and keeps the part that differs, without a baseline fit that has to be tuned for each dataset. It was described on a set of more than 900 soils,[^zarei] and used to measure soil organic carbon[^brown] and, in a preprint I contributed to, adulterants in milk.[^poursorkh]

Measured spectra and a chemical map from the instrument are at [serds.ca](https://serds.ca), and I have written about [the software that runs it](/writing/a-raman-instrument-that-scans-on-its-own/).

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
