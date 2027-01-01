---
title: "Time-gated Raman: reaching the detector before the fluorescence"
summary: "Raman light leaves the sample with the laser pulse, and fluorescence follows over nanoseconds. A fast enough gate keeps one and rejects most of the other. How well that works, and what limits it."
date: 2027-01-01
series: 7
draft: false
---

SERDS, in part 5, separates Raman from fluorescence by how each responds to the laser wavelength. Time gating separates them by when they arrive.

## Two clocks

Raman scattering has no waiting step. The scattered photon exists only while the laser field is distorting the molecule, so the Raman light follows the laser pulse to within picoseconds.

Fluorescence has to wait for an excited state to decay. For most organic fluorophores the lifetime is between about 1 and 10 ns,[^lakowicz] so after a short laser pulse the fluorescence trails on for many nanoseconds (Figure 1a).

If the laser delivers pulses shorter than the lifetime, and the detector counts only during each pulse, most of the Raman photons are kept and most of the fluorescence arrives too late to be counted.

<figure>
<img src="/images/writing/time-gate.svg" alt="Left, photon arrival against time: a sharp Raman peak lasting 100 picoseconds at time zero and a fluorescence curve decaying over several nanoseconds. Right, the fraction of fluorescence passed by a gate against gate width, for lifetimes of 1, 3 and 10 nanoseconds." loading="lazy" />
<figcaption><strong>Figure 1.</strong> (a) Calculated arrival of Raman and fluorescence photons after a 100 ps laser pulse, for a fluorescence lifetime of 3 ns. The shaded band is a gate that opens with the pulse. The two curves are not on the same vertical scale. (b) The fraction of the fluorescence that a gate lets through, 1 − exp(−<em>t</em>/<em>τ</em>) for gate width <em>t</em> and lifetime <em>τ</em>.</figcaption>
</figure>

## How much it helps

