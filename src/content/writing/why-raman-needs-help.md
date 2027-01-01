---
title: "Fluorescence: the bright light that buries Raman peaks"
summary: "Fluorescence is real light from the sample, often far brighter than the Raman signal. See it on a measured spectrum, learn why subtracting it is not enough, and choose a way round it."
date: 2026-11-29
updated: 2027-01-01
series: 4
draft: false
---

You focus the laser on a piece of coloured paper, expecting sharp peaks. Instead the screen shows a huge, smooth hill with a few small bumps riding on it. Nothing is broken. The sample is glowing.

Figure 1 is a real measurement of orange paper from our lab, published on [serds.ca](https://serds.ca). The broad shape that fills the plot is mostly fluorescence. The Raman signal is the small structure on top, such as the pair of cellulose bands near 1100 cm<sup>−1</sup>.[^wiley]

<figure>
<img src="/images/writing/fluorescence-measured.svg" alt="A measured spectrum of orange paper. A broad, bright fluorescence background fills the plot, with small Raman bands riding on top near 1100 wavenumbers, enlarged in a second panel." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) Conventional Raman spectrum of orange paper, as measured. (b) The boxed region. The vertical axis is in arbitrary units and starts at the lowest point of the trace, not at zero. Data: Grant Lab, serds.ca.

</figcaption>
</figure>

Part 5 shows this same sample after the laser-shifting method called SERDS, next to three other real samples.

## Where the light comes from

Fluorescence begins with absorption. A molecule takes up the laser photon, moves to an excited electronic state, loses a little energy to its surroundings and then emits a photon of longer wavelength a few nanoseconds later.[^lakowicz] That emission is broad, tens to hundreds of nanometres, and it lands on the same side of the laser as the Stokes Raman light. The spectrograph cannot tell the two apart. Both are just photons hitting the detector.

The contest is badly uneven. A strongly absorbing dye has an absorption cross-section of about 4 × 10<sup>−16</sup> cm<sup>2</sup>. A typical Raman cross-section is of the order of 10<sup>−30</sup> cm<sup>2</sup> per steradian.[^mccreery] The fluorescing species need not be what you are measuring: a trace impurity, a dye or a pigment can outshine the bulk of the sample. Soil, milk, plant material, wine and many plastics all do this.

## Why you cannot simply subtract it

The hill is smooth, so it is tempting to fit a curve under it and take it away. The shape does go. Something else stays behind.

Light arrives one photon at a time, at random. If a pixel collects $N$ photons on average, the count jumps around by about $\sqrt{N}$ from one exposure to the next. This is shot noise, and fluorescence photons bring their share of it. With $S$ Raman counts sitting on $B$ background counts, the best signal-to-noise ratio you can get is

$$
\frac{S}{\sqrt{S + B}}
$$

Subtracting the average background removes $B$ from the plot but not from under the square root.

<figure>
<img src="/images/writing/shot-noise.svg" alt="Simulated spectra with no fluorescence and with fluorescence 10 and 100 times the band height. The top row shows what the detector records: the fluorescence light towers over the Raman bands. The bottom row shows what is left after subtracting the background: increasingly grainy traces." loading="lazy" />
<figcaption>

<strong>Figure 2.</strong> A simulation with a strongest band of 1000 counts. Top: the light the detector records. Bottom: the same spectra after subtracting the exact background. The signal-to-noise ratio is for the strongest band.

</figcaption>
</figure>

In Figure 2 the ratio falls from 32 to 9.6 with fluorescence 10 times the band height, and to 3.2 at 100 times, even with a perfect subtraction. Measuring longer helps slowly, because the ratio grows with the square root of time: to win back a factor of 10 you need 100 times the exposure. A very bright glow can also fill the detector to saturation before the Raman signal is worth anything.

So the useful question about any fix is how much of the unwanted light it keeps off the detector.

## Ways round it

**Use a longer wavelength.** At 785 or 1064 nm far fewer molecules can absorb. You pay with weaker scattering, about 4.7 times at 785 nm and 16 times at 1064 nm compared with 532 nm, and with the detector limits from part 3.

**Use deep ultraviolet.** Below about 250 nm the Raman spectrum fits into a window at shorter wavelengths than most fluorescence. Asher and Johnson showed this on coal liquid, which glows intensely in visible light.[^asher] The optics are expensive and samples burn easily.

**Bleach the sample.** Leaving the laser on can destroy the glowing molecules. It is free to try, slow, unpredictable and can change what you wanted to measure.

