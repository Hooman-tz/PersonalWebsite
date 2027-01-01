---
title: "What a spectrum tells you"
summary: "Spectroscopy sorts light by energy and reads what matter did to it. This first part covers photons, energy levels and the units, which the rest of the series builds on."
date: 2027-01-01
series: 1
draft: false
---

In 1860 Gustav Kirchhoff and Robert Bunsen put salts into a flame, passed the light through a prism, and saw that each element produced its own set of bright lines.[^kirchhoff1860] A year later they reported two elements that nobody had isolated, caesium and rubidium, found from lines that belonged to nothing known.[^kirchhoff1861] A spectroscopist still works the same way: spread light out by energy, and read the pattern as a statement about the matter it met.

This series works up from that idea to Raman spectroscopy and the methods built around it. This part covers the vocabulary.

## Light carries energy in fixed amounts

Light is an electromagnetic wave with a wavelength *λ* and a frequency *ν*, tied together by the speed of light, *c* = *λν*. It also arrives in packets called photons, and each photon carries an energy set by its frequency:

<p class="eq"><em>E</em> = <em>hν</em> = <em>hc</em>/<em>λ</em></p>

where *h* is Planck's constant. Shorter wavelengths mean more energy per photon.

Vibrational spectroscopists rarely quote wavelength or frequency. They use the wavenumber, *ν̃* = 1/*λ*, in units of cm<sup>−1</sup>. It counts how many waves fit in a centimetre, and it is proportional to energy, so a band at 2000 cm<sup>−1</sup> marks twice the energy of one at 1000 cm<sup>−1</sup>. For scale, 1000 cm<sup>−1</sup> is a wavelength of 10 µm and a photon energy of 0.124 eV.

## Molecules accept only certain energies

A molecule can't hold an arbitrary amount of energy. Its electrons occupy discrete states, its bonds vibrate at discrete levels, and it rotates at discrete rates.[^hollas] The three kinds of motion have very different step sizes (Figure 1a). Moving an electron to a higher state costs tens of thousands of cm<sup>−1</sup>. A vibrational step costs between about 100 and 4000 cm<sup>−1</sup>. Rotational steps are smaller again, a few cm<sup>−1</sup> for a small molecule.

<figure>
<img src="/images/writing/spectrum-map.svg" alt="An energy level diagram with small rotational steps, larger vibrational steps and a much larger electronic step, beside a wavelength scale from 100 nanometres to 10 centimetres showing where each kind of transition falls." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) Energy levels of a molecule, not to scale. Each electronic state carries a ladder of vibrational levels, and each of those carries closely spaced rotational levels. (b) The regions of the spectrum where photons match each kind of step. Overtones are vibrational transitions that jump more than one level.</figcaption>
</figure>

Because a photon's energy has to match a step, each kind of motion answers to its own part of the spectrum (Figure 1b). Ultraviolet and visible light moves electrons. Mid-infrared light, from 2.5 to 25 µm, matches vibrations. Far-infrared light and microwaves match rotations. William Herschel found the first of these invisible regions in 1800, when a thermometer placed beyond the red end of a sunlight spectrum kept warming.[^herschel]

Temperature decides where molecules start. At 295 K the thermal energy *kT* corresponds to about 205 cm<sup>−1</sup>. That is far more than a rotational step and less than most vibrational ones, so at room temperature a sample's molecules are spread over many rotational levels and sit almost entirely in the lowest vibrational level.[^atkins] This matters in part 2, where it explains why one half of a Raman spectrum is weaker than the other.

## Three things light can do

A spectrometer measures one of three events.

In absorption, a photon with the right energy disappears and the molecule moves up a level. The instrument compares the light that went in, *I*<sub>0</sub>, with the light that came out, *I*. The absorbance *A* = log<sub>10</sub>(*I*<sub>0</sub>/*I*) is the useful quantity, because in the simplest case it grows in proportion to concentration *c* and path length *l*: *A* = *εcl*. This is the Beer–Lambert law. It is an approximation that holds best for dilute, non-scattering samples, and it bends at high concentration or when the sample reflects or scatters strongly.[^mayerhofer]

In emission, an excited molecule gives a photon back. Fluorescence is the common case: the molecule absorbs, loses a little energy as heat, and emits at a longer wavelength a few nanoseconds later. It is sensitive enough to see single molecules, and it is the main obstacle in Raman work (part 4).

In scattering, the photon is never absorbed. The light's electric field distorts the molecule's electron cloud for an instant and the light leaves in a new direction. Nearly all scattered light keeps its energy. A very small share leaves with slightly more or less, and that share is the subject of the next part.

## Reading a band

Whatever the technique, a spectrum is a plot of intensity against energy, and each band has three properties worth reading.

Position says which step was taken, and so which bond, group or element is present. Kirchhoff and Bunsen used only this. Intensity says how much is there, once you know how strongly that species responds. Width says something about the surroundings. Molecules in a gas give narrow lines, while in a liquid or a disordered solid each molecule has slightly different neighbours, and the band spreads.

The instrument adds its own limit, the resolution: the smallest separation at which two bands still appear as two. An instrument that resolves 4 cm<sup>−1</sup> shows a band 1 cm<sup>−1</sup> wide as if it were 4 cm<sup>−1</sup> wide. Before concluding anything from a width, check that it is wider than the resolution.

Every measured intensity also carries noise. Much of this series is about one case of that problem: a weak signal sitting on top of a strong, unwanted one.

*Next: [how Raman scattering works](/writing/how-raman-scattering-works/).*

[^kirchhoff1860]: Kirchhoff, G.; Bunsen, R. Chemische Analyse durch Spectralbeobachtungen. *Ann. Phys. (Berlin, Ger.)* **1860**, *186*, 161–189. DOI: [10.1002/andp.18601860602](https://doi.org/10.1002/andp.18601860602)
[^kirchhoff1861]: Kirchhoff, G.; Bunsen, R. Chemische Analyse durch Spectralbeobachtungen. *Ann. Phys. (Berlin, Ger.)* **1861**, *189*, 337–381. DOI: [10.1002/andp.18611890702](https://doi.org/10.1002/andp.18611890702)
[^hollas]: Hollas, J. M. *Modern Spectroscopy*, 4th ed.; Wiley: Chichester, U.K., 2004.
[^herschel]: Herschel, W. Experiments on the Refrangibility of the Invisible Rays of the Sun. *Philos. Trans. R. Soc. London* **1800**, *90*, 284–292. DOI: [10.1098/rstl.1800.0015](https://doi.org/10.1098/rstl.1800.0015)
[^atkins]: Atkins, P.; de Paula, J.; Keeler, J. *Atkins' Physical Chemistry*, 11th ed.; Oxford University Press: Oxford, U.K., 2018.
[^mayerhofer]: Mayerhöfer, T. G.; Pahlow, S.; Popp, J. The Bouguer–Beer–Lambert Law: Shining Light on the Obscure. *ChemPhysChem* **2020**, *21*, 2029–2046. DOI: [10.1002/cphc.202000464](https://doi.org/10.1002/cphc.202000464)