For a single lifetime *τ*, a gate of width *t* that opens with the pulse lets through a fraction 1 − exp(−*t*/*τ*) of the fluorescence (Figure 1b). A 100 ps gate passes 3.3% of fluorescence with a 3 ns lifetime, 1% with a 10 ns lifetime, and 9.5% with a 1 ns lifetime.

Part 4 argued that what matters is the shot noise of the background. Cutting the background to 3.3% cuts its noise by a factor of about 5.5, because noise goes with the square root. The gain is real and it is smaller than the rejection figure suggests.

The curves in Figure 1b also show the limit. Gating works well when the fluorescence is slow compared with the gate. When the lifetime is a few hundred picoseconds, as it is for some strongly quenched or aggregated fluorophores, a 100 ps gate rejects little. Slow emission is the easy case: phosphorescence and mineral luminescence, with lifetimes of microseconds or longer, are removed almost completely, and so is steady room light.

## Making a gate that fast

Ordinary CCDs take milliseconds to read out, so the gate has to be something else. Van Duyne, Jeanmaire and Shriver demonstrated the principle in 1974 with a mode-locked laser and time-resolved detection.[^vanduyne] Three approaches followed.

An optical Kerr gate uses a second, intense laser pulse to make a transparent medium briefly birefringent between crossed polarizers. Light passes only while that pulse is present. Matousek and co-workers reached a response time of about 3 ps this way, fast enough to reject even short-lived fluorescence.[^matousek] The gate transmitted 15% of the light when open, and it needed an amplified picosecond laser system that fills an optical table.

An intensified CCD places a gated image intensifier in front of the camera. Martyshkin and co-workers reported a time resolution of about 150 ps at pulse rates up to 110 MHz with one.[^martyshkin]

The third approach is the one that made compact instruments possible. A single-photon avalanche diode, or SPAD, built in standard CMOS can be switched on and off electronically in well under a nanosecond. Placed behind a spectrograph, such detectors record a gated spectrum with a small pulsed laser and no intensifier.[^kostamovaara] The same idea has been developed for planetary instruments, where many minerals fluoresce and mass is limited.[^blacksberg] Kögler and Heilala review the field.[^kogler]

## Costs

**Pulse length against resolution.** A short pulse cannot also be a narrow line. For a Gaussian pulse the product of duration and bandwidth is at least 0.441, so a 100 ps pulse is at least 0.15 cm<sup>−1</sup> wide, a 10 ps pulse 1.5 cm<sup>−1</sup>, and a 1 ps pulse 15 cm<sup>−1</sup>. Pulses of tens of picoseconds keep the Raman bands sharp. Much shorter pulses blur them, whatever the spectrograph.

**Peak power.** The same average power delivered in short pulses means a high peak intensity, which can damage dark or delicate samples. Practical instruments use high repetition rates and low pulse energies.

**Detector noise.** SPADs count thermally generated events as well as photons, and each detector has timing jitter that smears the gate. Gating shortens the time during which those dark counts accumulate, which helps, but the detectors are still noisier and have fewer pixels than a scientific CCD.

**Residual fluorescence.** Whatever arrives inside the gate stays. It can be reduced further by recording several gate delays and modelling the decay.

Time gating is most useful where the fluorescence is strong, long-lived and cannot be avoided by choice of wavelength.

*Next: [CARS and SRS microscopy](/writing/coherent-raman-cars-and-srs/).*

[^lakowicz]: Lakowicz, J. R. *Principles of Fluorescence Spectroscopy*, 3rd ed.; Springer: New York, 2006. DOI: [10.1007/978-0-387-46312-4](https://doi.org/10.1007/978-0-387-46312-4)
[^vanduyne]: Van Duyne, R. P.; Jeanmaire, D. L.; Shriver, D. F. Mode-Locked Laser Raman Spectroscopy. New Technique for the Rejection of Interfering Background Luminescence Signals. *Anal. Chem.* **1974**, *46*, 213–222. DOI: [10.1021/ac60338a012](https://doi.org/10.1021/ac60338a012)
[^matousek]: Matousek, P.; Towrie, M.; Stanley, A.; Parker, A. W. Efficient Rejection of Fluorescence from Raman Spectra Using Picosecond Kerr Gating. *Appl. Spectrosc.* **1999**, *53*, 1485–1489. DOI: [10.1366/0003702991945993](https://doi.org/10.1366/0003702991945993)
[^martyshkin]: Martyshkin, D. V.; Ahuja, R. C.; Kudriavtsev, A.; Mirov, S. B. Effective Suppression of Fluorescence Light in Raman Measurements Using Ultrafast Time Gated Charge Coupled Device Camera. *Rev. Sci. Instrum.* **2004**, *75*, 630–635. DOI: [10.1063/1.1646743](https://doi.org/10.1063/1.1646743)
[^kostamovaara]: Kostamovaara, J.; Tenhunen, J.; Kögler, M.; Nissinen, I.; Nissinen, J.; Keränen, P. Fluorescence Suppression in Raman Spectroscopy Using a Time-Gated CMOS SPAD. *Opt. Express* **2013**, *21*, 31632. DOI: [10.1364/OE.21.031632](https://doi.org/10.1364/OE.21.031632)
[^blacksberg]: Blacksberg, J.; Alerstam, E.; Maruyama, Y.; Cochrane, C. J.; Rossman, G. R. Miniaturized Time-Resolved Raman Spectrometer for Planetary Science Based on a Fast Single Photon Avalanche Diode Detector Array. *Appl. Opt.* **2016**, *55*, 739. DOI: [10.1364/AO.55.000739](https://doi.org/10.1364/AO.55.000739)
[^kogler]: Kögler, M.; Heilala, B. Time-Gated Raman Spectroscopy – A Review. *Meas. Sci. Technol.* **2020**, *32*, 012002. DOI: [10.1088/1361-6501/abb044](https://doi.org/10.1088/1361-6501/abb044)
