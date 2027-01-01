---
title: "Time-gated Raman: catch the signal before the glow"
summary: "Raman light leaves with the laser pulse and fluorescence follows over nanoseconds. How time-gated setups use that gap: Kerr gates, intensified cameras and SPAD arrays."
date: 2027-01-01
series: 7
draft: false
---

Clap in a large hall. The clap is instant and the echo hangs around for a while. If you could close your ears right after the clap, you would hear it without the echo.

Raman and fluorescence behave the same way. Raman scattering has no waiting step: the light comes out while the laser pulse is there. Fluorescence has to wait for an excited state to decay, typically about 1–10 ns for organic molecules.[^lakowicz] Send in a very short pulse, count only while it lasts, and you keep the Raman light and miss most of the glow (Figure 1a).

<figure>
<img src="/images/writing/time-gate.svg" alt="Left, a sharp Raman pulse at time zero and a fluorescence curve decaying over several nanoseconds. Right, the fraction of fluorescence passed by a gate against gate width, for lifetimes of 1, 3 and 10 nanoseconds." loading="lazy" />
<figcaption>

<strong>Figure 1.</strong> (a) Calculated arrival of photons after a 100 ps laser pulse, for a fluorescence lifetime of 3 ns. The shaded band is the gate. The two curves are not on the same vertical scale. (b) The fraction of fluorescence a gate of width $t$ lets through, $1 - \exp(-t/\tau)$, for lifetime $\tau$.

</figcaption>
</figure>

## How much you gain

A 100 ps gate lets through 3.3% of fluorescence with a 3 ns lifetime, 1% with a 10 ns lifetime and 9.5% with a 1 ns lifetime (Figure 1b).

The gain in data quality is smaller than those numbers suggest. Noise goes with the square root of the background (part 4), so cutting the background to 3.3% cuts its noise by a factor of about 5.5. That is still worth a lot: the same improvement by waiting would take about 30 times longer.

Gating struggles when the fluorescence is as fast as the gate. Some strongly quenched or aggregated dyes decay in a few hundred picoseconds, and a 100 ps gate rejects little of that. Slow emission is the easy case. Phosphorescence, mineral luminescence and room light are almost entirely removed.

## Three time-gated setups

A normal CCD takes milliseconds to read out, so it cannot do this alone. Van Duyne, Jeanmaire and Shriver showed the principle in 1974 with a mode-locked laser and time-resolved detection.[^vanduyne] Today's setups share a pulsed laser, collection optics, a filter to block the laser line (part 3) and a spectrograph. They differ mainly in where the shutter sits (Figure 2).

<figure>
<img src="/images/writing/time-gate-setups.svg" alt="Block diagrams of three time-gated Raman setups. In the Kerr gate, a liquid between crossed polarizers opens before the spectrograph. In the intensified CCD, an image intensifier after the spectrograph is switched electronically. In the SPAD setup, the detector array itself is gated." loading="lazy" />
<figcaption>

<strong>Figure 2.</strong> Where the gate (outlined) sits in three time-gated setups: (a) Kerr gate, (b) intensified CCD and (c) SPAD array. Schematic; mirrors and lenses are left out.

</figcaption>
</figure>

In a **Kerr gate**, the collected light meets two polarizers at right angles, so nothing gets through. Between them sits a liquid, such as carbon disulfide. A second, intense pulse split from the same laser briefly changes the liquid's optical properties, which rotates the polarization and lets light pass for a few picoseconds. Matousek and co-workers reached about 3 ps this way, with 15% transmission when open and a laser system that fills an optical table.[^matousek]

An **intensified CCD** puts an image intensifier in front of the camera, which passes a signal only while a voltage pulse is on. An electronic delay sets when that happens. Martyshkin and co-workers reported about 150 ps at pulse rates up to 110 MHz.[^martyshkin]

