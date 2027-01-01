---
title: "How Raman scattering works, and why polarizability decides it"
summary: "Watch molecules vibrate, see the difference between polarity and polarizability, and find out why some vibrations show up in a Raman spectrum while others never do."
date: 2027-01-01
series: 2
draft: false
---

Shine a green laser into a glass of solvent. Nearly all the light that scatters back out is the same green. A very small part is a slightly different colour, and the difference tells you which bonds are in the glass.

C. V. Raman and K. S. Krishnan reported this colour change in March 1928, working with sunlight and coloured filters.[^raman] Grigory Landsberg and Leonid Mandelstam found it in quartz the same year,[^landsberg] and Adolf Smekal had predicted it in 1923.[^smekal] To see why it happens you need two ideas that sound alike and mean different things.

## Polarity and polarizability are different things

**Polarity** describes a molecule left alone. In hydrogen chloride the chlorine pulls the shared electrons toward itself, so one end is slightly negative and the other slightly positive. The molecule has a permanent dipole moment, $\mu$. In N<sub>2</sub> the two atoms pull equally and $\mu$ is zero.

**Polarizability** describes how a molecule responds when pushed. Put any molecule in an electric field and the field pulls the electrons one way and the nuclei the other. That creates an extra, induced dipole, $p$, whose size is proportional to the field:

$$
p = \alpha E
$$

The constant $\alpha$ is the polarizability. It measures how easily the electron cloud can be distorted. Every molecule has it, polar or not, vibrating or not. Large atoms with loosely held electrons, as in I<sub>2</sub>, have a large $\alpha$; small, tightly held clouds, as in N<sub>2</sub>, have a small one.

Figure 1b shows two motions at once. The electrons swing with the light, which is very fast. The nuclei vibrate, which is much slower. As a bond stretches, the electrons become easier to push and the swing gets bigger. Raman scattering comes from that change.

<figure>
<img src="/images/writing/polarity-polarizability.svg" alt="Animation. Left, hydrogen chloride with a fixed permanent dipole. Right, nitrogen and iodine molecules vibrate while their electron clouds swing quickly in the field of light. The iodine cloud swings much farther and its swing changes much more as the bond stretches. A trace under each shows the induced dipole." />
<figcaption>

<strong>Figure 1.</strong> (a) Polarity: charge is shared unevenly even with no light. (b) Polarizability of a small and a large molecule as each vibrates. The traces share one vertical scale. Sizes and amplitudes are illustrative, both molecules are drawn vibrating at the same speed, and real light swings more times per vibration than shown.

</figcaption>
</figure>

The two properties are independent. Water is strongly polar (1.85 D) yet hard to polarize, about 1.5 Å<sup>3</sup>. Carbon tetrachloride has no dipole moment at all and a polarizability of about 10 Å<sup>3</sup>.[^cccbdb]

## Light makes the electrons oscillate

Light is an electric field that reverses hundreds of trillions of times per second. The induced dipole reverses with it, and an oscillating dipole radiates. If $\alpha$ stayed constant, the radiated light would have exactly the frequency of the incoming light. That is Rayleigh scattering, and it is almost all of what you get.

Now let the molecule vibrate. As a bond stretches and shortens, the electrons become easier and then harder to push, so $\alpha$ rises and falls at the vibrational frequency. The induced dipole is a fast oscillation whose strength swells and shrinks slowly (Figure 2a). A wave like that is the sum of three pure frequencies: the laser frequency $\nu_0$, and two weak sidebands at $\nu_0 - \nu_v$ and $\nu_0 + \nu_v$, where $\nu_v$ is the frequency of the vibration (Figure 2b).[^long] Those sidebands are the Raman light. Radio engineers will recognise amplitude modulation.

<figure>
<img src="/images/writing/modulation.svg" alt="Three waveforms: the fast oscillating field of light, a slowly oscillating polarizability, and their product, a fast wave whose height swells and shrinks. Beside them, a spectrum with a tall central line and two short lines on either side." loading="lazy" />
<figcaption>

<strong>Figure 2.</strong> (a) A vibration changes $\alpha$ slowly compared with the light, so the induced dipole $\alpha E$ is amplitude modulated. (b) The frequencies in that wave. Frequencies and depth of modulation are illustrative.

</figcaption>
</figure>

## Which vibrations you can see

The rule follows directly. A vibration shows in the Raman spectrum if it *changes* the polarizability. It shows in the infrared spectrum if it *changes* the dipole moment.[^hollas] Whether the molecule is polar to begin with does not decide it.

Carbon dioxide is the clearest case. It has no permanent dipole, and it has three kinds of vibration. Watch what each one does.

<figure>
<img src="/images/writing/co2-vibrations.svg" alt="Animation of carbon dioxide. In the symmetric stretch both oxygen atoms move out and in, the polarizability oscillates and the dipole moment stays zero. In the bend and the antisymmetric stretch the dipole moment oscillates and the polarizability stays constant to first order." />
<figcaption>

<strong>Figure 3.</strong> The vibrations of CO<sub>2</sub>. The traces show how $\mu$ and $\alpha$ change over one vibration. The bend can happen in two perpendicular planes, both at the same wavenumber; one is shown.

</figcaption>
</figure>

In the symmetric stretch the molecule grows and shrinks, so its electrons get easier and harder to push. The two ends stay mirror images, so the dipole stays zero: Raman only. It appears as a pair of bands at 1285 and 1388 cm<sup>−1</sup>, because the stretch mixes with an overtone of the bend, an effect called Fermi resonance.

