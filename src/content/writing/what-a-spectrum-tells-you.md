---
title: "How to read a spectrum"
summary: "Light comes back from a sample carrying information about what it met. Here is what the axes, the peaks and the units of a spectrum mean, before any Raman."
date: 2027-01-01
series: 1
draft: false
---

Put a pinch of table salt in a gas flame and the flame turns yellow. Spread that light through a prism and you find it is a very particular yellow, at a wavelength of about 589 nm, and that it comes from sodium. Gustav Kirchhoff and Robert Bunsen built a method on this in 1860: every element they tried gave its own set of bright lines.[^kirchhoff1860] Within a year they had found two new elements, caesium and rubidium, from lines that matched nothing known.[^kirchhoff1861]

That is spectroscopy in one move. You sort light by energy and read the pattern. This series follows the idea to Raman spectroscopy and the methods built on it, and this first part gives you the words you will need.

## A spectrum is light sorted by energy

A spectrum is a plot. The vertical axis says how much light you measured, and the horizontal axis says what energy that light had.

Light is a wave with a wavelength $\lambda$ and a frequency $\nu$, linked by the speed of light, $c = \lambda\nu$. It also arrives in packets called photons, and each photon carries an energy set by its frequency:

$$
E = h\nu = \frac{hc}{\lambda}
$$

Here $h$ is Planck's constant. The shorter the wavelength, the more energy each photon carries.

## The unit you will meet everywhere

Vibrational spectroscopists label the axis with the wavenumber, $\tilde{\nu} = 1/\lambda$, in units of cm<sup>−1</sup>. It counts how many waves fit into one centimetre. It is convenient because it is proportional to energy: a peak at 2000 cm<sup>−1</sup> takes twice the energy of a peak at 1000 cm<sup>−1</sup>. For a sense of scale, 1000 cm<sup>−1</sup> corresponds to a wavelength of 10 µm.

## Why peaks sit where they do

A molecule cannot take in just any amount of energy. Its electrons occupy set states, its bonds vibrate at set levels and it rotates at set rates.[^hollas] A photon is absorbed only if its energy matches the gap between two levels.

The three kinds of motion have gaps of very different sizes (Figure 1a). Lifting an electron costs tens of thousands of cm<sup>−1</sup>. Exciting a vibration costs about 100–4000 cm<sup>−1</sup>. Speeding up the rotation of a small molecule costs only a few.

<figure>
<img src="/images/writing/spectrum-map.svg" alt="An energy level diagram with small rotational steps, larger vibrational steps and a much larger electronic step, beside a wavelength scale from 100 nanometres to 10 centimetres showing where each kind of transition falls." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) Energy levels of a molecule, not to scale. Each electronic state carries a ladder of vibrational levels, and each of those carries closely spaced rotational levels. (b) The regions of the spectrum where photons match each kind of gap. Overtones are vibrational transitions that jump more than one level.

</figcaption>
</figure>

This is why different instruments look at different colours. Ultraviolet and visible light move electrons, mid-infrared light (2.5–25 µm) shakes bonds, and far-infrared light and microwaves spin molecules (Figure 1b). The first of these invisible regions turned up by accident: in 1800 William Herschel found that a thermometer placed just past the red end of a sunlight spectrum kept warming.[^herschel]

Temperature matters too. At 295 K the thermal energy $kT$ is about 205 cm<sup>−1</sup>. That is plenty to set molecules rotating and usually too little to start a bond vibrating, so at room temperature almost every molecule sits in its lowest vibrational level.[^atkins] Keep that in mind for part 2.

## Three things light can do to a sample

**Absorb.** A photon with the right energy disappears and the molecule moves up a level. You compare the light that went in, $I_0$, with the light that came out, $I$. The absorbance, $A = \log_{10}(I_0/I)$, grows with concentration $C$ and path length $l$ in the simple case $A = \varepsilon C l$, where $\varepsilon$ is the molar absorptivity. This is the Beer–Lambert law. Trust it for clear, dilute solutions and be wary of it for concentrated or cloudy samples.[^mayerhofer]

**Emit.** An excited molecule gives a photon back. In fluorescence the molecule absorbs, loses a little energy as heat and emits at a longer wavelength a few nanoseconds later. It can be bright enough to see a single molecule, and it is the main headache in Raman work (part 4).

**Scatter.** The photon is never absorbed. Its electric field disturbs the electrons for an instant and light leaves in a new direction, almost always with the same energy. A tiny fraction leaves with a little more or less, and that fraction is Raman scattering.

## How to read any peak

Ask three questions. Where is it? The position tells you which gap was crossed, and so which bond, group or element is there. How tall is it? The intensity tells you how much is there, once you know how strongly that species responds. How wide is it? Gas molecules give narrow lines, while in liquids and disordered solids each molecule has slightly different neighbours and the peak spreads.

Then check the instrument. Its resolution is the closest two peaks can be and still look like two. A peak that is 1 cm<sup>−1</sup> wide looks 4 cm<sup>−1</sup> wide on an instrument that resolves 4 cm<sup>−1</sup>, so never read meaning into a width you cannot resolve.

## What to take away

- A spectrum is light sorted by energy. Peak position says what, peak height says how much.
- Wavenumber, in cm<sup>−1</sup>, is proportional to energy.
- Absorption, emission and scattering are different events and need different instruments.

*Next: [how Raman scattering works](/writing/how-raman-scattering-works/).*

[^kirchhoff1860]: Kirchhoff, G.; Bunsen, R. Chemische Analyse durch Spectralbeobachtungen. *Ann. Phys. (Berlin, Ger.)* **1860**, *186*, 161–189. DOI: [10.1002/andp.18601860602](https://doi.org/10.1002/andp.18601860602)
[^kirchhoff1861]: Kirchhoff, G.; Bunsen, R. Chemische Analyse durch Spectralbeobachtungen. *Ann. Phys. (Berlin, Ger.)* **1861**, *189*, 337–381. DOI: [10.1002/andp.18611890702](https://doi.org/10.1002/andp.18611890702)
[^hollas]: Hollas, J. M. *Modern Spectroscopy*, 4th ed.; Wiley: Chichester, U.K., 2004.
[^herschel]: Herschel, W. Experiments on the Refrangibility of the Invisible Rays of the Sun. *Philos. Trans. R. Soc. London* **1800**, *90*, 284–292. DOI: [10.1098/rstl.1800.0015](https://doi.org/10.1098/rstl.1800.0015)
[^atkins]: Atkins, P.; de Paula, J.; Keeler, J. *Atkins' Physical Chemistry*, 11th ed.; Oxford University Press: Oxford, U.K., 2018.
[^mayerhofer]: Mayerhöfer, T. G.; Pahlow, S.; Popp, J. The Bouguer–Beer–Lambert Law: Shining Light on the Obscure. *ChemPhysChem* **2020**, *21*, 2029–2046. DOI: [10.1002/cphc.202000464](https://doi.org/10.1002/cphc.202000464)