A **single-photon avalanche diode** (SPAD) array made in ordinary chip technology is both the detector and the shutter. Its pixels can be switched on and off electronically in well under a nanosecond. This is what made compact time-gated instruments possible,[^kostamovaara] including designs for planetary missions, where many minerals glow and weight is limited.[^blacksberg] Kögler and Heilala review the field.[^kogler]

## What it costs

**Sharpness.** A short pulse cannot also be a single colour. A Gaussian pulse obeys $\Delta t\,\Delta\nu \geq 0.441$, so a 10 ps pulse is at least 1.5 cm<sup>−1</sup> wide and a 1 ps pulse at least 15 cm<sup>−1</sup>. Very short pulses blur your peaks.

**Damage.** The same average power packed into short pulses means high peak intensity, which can burn dark or delicate samples. Instruments use many weak pulses for this reason.

**Noisier detectors.** SPADs also count heat-generated events and have timing jitter that smears the gate. They have fewer pixels than a scientific CCD.

**Leftover glow.** Fluorescence that arrives during the gate stays. Recording at several gate delays, before, on and after the pulse, and modelling the decay can reduce it further.

## What to take away

- Gating rejects fluorescence by arrival time, before it adds noise.
- It works best when the glow is strong and slow, and you cannot avoid it by changing wavelength.
- It needs a pulsed laser and a fast detector, so try the simpler fixes from part 4 first.

*Next: [CARS and SRS microscopy](/writing/coherent-raman-cars-and-srs/).*

[^lakowicz]: Lakowicz, J. R. *Principles of Fluorescence Spectroscopy*, 3rd ed.; Springer: New York, 2006. DOI: [10.1007/978-0-387-46312-4](https://doi.org/10.1007/978-0-387-46312-4)
[^vanduyne]: Van Duyne, R. P.; Jeanmaire, D. L.; Shriver, D. F. Mode-Locked Laser Raman Spectroscopy. New Technique for the Rejection of Interfering Background Luminescence Signals. *Anal. Chem.* **1974**, *46*, 213–222. DOI: [10.1021/ac60338a012](https://doi.org/10.1021/ac60338a012)
[^matousek]: Matousek, P.; Towrie, M.; Stanley, A.; Parker, A. W. Efficient Rejection of Fluorescence from Raman Spectra Using Picosecond Kerr Gating. *Appl. Spectrosc.* **1999**, *53*, 1485–1489. DOI: [10.1366/0003702991945993](https://doi.org/10.1366/0003702991945993)
[^martyshkin]: Martyshkin, D. V.; Ahuja, R. C.; Kudriavtsev, A.; Mirov, S. B. Effective Suppression of Fluorescence Light in Raman Measurements Using Ultrafast Time Gated Charge Coupled Device Camera. *Rev. Sci. Instrum.* **2004**, *75*, 630–635. DOI: [10.1063/1.1646743](https://doi.org/10.1063/1.1646743)
[^kostamovaara]: Kostamovaara, J.; Tenhunen, J.; Kögler, M.; Nissinen, I.; Nissinen, J.; Keränen, P. Fluorescence Suppression in Raman Spectroscopy Using a Time-Gated CMOS SPAD. *Opt. Express* **2013**, *21*, 31632. DOI: [10.1364/OE.21.031632](https://doi.org/10.1364/OE.21.031632)
[^blacksberg]: Blacksberg, J.; Alerstam, E.; Maruyama, Y.; Cochrane, C. J.; Rossman, G. R. Miniaturized Time-Resolved Raman Spectrometer for Planetary Science Based on a Fast Single Photon Avalanche Diode Detector Array. *Appl. Opt.* **2016**, *55*, 739. DOI: [10.1364/AO.55.000739](https://doi.org/10.1364/AO.55.000739)
[^kogler]: Kögler, M.; Heilala, B. Time-Gated Raman Spectroscopy – A Review. *Meas. Sci. Technol.* **2020**, *32*, 012002. DOI: [10.1088/1361-6501/abb044](https://doi.org/10.1088/1361-6501/abb044)