In the antisymmetric stretch and the bend, the charge becomes lopsided first one way and then the other, so $\mu$ oscillates: infrared only. The polarizability changes equally for either direction of the motion, which cancels to first order. A molecule with a centre of symmetry like this never has a vibration that is active in both.

Two habits of Raman spectra follow. Electron-rich, symmetric bonds such as C=C, S–S and aromatic rings are strong, which suits carbon materials, polymers and minerals. Water barely shows, so you can measure things dissolved in it, which infrared spectroscopy finds hard.

## Stokes, anti-Stokes and the shift

In the quantum description the photon briefly distorts the molecule into a "virtual state" (Figure 4a). If the molecule ends up one vibrational level higher than it started, the photon leaves with less energy: Stokes scattering. If the molecule was already vibrating and drops back, the photon leaves with more: anti-Stokes.

<figure>
<img src="/images/writing/raman-effect.svg" alt="Left, an energy level diagram of Rayleigh, Stokes and anti-Stokes scattering through a virtual state. Right, a calculated spectrum with three Stokes bands and three weaker anti-Stokes bands mirrored on the other side of the laser line." loading="lazy" />
<figcaption>

<strong>Figure 4.</strong> (a) Rayleigh, Stokes and anti-Stokes scattering. Upward arrows are the laser photon. (b) Three bands of carbon tetrachloride around a 532 nm laser line, calculated for 295 K. Band positions are the known ones and the Stokes heights are illustrative. The number above each anti-Stokes band is its calculated intensity relative to its Stokes partner.

</figcaption>
</figure>

A spectrum is plotted against the Raman shift, the difference between the laser and the scattered light:

$$
\Delta\tilde{\nu} = \frac{1}{\lambda_\text{laser}} - \frac{1}{\lambda_\text{scattered}}
$$

The shift belongs to the molecule. A 1000 cm<sup>−1</sup> band appears at 561.9 nm with a 532 nm laser and at 851.9 nm with a 785 nm laser, and it is the same band. Part 5 exploits exactly this.

Anti-Stokes light is weaker because few molecules are vibrating before the laser arrives. The ratio is[^long]

$$
\frac{I_\text{anti-Stokes}}{I_\text{Stokes}} = \left(\frac{\tilde{\nu}_0 + \tilde{\nu}}{\tilde{\nu}_0 - \tilde{\nu}}\right)^{4} \exp\!\left(-\frac{hc\tilde{\nu}}{kT}\right)
$$

where $\tilde{\nu}_0$ is the laser wavenumber, $\tilde{\nu}$ the shift, $k$ the Boltzmann constant and $T$ the temperature. Because it depends on temperature and little else, a pair of bands can serve as a thermometer for the spot under the laser.

## Why the signal is so faint

A typical Raman cross-section for a common liquid in visible light is of the order of 10<sup>−30</sup> to 10<sup>−29</sup> cm<sup>2</sup> per molecule per steradian, many orders of magnitude below a strong absorption.[^mccreery] It also falls with the fourth power of the scattered frequency.[^long] Going from a 532 nm to a 785 nm laser makes the same band about 4.7 times weaker. Choosing a laser is a trade against that number, as the next part shows.

## What to take away

- Polarity is a permanent dipole. Polarizability is how easily a field can create one.
- A vibration is Raman active when it changes the polarizability, and infrared active when it changes the dipole moment.
- Most bands used to identify compounds fall at 400–1800 cm<sup>−1</sup>, with C–H, N–H and O–H stretches higher up.[^butler]

*Next: [inside a Raman instrument](/writing/inside-a-raman-instrument/).*

[^raman]: Raman, C. V.; Krishnan, K. S. A New Type of Secondary Radiation. *Nature* **1928**, *121*, 501–502. DOI: [10.1038/121501c0](https://doi.org/10.1038/121501c0)
[^landsberg]: Landsberg, G.; Mandelstam, L. Eine neue Erscheinung bei der Lichtzerstreuung in Krystallen. *Naturwissenschaften* **1928**, *16*, 557–558. DOI: [10.1007/BF01506807](https://doi.org/10.1007/BF01506807)
[^smekal]: Smekal, A. Zur Quantentheorie der Dispersion. *Naturwissenschaften* **1923**, *11*, 873–875. DOI: [10.1007/BF01576902](https://doi.org/10.1007/BF01576902)
[^long]: Long, D. A. *The Raman Effect: A Unified Treatment of the Theory of Raman Scattering by Molecules*; Wiley: Chichester, U.K., 2002. DOI: [10.1002/0470845767](https://doi.org/10.1002/0470845767)
[^hollas]: Hollas, J. M. *Modern Spectroscopy*, 4th ed.; Wiley: Chichester, U.K., 2004.
[^butler]: Butler, H. J.; Ashton, L.; Bird, B.; Cinque, G.; Curtis, K.; Dorney, J.; Esmonde-White, K.; Fullwood, N. J.; Gardner, B.; Martin-Hirsch, P. L.; Walsh, M. J.; McAinsh, M. R.; Stone, N.; Martin, F. L. Using Raman Spectroscopy to Characterize Biological Materials. *Nat. Protoc.* **2016**, *11*, 664–687. DOI: [10.1038/nprot.2016.036](https://doi.org/10.1038/nprot.2016.036)
[^mccreery]: McCreery, R. L. *Raman Spectroscopy for Chemical Analysis*; Wiley: New York, 2000. DOI: [10.1002/0471721646](https://doi.org/10.1002/0471721646)
[^cccbdb]: *NIST Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database Number 101; Johnson, R. D., III, Ed. DOI: [10.18434/T47C7Z](https://doi.org/10.18434/T47C7Z) (accessed 2027-01-01).