**Gate in time.** Raman light leaves with the laser pulse, and fluorescence trails behind (part 7).

**Shift the laser.** Raman peaks follow the laser wavelength and fluorescence barely moves. This is shifted-excitation Raman difference spectroscopy (SERDS), the subject of part 5.

**Use a metal surface.** It amplifies Raman light and quenches fluorescence from molecules stuck to it (part 6).

## Fixing it afterwards in software

If the spectrum is already recorded, you can estimate the baseline by fitting a low-order polynomial under the peaks,[^lieber] or a smooth curve that is penalized for rising above the data, as in asymmetric least squares built on the Whittaker smoother[^eilers] and its adaptive variants.[^zhang]

These are quick and often good enough. Keep two cautions in mind. The result depends on settings such as the polynomial order or the stiffness of the curve, so report them. And the method assumes the background is smoother than any peak, which a broad Raman band or a structured background will break. Wei, Chen and Liu compare the options in detail.[^wei]

| Approach | What it relies on | Main cost |
|---|---|---|
| Near-infrared laser | Fewer molecules can absorb | Weaker scattering; detector limits |
| Deep-ultraviolet laser | Raman falls below the fluorescence | Sample damage; expensive optics |
| Photobleaching | Light destroys the fluorophores | Time; may alter the sample |
| Time gating | Raman is prompt, fluorescence is slow | Pulsed laser and fast detector |
| Shifted excitation | Raman follows the laser | Two laser lines; shot noise remains |
| Surface enhancement | Metal amplifies and quenches | Analyte must reach the surface |
| Baseline fitting | Background is smoother than peaks | Shot noise remains; depends on settings |

## What to take away

- Fluorescence is light from the sample, often far brighter than the Raman signal.
- Software can remove its shape and cannot remove its shot noise.
- Try the cheap things first: a longer wavelength if you have one, then bleaching, then a baseline fit.

*Next: [SERDS, the shifted-excitation method](/writing/serds-shifting-the-laser/).*

*Corrected in December 2026: the first version of this article said that SERDS came from the Grant Lab. Shreve, Cherepy and Mathies introduced it in 1992, as part 5 describes.*

[^lakowicz]: Lakowicz, J. R. *Principles of Fluorescence Spectroscopy*, 3rd ed.; Springer: New York, 2006. DOI: [10.1007/978-0-387-46312-4](https://doi.org/10.1007/978-0-387-46312-4)
[^mccreery]: McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*; Wiley: New York, 2000. DOI: [10.1002/0471721646](https://doi.org/10.1002/0471721646)
[^asher]: Asher, S. A.; Johnson, C. R. Raman Spectroscopy of a Coal Liquid Shows That Fluorescence Interference Is Minimized with Ultraviolet Excitation. *Science* **1984**, *225*, 311–313. DOI: [10.1126/science.6740313](https://doi.org/10.1126/science.6740313)
[^lieber]: Lieber, C. A.; Mahadevan-Jansen, A. Automated Method for Subtraction of Fluorescence from Biological Raman Spectra. *Appl. Spectrosc.* **2003**, *57*, 1363–1367. DOI: [10.1366/000370203322554518](https://doi.org/10.1366/000370203322554518)
[^eilers]: Eilers, P. H. C. A Perfect Smoother. *Anal. Chem.* **2003**, *75*, 3631–3636. DOI: [10.1021/ac034173t](https://doi.org/10.1021/ac034173t)
[^zhang]: Zhang, Z.-M.; Chen, S.; Liang, Y.-Z. Baseline Correction Using Adaptive Iteratively Reweighted Penalized Least Squares. *Analyst* **2010**, *135*, 1138. DOI: [10.1039/b922045c](https://doi.org/10.1039/b922045c)
[^wei]: Wei, D.; Chen, S.; Liu, Q. Review of Fluorescence Suppression Techniques in Raman Spectroscopy. *Appl. Spectrosc. Rev.* **2015**, *50*, 387–406. DOI: [10.1080/05704928.2014.999936](https://doi.org/10.1080/05704928.2014.999936)
[^wiley]: Wiley, J. H.; Atalla, R. H. Band Assignments in the Raman Spectra of Celluloses. *Carbohydr. Res.* **1987**, *160*, 113–129. DOI: [10.1016/0008-6215(87)80306-3](https://doi.org/10.1016/0008-6215(87)80306-3)
