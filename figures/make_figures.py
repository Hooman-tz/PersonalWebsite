"""Figures for the "Raman explained" series.

Curves are calculated from the equation named in their article, or are labelled
schematics. The two "measured" figures plot spectra that the Grant Lab already
publishes on serds.ca (copies and provenance in figures/data/). Run with any Python that has
numpy and matplotlib:

    python figures/make_figures.py

SVGs are written to public/images/writing/. Printed numbers are the values the
articles quote.
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent.parent / "public" / "images" / "writing"
OUT.mkdir(parents=True, exist_ok=True)

# One colour per role, the same in every figure of the series.
INK = "#1c2114"
FRAME = "#8A949C"
LASER = "#009988"  # excitation laser
LASER2 = "#EE3377"  # second laser (shifted line, Stokes beam)
RAMAN = "#0077BB"  # Raman signal, Stokes side
ANTI = "#33BBEE"  # anti-Stokes Raman
FLUO = "#EE7733"  # fluorescence and other background
TINT = "#EEF1F3"

W = 6.5  # inches; shown at about 720 px on the site

plt.rcParams.update({
    "font.family": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8,
    "axes.labelsize": 8.5,
    "axes.labelcolor": INK,
    "axes.edgecolor": FRAME,
    "axes.linewidth": 0.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": FRAME,
    "ytick.color": FRAME,
    "xtick.labelcolor": INK,
    "ytick.labelcolor": INK,
    "xtick.major.width": 0.5,
    "ytick.major.width": 0.5,
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "lines.linewidth": 1.0,
    "text.color": INK,
    "savefig.transparent": True,
    # Maths in labels uses the same Arial as the text: upright by default, italic for variables via \mathit.
    "mathtext.default": "regular",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold",
})

H = 6.62607015e-34
C = 2.99792458e10  # cm/s
KB = 1.380649e-23


def tone(color, t):
    """Mix a colour with white: t = 1 keeps it, t = 0 is white. Avoids alpha, which some renderers drop."""
    rgb = np.array(matplotlib.colors.to_rgb(color))
    return tuple(1 - t * (1 - rgb))


def panel(ax, letter, dx=-0.02, dy=1.04):
    ax.text(dx, dy, letter, transform=ax.transAxes, fontweight="bold", fontsize=9.5, va="bottom", ha="right")


def bare(ax):
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def arrow(ax, xy0, xy1, color, lw=1.0, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch(xy0, xy1, arrowstyle=style, mutation_scale=7, color=color, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0))


def lorentz(x, x0, fwhm, h=1.0):
    g = fwhm / 2
    return h * g * g / ((x - x0) ** 2 + g * g)


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    print(f"wrote {name}.svg")


# 1. Basics: which motion answers to which light
def fig_spectrum_map():
    fig = plt.figure(figsize=(W, 2.9))
    a = fig.add_axes([0.03, 0.08, 0.27, 0.80])
    b = fig.add_axes([0.40, 0.30, 0.58, 0.40])
    bare(a)
    a.set_xlim(0, 10)
    a.set_ylim(0, 10)
    for base, n, x0, x1 in ((0.6, 4, 0.8, 5.0), (6.4, 4, 2.6, 6.8)):
        for v in range(n):
            y = base + 0.75 * v
            a.plot([x0, x1], [y, y], color=INK, lw=1.0 if v == 0 else 0.5)
    for j in range(1, 5):
        a.plot([0.8, 2.3], [0.6 + 0.11 * j] * 2, color=FRAME, lw=0.5)
    arrow(a, (4.3, 0.6), (4.3, 1.35), RAMAN)
    arrow(a, (3.4, 0.6), (3.4, 6.4), FLUO)
    a.text(5.25, 1.0, "vibration\n(infrared)", va="center", fontsize=7.5)
    a.text(3.65, 4.5, "electronic\n(ultraviolet,\nvisible)", va="center", fontsize=7.5)
    a.text(0.8, 0.3, "rotation (microwave)", va="top", fontsize=7.5)
    a.text(5.25, 2.9, "ground state", va="center", fontsize=7.5, color="#5b646b")
    a.text(7.0, 7.5, "excited\nstate", va="center", fontsize=7.5, color="#5b646b")
    a.annotate("", xy=(0.15, 9.6), xytext=(0.15, 0.4), arrowprops=dict(arrowstyle="-|>", color=FRAME, lw=0.5))
    a.text(-0.1, 5.0, "energy", rotation=90, va="center", ha="right", fontsize=8)
    panel(a, "a", dx=0.0, dy=1.0)

    b.set_xscale("log")
    b.set_xlim(1e-5, 10)  # wavelength in cm: 100 nm to 10 cm
    b.set_ylim(0, 1)
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    spans = [(1e-5, 7.8e-5, FLUO, "electronic\ntransitions"), (2.5e-4, 2.5e-3, RAMAN, "vibrations"),
             (2.5e-3, 10, FRAME, "rotations")]
    for x0, x1, col, lab in spans:
        b.axvspan(x0, x1, ymin=0.0, ymax=0.62, color=tone(col, 0.28), lw=0)
        b.text(np.sqrt(x0 * x1), 0.31, lab, ha="center", va="center", fontsize=8)
    b.text(np.sqrt(7.8e-5 * 2.5e-4), 0.31, "over-\ntones", ha="center", va="center", fontsize=7, color="#5b646b")
    regions = [(1e-5, 4e-5, "UV"), (4e-5, 7.8e-5, "visible"), (7.8e-5, 2.5e-4, "near-IR"),
               (2.5e-4, 2.5e-3, "mid-IR"), (2.5e-3, 0.1, "far-IR"), (0.1, 10, "microwave")]
    for x0, x1, lab in regions:
        b.text(np.sqrt(x0 * x1), 0.80, lab, ha="center", va="center", fontsize=7.5, color="#5b646b",
               rotation=90 if lab == "visible" else 0)
        if x0 > 1e-5:
            b.plot([x0, x0], [0.66, 0.94], color=FRAME, lw=0.5)
    ticks = [1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 10]
    b.set_xticks(ticks)
    b.set_xticklabels(["100 nm", "1 µm", "10 µm", "100 µm", "1 mm", "1 cm", "10 cm"])
    b.minorticks_off()
    b.set_xlabel("wavelength")
    top = b.secondary_xaxis("top")
    top.set_xticks(ticks)
    top.set_xticklabels(["100 000", "10 000", "1000", "100", "10", "1", "0.1"])
    top.minorticks_off()
    top.set_xlabel("wavenumber (cm$^{-1}$)", labelpad=5)
    top.spines["top"].set_color(FRAME)
    top.spines["top"].set_linewidth(0.5)
    top.tick_params(color=FRAME, labelcolor=INK, width=0.5, length=3)
    panel(b, "b", dx=-0.03, dy=1.32)
    save(fig, "spectrum-map")


# 2. Raman effect: level diagram and the Stokes / anti-Stokes pair
def boltz_ratio(shift, laser_nm, T):
    v0 = 1e7 / laser_nm
    return ((v0 + shift) / (v0 - shift)) ** 4 * np.exp(-H * C * shift / (KB * T))


def fig_raman_effect():
    fig = plt.figure(figsize=(W, 2.9))
    a = fig.add_axes([0.04, 0.10, 0.36, 0.78])
    b = fig.add_axes([0.50, 0.19, 0.48, 0.66])
    bare(a)
    a.set_xlim(0, 10)
    a.set_ylim(-1.3, 10)
    a.plot([0.4, 9.6], [0, 0], color=INK, lw=1.0)
    a.plot([0.4, 9.6], [1.5, 1.5], color=INK, lw=0.5)
    a.text(9.75, 0, r"$\mathit{v}$ = 0", va="center", fontsize=7.5)
    a.text(9.75, 1.5, r"$\mathit{v}$ = 1", va="center", fontsize=7.5)
    for x0, x1, y in ((0.7, 2.9, 8.0), (3.9, 6.1, 8.0), (7.1, 9.3, 9.5)):
        a.plot([x0, x1], [y, y], color=FRAME, lw=0.75, ls=(0, (3, 2)))
    a.text(5.0, 8.35, "virtual state", ha="center", fontsize=7.5, color="#5b646b")
    sets = [(1.3, 2.3, 0, 8.0, 0, INK, "Rayleigh"), (4.5, 5.5, 0, 8.0, 1.5, RAMAN, "Stokes"),
            (7.7, 8.7, 1.5, 9.5, 0, ANTI, "anti-Stokes")]
    for xu, xd, y0, yv, y1, col, lab in sets:
        arrow(a, (xu, y0), (xu, yv), LASER)
        arrow(a, (xd, yv), (xd, y1), col)
        a.text((xu + xd) / 2, -0.55, lab, ha="center", va="top", fontsize=8)
    panel(a, "a", dx=0.02, dy=0.99)

    x = np.linspace(-620, 620, 4000)
    bands = [(218, 0.55), (314, 0.50), (459, 1.00)]  # CCl4 shifts; Stokes heights illustrative
    T, laser = 295.0, 532.0
    stokes = sum(lorentz(x, s, 9, h) for s, h in bands)
    anti = sum(lorentz(x, -s, 9, h * boltz_ratio(s, laser, T)) for s, h in bands)
    ray = lorentz(x, 0, 6, 30)
    b.plot(x[x > 40], stokes[x > 40], color=RAMAN)
    b.plot(x[x < -40], anti[x < -40], color=ANTI)
    m = np.abs(x) <= 40
    b.plot(x[m], np.minimum(ray[m] + stokes[m] + anti[m], 1.22), color=INK, lw=0.75)
    b.set_ylim(0, 1.25)
    b.set_xlim(-620, 620)
    b.set_xticks([-400, -200, 0, 200, 400])
    b.set_yticks([0, 0.5, 1])
    b.set_xlabel("Raman shift (cm$^{-1}$)")
    b.set_ylabel("intensity (relative)")
    b.text(0, 1.27, "Rayleigh\n(off scale)", ha="center", va="bottom", fontsize=7.5)
    b.text(330, 1.12, "Stokes", ha="center", color=RAMAN, fontsize=8)
    b.text(-330, 1.12, "anti-Stokes", ha="center", color=ANTI, fontsize=8)
    for s, h in bands:
        r = boltz_ratio(s, laser, T)
        b.text(s, h + 0.04, f"{s}", ha="center", fontsize=7)
        b.text(-s, h * r + 0.04, f"{r:.2f}×", ha="center", fontsize=7)
        print(f"  CCl4 {s} cm-1: anti-Stokes/Stokes = {r:.3f} at {T:.0f} K, {laser:.0f} nm")
    panel(b, "b", dx=-0.13, dy=1.06)
    save(fig, "raman-effect")


# 2b. Why a vibration shifts the colour: a modulated dipole is three frequencies
def fig_modulation():
    t = np.linspace(0, 4, 4000)  # in vibrational periods
    f_light, depth = 9.0, 0.5   # illustrative: real light is 10-50 times faster than the vibration
    e = np.cos(2 * np.pi * f_light * t)
    alpha = 1 + depth * np.cos(2 * np.pi * t)
    fig = plt.figure(figsize=(W, 3.5))
    axes = [fig.add_axes([0.14, y, 0.50, 0.23]) for y in (0.70, 0.41, 0.12)]
    for ax, y, col, lab in zip(axes, (e, alpha, alpha * e), (LASER, FRAME, INK),
                               ("light's field\n$\\mathit{E}$", "polarizability\n$\\alpha$", "induced dipole\n$\\alpha\\mathit{E}$")):
        ax.plot(t, y, color=col, lw=0.9)
        ax.set_xlim(0, 4)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.text(-0.03, 0.5, lab, transform=ax.transAxes, ha="right", va="center", fontsize=7.5)
    axes[0].set_xticks([])
    axes[1].set_xticks([])
    axes[1].set_ylim(0, 1.65)
    axes[2].plot(t, alpha, color=FRAME, lw=0.6, ls=(0, (3, 2)))
    axes[2].plot(t, -alpha, color=FRAME, lw=0.6, ls=(0, (3, 2)))
    axes[2].set_xticks([0, 1, 2, 3, 4])
    axes[2].set_xlabel("time (vibrational periods)")
    s = fig.add_axes([0.74, 0.12, 0.25, 0.70])
    for f, h, col, lab in ((f_light - 1, depth / 2, RAMAN, "Stokes"), (f_light, 1.0, INK, "Rayleigh"),
                           (f_light + 1, depth / 2, ANTI, "anti-\nStokes")):
        s.plot([f, f], [0, h], color=col, lw=2.5, solid_capstyle="butt")
        s.text(f, h + 0.04, lab, ha="center", va="bottom", fontsize=7.5, color=col)
    s.set_xlim(f_light - 2.2, f_light + 2.2)
    s.set_ylim(0, 1.2)
    s.set_yticks([])
    s.spines["left"].set_visible(False)
    s.set_xticks([f_light - 1, f_light, f_light + 1])
    s.set_xticklabels([r"$\mathit{\nu}_0-\mathit{\nu}_v$", r"$\mathit{\nu}_0$", r"$\mathit{\nu}_0+\mathit{\nu}_v$"], fontsize=7.5)
    s.set_xlabel("frequency of the dipole")
    panel(axes[0], "a", dx=-0.23, dy=0.92)
    panel(s, "b", dx=-0.02, dy=1.06)
    save(fig, "modulation")


# 3. Instrument: the optical train, and where the Stokes window lands
def stokes_nm(laser_nm, shift):
    return 1e7 / (1e7 / laser_nm - shift)


def fig_instrument():
    fig = plt.figure(figsize=(W, 4.6))
    a = fig.add_axes([0.03, 0.50, 0.94, 0.45])
    b = fig.add_axes([0.16, 0.10, 0.80, 0.27])
    bare(a)
    a.set_xlim(0, 13)
    a.set_ylim(0, 5.2)
    y = 1.9
    grey = "#C9CFD3"
    # sample, objective
    a.add_patch(Rectangle((0.55, y - 0.7), 0.22, 1.4, color="#6b747a", lw=0))
    a.add_patch(matplotlib.patches.Ellipse((1.75, y), 0.32, 1.25, color=grey, lw=0))
    # laser and its line filter
    a.add_patch(Rectangle((3.05, 4.1), 1.3, 0.75, color=tone(LASER, 0.3), lw=0))
    a.text(3.7, 4.475, "laser", ha="center", va="center", fontsize=8)
    a.add_patch(Rectangle((3.3, 3.25), 0.8, 0.1, color=grey, lw=0))
    a.text(4.3, 3.3, "laser-line filter", va="center", fontsize=7.5)
    # dichroic
    a.plot([3.25, 4.15], [y - 0.45, y + 0.45], color="#6b747a", lw=1.5, solid_capstyle="butt")
    # beams
    a.plot([3.7, 3.7], [4.1, y], color=LASER, lw=1.0)
    a.plot([3.7, 0.77], [y + 0.07, y + 0.07], color=LASER, lw=1.0)
    a.plot([0.77, 6.9], [y - 0.07, y - 0.07], color=RAMAN, lw=1.0)
    a.plot([0.77, 3.7], [y - 0.16, y - 0.16], color=LASER, lw=0.5, ls=(0, (2, 2)))
    a.plot([3.7, 5.1], [y - 0.16, y - 0.16], color=LASER, lw=0.5, ls=(0, (2, 2)))
    # long-pass filter, lens, slit
    a.add_patch(Rectangle((5.05, y - 0.6), 0.1, 1.2, color=grey, lw=0))
    a.add_patch(matplotlib.patches.Ellipse((6.1, y), 0.26, 1.1, color=grey, lw=0))
    for yy in (y + 0.12, y - 0.72):
        a.add_patch(Rectangle((6.9, yy), 0.1, 0.6, color="#6b747a", lw=0))
    # spectrograph as a tinted container
    a.add_patch(Rectangle((7.45, 0.55), 5.3, 3.3, color=TINT, lw=0))
    a.text(10.1, 3.55, "spectrograph", ha="center", fontsize=8, color="#5b646b")
    a.plot([7.0, 8.9], [y - 0.07, y - 0.07], color=RAMAN, lw=1.0)
    a.add_patch(Rectangle((8.9, y - 0.7), 0.12, 1.4, color="#6b747a", lw=0))
    for k, yy in enumerate(np.linspace(-0.85, 0.85, 5)):
        a.plot([9.02, 12.0], [y - 0.07, y + yy], color=tone(RAMAN, 0.4 + 0.15 * k), lw=0.75)
    a.add_patch(Rectangle((12.0, y - 1.05), 0.16, 2.1, color="#6b747a", lw=0))
    labels = [(0.66, "sample"), (1.75, "objective"), (3.7, "dichroic\nmirror"), (5.1, "long-pass\nfilter"),
              (6.1, "lens"), (6.95, "slit"), (8.96, "grating"), (12.08, "CCD")]
    for xx, lab in labels:
        a.text(xx, 0.42 if xx < 7.4 else 0.75, lab, ha="center", va="top", fontsize=7.5)
    a.text(2.6, y + 0.25, "laser in", ha="center", fontsize=7, color=LASER)
    a.text(2.6, y - 0.62, "scattered light out", ha="center", fontsize=7, color=RAMAN)
    panel(a, "a", dx=0.02, dy=0.93)

    lasers = [532, 785, 1064]
    for i, L in enumerate(lasers):
        yy = len(lasers) - 1 - i
        b.barh(yy, stokes_nm(L, 3500) - L, left=L, height=0.42, color=tone(RAMAN, 0.28), lw=0)
        b.barh(yy, stokes_nm(L, 1800) - stokes_nm(L, 400), left=stokes_nm(L, 400), height=0.42, color=RAMAN, lw=0)
        b.plot([L, L], [yy - 0.32, yy + 0.32], color=LASER, lw=1.5)
        print(f"  {L} nm laser: 400-1800 cm-1 at {stokes_nm(L, 400):.0f}-{stokes_nm(L, 1800):.0f} nm; "
              f"3500 cm-1 at {stokes_nm(L, 3500):.0f} nm")
    b.set_yticks(range(len(lasers)))
    b.set_yticklabels([f"{L} nm" for L in reversed(lasers)])
    b.tick_params(axis="y", length=0)
    b.spines["left"].set_visible(False)
    b.set_ylim(-0.5, 2.9)
    b.set_xlim(450, 1750)
    b.set_xticks([500, 750, 1000, 1250, 1500, 1750])
    b.set_xlabel("wavelength of the scattered light (nm)")
    b.set_ylabel("laser", labelpad=8)
    b.axvline(1100, color=INK, lw=0.5, ls=(0, (4, 3)))
    b.text(1112, 2.72, "silicon stops responding\nnear 1100 nm", va="top", fontsize=7.5)
    b.text(stokes_nm(532, 400), 2.32, "fingerprint, 400–1800 cm$^{-1}$", ha="left", fontsize=7.5, color=RAMAN)
    b.text(stokes_nm(532, 3500) + 8, 2.0, "to 3500 cm$^{-1}$", va="center", fontsize=7.5, color="#5b646b")
    panel(b, "b", dx=-0.13, dy=1.0)
    save(fig, "raman-instrument")


# 4a. Fluorescence as it is recorded: measured spectra published on serds.ca
def published(name):
    return json.loads((Path(__file__).resolve().parent / "data" / f"serds-ca-{name}.json").read_text())


def fig_fluorescence_measured():
    d = published("orange-paper")
    x, y = np.array(d["shift"]), np.array(d["intensity"])
    fig = plt.figure(figsize=(W, 2.9))
    a = fig.add_axes([0.07, 0.17, 0.55, 0.72])
    b = fig.add_axes([0.70, 0.17, 0.29, 0.72])
    # a: everything under a straight-line hull of the dips is light that is not in the Raman bands
    a.fill_between(x, 0, y, color=tone(FLUO, 0.3), lw=0)
    a.plot(x, y, color=INK, lw=0.7)
    z = (x >= 1000) & (x <= 1200)
    a.add_patch(Rectangle((1000, y[z].min() - 0.03), 200, np.ptp(y[z]) + 0.06, fill=False, ec=RAMAN, lw=0.9))
    a.text(820, 0.33, "mostly fluorescence", ha="center", fontsize=9, color="#9a4a14")
    a.text(1095, y[z].max() + 0.07, "Raman bands", ha="center", fontsize=8, color=RAMAN)
    a.set_xlim(250, 1800)
    a.set_ylim(0, 1.08)
    a.set_yticks([])
    a.set_xticks([400, 800, 1200, 1600])
    a.set_xlabel("Raman shift (cm$^{-1}$)")
    a.set_ylabel("detected light (a.u.)")
    b.fill_between(x[z], y[z].min() - 0.06, y[z], color=tone(FLUO, 0.3), lw=0)
    b.plot(x[z], y[z], color=INK, lw=0.9)
    b.set_xlim(1000, 1200)
    b.set_ylim(y[z].min() - 0.06, y[z].max() + 0.05)
    b.set_yticks([])
    b.set_xticks([1000, 1100, 1200])
    b.set_xlabel("Raman shift (cm$^{-1}$)")
    b.set_title("boxed region, enlarged", fontsize=7.5, color=RAMAN, pad=3)
    panel(a, "a", dx=-0.04, dy=1.01)
    panel(b, "b", dx=-0.04, dy=1.01)
    save(fig, "fluorescence-measured")


# 4b. Fluorescence is light: what the detector records, and what subtraction leaves behind
def fig_shot_noise():
    rng = np.random.default_rng(7)
    x = np.linspace(400, 1800, 700)
    peak = 1000.0
    raman = peak * (lorentz(x, 1003, 12, 1.0) + lorentz(x, 1450, 22, 0.55) + lorentz(x, 620, 14, 0.35)
                    + lorentz(x, 1660, 26, 0.45))
    shape = np.exp(-0.5 * ((x - 900) / 650) ** 2)
    ratios = (0, 10, 100)
    fig, axes = plt.subplots(2, 3, figsize=(W, 3.9), sharex=True, sharey="row")
    fig.subplots_adjust(left=0.11, right=0.99, bottom=0.12, top=0.9, wspace=0.08, hspace=0.16)
    for j, ratio in enumerate(ratios):
        bg = ratio * peak * shape
        counts = rng.poisson(raman + bg)
        top, bot = axes[0, j], axes[1, j]
        top.fill_between(x, 0, bg / 1e3, color=tone(FLUO, 0.35), lw=0)
        top.plot(x, counts / 1e3, color=INK, lw=0.6)
        bot.plot(x, (counts - bg) / 1e3, color=RAMAN, lw=0.6)
        snr = peak / np.sqrt(peak + ratio * peak * shape[np.argmin(abs(x - 1003))])
        top.set_title("no fluorescence" if ratio == 0 else f"fluorescence {ratio}× the band", fontsize=8.5, pad=6)
        bot.text(0.5, 0.97, f"signal-to-noise {snr:.0f}" if snr >= 10 else f"signal-to-noise {snr:.1f}",
                 transform=bot.transAxes, ha="center", va="top", fontsize=7.5, color="#5b646b")
        for ax in (top, bot):
            ax.set_xlim(400, 1800)
            ax.set_xticks([500, 1000, 1500])
            if j:
                ax.spines["left"].set_visible(False)
                ax.tick_params(axis="y", length=0)
        print(f"  background {ratio}x: SNR at the 1003 band = {snr:.1f}")
    axes[0, 0].set_ylim(0, 112)
    axes[0, 0].set_yticks([0, 50, 100])
    axes[1, 0].set_ylim(-1.0, 1.7)
    axes[1, 0].set_yticks([0, 1])
    axes[0, 0].set_ylabel("what is recorded\n(thousand counts)")
    axes[1, 0].set_ylabel("after subtracting\nthe background")
    axes[0, 2].text(1100, 45, "fluorescence\nlight", ha="center", fontsize=8, color="#9a4a14")
    axes[1, 1].set_xlabel("Raman shift (cm$^{-1}$)")
    save(fig, "shot-noise")


# 5a. SERDS on a real sample (green paper, published on serds.ca)
def fig_serds_measured():
    d = published("green-paper")
    one, two, diff, net = (np.array(d[k]) for k in ("one", "two", "diff", "net"))
    x = np.linspace(*d["range_cm-1"], one.size)
    fig, axes = plt.subplots(3, 1, figsize=(W, 4.4), sharex=True)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.11, top=0.97, hspace=0.18)
    a, b, c = axes
    a.plot(x, one, color=LASER, lw=0.9)
    a.plot(x, two, color=LASER2, lw=0.9)
    a.set_ylim(0.25, 1.05)
    a.text(1180, 0.93, "laser 1", color=LASER, fontsize=8)
    a.text(1240, 0.93, "laser 2, shifted by about 10 cm$^{-1}$", color=LASER2, fontsize=8)
    a.set_ylabel("recorded")
    b.axhline(0, color=FRAME, lw=0.5)
    b.plot(x, diff, color=RAMAN, lw=0.9)
    b.set_ylabel("difference")
    c.plot(x, net, color=RAMAN, lw=1.0)
    c.set_ylabel("reconstructed")
    c.set_xlabel("Raman shift (cm$^{-1}$)")
    c.set_xlim(*d["range_cm-1"])
    for ax, letter in zip(axes, "abc"):
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        panel(ax, letter, dx=-0.055, dy=0.88)
    save(fig, "serds-measured")


# 5. SERDS: two lasers, one difference, one reconstruction
def fig_serds():
    rng = np.random.default_rng(3)
    x = np.arange(300, 1800, 1.0)
    shift = 10.0
    band = 1e5  # counts in the strongest band

    def raman(xx):
        return band * (lorentz(xx, 520, 10, 0.45) + lorentz(xx, 1003, 10, 1.0) + lorentz(xx, 1085, 14, 0.5)
                       + lorentz(xx, 1450, 20, 0.6) + lorentz(xx, 1600, 16, 0.4))

    bg = 20 * band * np.exp(-0.5 * ((x - 800) / 700) ** 2) * (1 + 0.03 * np.sin(x / 90.0))
    s1 = rng.poisson(raman(x) + bg).astype(float)
    s2 = rng.poisson(raman(x - shift) + bg).astype(float)  # every band moves with the laser; the background stays
    diff = s1 - s2
    recon = np.cumsum(diff - diff.mean())
    recon -= np.polyval(np.polyfit(x, recon, 1), x)
    fig, axes = plt.subplots(3, 1, figsize=(W, 4.3), sharex=True)
    fig.subplots_adjust(left=0.12, right=0.98, bottom=0.11, top=0.96, hspace=0.25)
    a, b, c = axes
    a.plot(x, s1 / 1e6, color=LASER, lw=0.8)
    a.plot(x, s2 / 1e6, color=LASER2, lw=0.8)
    a.set_ylabel("counts (millions)")
    a.set_ylim(0, 2.45)
    a.set_yticks([0, 1, 2])
    a.text(1180, 2.2, "laser 1", color=LASER, fontsize=8)
    a.text(1320, 2.2, "laser 2, shifted by 10 cm$^{-1}$", color=LASER2, fontsize=8)
    b.plot(x, diff / 1e3, color=RAMAN, lw=0.6)
    b.set_ylabel("difference\n(thousands)")
    b.set_ylim(-75, 75)
    b.set_yticks([-50, 0, 50])
    c.plot(x, raman(x) * shift, color="#B4BBC0", lw=2.4)
    c.plot(x - shift / 2, recon, color=RAMAN, lw=0.8)
    c.set_ylabel("rebuilt spectrum")
    c.set_yticks([])
    c.spines["left"].set_visible(False)
    c.text(1790, 0.86 * band * shift, "true Raman spectrum", color="#5b646b", fontsize=7.5, ha="right")
    c.text(1790, 0.68 * band * shift, "rebuilt from the difference", color=RAMAN, fontsize=7.5, ha="right")
    c.set_xlabel("Raman shift (cm$^{-1}$)")
    c.set_xlim(300, 1800)
    for ax, letter in zip(axes, "abc"):
        panel(ax, letter, dx=-0.12, dy=0.92)
    k = np.argmin(abs(x - 1003))
    print(f"  SERDS: background at 1003 = {bg[k]:.3g} counts ({bg[k] / band:.0f}x the band), "
          f"difference noise sd = {np.sqrt(2 * bg[k]):.0f} counts, difference swing = {diff.max():.0f}")
    save(fig, "serds-simulated")


# 6. SERS: the enhancement dies within a few nanometres
def fig_sers_distance():
    fig = plt.figure(figsize=(W, 2.8))
    ax = fig.add_axes([0.11, 0.18, 0.5, 0.74])
    d = np.linspace(0, 10, 400)
    for a_nm, t, xl in ((10, 0.5, 1.0), (20, 0.75, 2.2), (40, 1.0, 4.0)):
        y = (1 + d / a_nm) ** -10
        ax.plot(d, y, color=tone(RAMAN, t))
        ax.text(xl + 0.12, (1 + xl / a_nm) ** -10 + 0.035, f"{a_nm} nm", fontsize=7.5, color=RAMAN)
        print(f"  SERS, radius {a_nm} nm: signal at 1 nm = {(1 + 1 / a_nm) ** -10:.2f}, "
              f"at 5 nm = {(1 + 5 / a_nm) ** -10:.3f}")
    ax.text(4.12, 0.5, "particle radius", fontsize=7.5, color="#5b646b")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.02)
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("distance from the metal surface (nm)")
    ax.set_ylabel("SERS signal (relative to contact)")
    s = fig.add_axes([0.72, 0.16, 0.27, 0.74])
    bare(s)
    s.set_xlim(-1.7, 1.7)
    s.set_ylim(-2.1, 2.1)
    s.set_aspect("equal")
    yy, xx = np.mgrid[-2.1:2.1:300j, -1.7:1.7:300j]
    r = np.hypot(xx, yy)
    cos = np.divide(yy, r, out=np.zeros_like(r), where=r > 0)
    g = 2.0  # illustrative polarizability factor, field along y
    er = (1 + 2 * g / np.maximum(r, 1e-6) ** 3) * cos
    et = -(1 - g / np.maximum(r, 1e-6) ** 3) * np.sqrt(1 - cos ** 2)
    e4 = (er ** 2 + et ** 2) ** 2
    e4[r < 1] = np.nan
    s.imshow(np.log10(e4), extent=(-1.7, 1.7, -2.1, 2.1), origin="lower", cmap="Blues", vmin=0, vmax=np.log10(625))
    s.add_patch(plt.Circle((0, 0), 1, color="#C9CFD3", lw=0))
    s.text(0, 0, "metal\nparticle", ha="center", va="center", fontsize=7.5)
    arrow(s, (-1.45, -0.45), (-1.45, 0.45), LASER)
    s.text(-1.32, 0.0, "E", va="center", fontsize=8, color=LASER, fontstyle="italic")
    s.text(0, 2.16, "where the field is strong", ha="center", va="bottom", fontsize=7.5, color="#5b646b")
    panel(ax, "a", dx=-0.14, dy=0.98)
    panel(s, "b", dx=0.0, dy=0.98)
    save(fig, "sers-distance")


# 7. Time gating: Raman leaves with the pulse, fluorescence lingers
def fig_time_gate():
    fig = plt.figure(figsize=(W, 2.7))
    a = fig.add_axes([0.09, 0.2, 0.40, 0.68])
    b = fig.add_axes([0.60, 0.2, 0.37, 0.68])
    t = np.linspace(-0.5, 8, 3400)  # ns
    dt = t[1] - t[0]
    sig = 0.1 / 2.355
    pulse = np.exp(-0.5 * (t / sig) ** 2)
    tau = 3.0
    kern = np.where(t >= 0, np.exp(-t / tau), 0.0)
    fl = np.convolve(pulse, kern)[np.argmin(abs(t)):][: t.size] * dt
    fl = fl / fl.max() * 0.35
    a.axvspan(-0.15, 0.15, color=TINT, lw=0)
    a.plot(t, pulse, color=RAMAN)
    a.plot(t, fl, color=FLUO)
    a.set_xlim(-0.5, 8)
    a.set_ylim(0, 1.08)
    a.set_yticks([])
    a.spines["left"].set_visible(False)
    a.set_xticks([0, 2, 4, 6, 8])
    a.set_xlabel("time after the laser pulse (ns)")
    a.set_ylabel("photons arriving")
    a.text(0.3, 0.93, "Raman, with the\n100 ps pulse", color=RAMAN, fontsize=7.5, va="center")
    a.text(3.0, 0.3, "fluorescence, lifetime 3 ns", color=FLUO, fontsize=7.5)
    a.text(0.0, 1.1, "gate", ha="center", fontsize=7.5, color="#5b646b")
    g = np.linspace(0.01, 3, 300)
    for tau_ns in (1, 3, 10):
        y = 1 - np.exp(-g / tau_ns)
        b.plot(g, y, color=FLUO)
        b.text(3.05, y[-1], f"{tau_ns} ns", va="center", fontsize=7.5, color=FLUO)
        print(f"  gate: lifetime {tau_ns} ns, 0.1 ns gate passes {1 - np.exp(-0.1 / tau_ns):.3f}, "
              f"0.3 ns {1 - np.exp(-0.3 / tau_ns):.3f}, 1 ns {1 - np.exp(-1 / tau_ns):.3f}")
    b.text(3.05, 1.04, "lifetime", va="center", fontsize=7.5, color="#5b646b")
    b.set_xlim(0, 3)
    b.set_ylim(0, 1.0)
    b.set_xticks([0, 1, 2, 3])
    b.set_yticks([0, 0.5, 1])
    b.set_xlabel("gate width (ns)")
    b.set_ylabel("fraction of fluorescence let through")
    panel(a, "a", dx=-0.05, dy=1.03)
    panel(b, "b", dx=-0.17, dy=1.03)
    save(fig, "time-gate")


# 8. Coherent Raman: level diagrams and the two line shapes
def fig_coherent():
    fig = plt.figure(figsize=(W, 2.9))
    a = fig.add_axes([0.03, 0.08, 0.50, 0.82])
    b = fig.add_axes([0.63, 0.19, 0.35, 0.66])
    bare(a)
    a.set_xlim(-0.6, 15)
    a.set_ylim(-1.6, 10.6)
    groups = [(0.9, 4.3, "spontaneous"), (5.4, 8.8, "SRS"), (9.9, 14.7, "CARS")]
    for x0, x1, lab in groups:
        a.plot([x0, x1], [0, 0], color=INK, lw=1.0)
        a.plot([x0, x1], [1.5, 1.5], color=INK, lw=0.5)
        a.plot([x0, x1], [8, 8], color=FRAME, lw=0.75, ls=(0, (3, 2)))
        a.text((x0 + x1) / 2, -0.55, lab, ha="center", va="top", fontsize=8)
    a.plot([9.9, 14.7], [9.5, 9.5], color=FRAME, lw=0.75, ls=(0, (3, 2)))
    arrow(a, (1.6, 0), (1.6, 8), LASER)
    arrow(a, (3.2, 8), (3.2, 1.5), RAMAN, ls=(0, (1.5, 1.5)))
    a.text(1.6, 8.3, "laser", ha="center", fontsize=7, color=LASER)
    a.text(3.2, 8.3, "Raman", ha="center", fontsize=7, color=RAMAN)
    arrow(a, (6.5, 0), (6.5, 8), LASER)
    arrow(a, (8.1, 8), (8.1, 1.5), LASER2)
    a.text(6.5, 8.3, "pump", ha="center", fontsize=7, color=LASER)
    a.text(8.1, 8.3, "Stokes", ha="center", fontsize=7, color=LASER2)
    arrow(a, (10.6, 0), (10.6, 8), LASER)
    arrow(a, (11.7, 8), (11.7, 1.5), LASER2)
    arrow(a, (12.8, 1.5), (12.8, 9.5), LASER)
    arrow(a, (13.9, 9.5), (13.9, 0), ANTI)
    a.text(13.9, 9.8, "anti-Stokes", ha="center", fontsize=7, color=ANTI)
    a.text(0.7, 0, r"$\mathit{v}$ = 0", ha="right", va="center", fontsize=7)
    a.text(0.7, 1.5, r"$\mathit{v}$ = 1", ha="right", va="center", fontsize=7)
    panel(a, "a", dx=0.03, dy=0.98)

    d = np.linspace(-60, 60, 1200)  # detuning from the vibration, cm-1
    gam = 5.0  # half width
    chi_r = 1.0 / (-d / gam - 1j)  # resonant part, peak |chi| = 1 at d = 0
    srs = chi_r.imag
    for nr, t in ((0.0, 0.4), (0.5, 0.7), (1.5, 1.0)):
        cars = np.abs(chi_r + nr) ** 2
        cars = (cars - nr ** 2)
        b.plot(d, cars / np.max(np.abs(cars)), color=tone(ANTI, t))
        print(f"  CARS with nonresonant/resonant = {nr}: peak at {d[np.argmax(cars)]:+.1f} cm-1, "
              f"dip at {d[np.argmin(cars)]:+.1f} cm-1")
    b.plot(d, srs / srs.max(), color=RAMAN, lw=1.2)
    b.axhline(0, color=FRAME, lw=0.5)
    b.set_xlim(-60, 60)
    b.set_ylim(-0.75, 1.12)
    b.set_xticks([-50, 0, 50])
    b.set_yticks([0, 1])
    b.set_xlabel("pump minus Stokes, relative to\nthe vibration (cm$^{-1}$)")
    b.set_ylabel("signal above the flat\nbackground (normalized)")
    b.text(9, 0.9, "SRS", color=RAMAN, fontsize=8)
    b.text(-58, 0.62, "CARS, with\nmore and more\nnonresonant\nbackground", color="#1b8fbf", fontsize=7.5, va="center")
    panel(b, "b", dx=-0.2, dy=1.06)
    save(fig, "coherent-raman")


# 9. Imaging: how small a spot, how long a map
def fig_imaging():
    fig = plt.figure(figsize=(W, 2.7))
    a = fig.add_axes([0.09, 0.2, 0.36, 0.68])
    b = fig.add_axes([0.58, 0.2, 0.33, 0.68])
    na = np.linspace(0.2, 1.4, 200)
    for lam, t in ((532, 1.0), (785, 0.6)):
        a.plot(na, 0.61 * lam / na / 1000, color=tone(LASER, t))
        a.text(*((0.52, 1.2) if lam == 785 else (0.24, 0.45)), f"{lam} nm", fontsize=7.5, color=LASER)
        for n in (0.25, 0.9, 1.4):
            print(f"  {lam} nm, NA {n}: 0.61 lambda/NA = {0.61 * lam / n:.0f} nm")
    a.set_xlim(0.2, 1.4)
    a.set_ylim(0, 2.5)
    a.set_xticks([0.2, 0.6, 1.0, 1.4])
    a.set_yticks([0, 1, 2])
    a.set_xlabel("numerical aperture of the objective")
    a.set_ylabel("smallest resolved distance (µm)")
    npx = np.logspace(2, 6, 50)
    for dwell, lab in ((1.0, "1 s per point"), (1e-2, "10 ms"), (1e-6, "1 µs")):
        b.loglog(npx, npx * dwell, color=RAMAN)
        b.text(1.25e6, 1e6 * dwell, lab, va="center", fontsize=7.5, color=RAMAN)
        print(f"  256 x 256 points at {dwell} s: {65536 * dwell:.3g} s = {65536 * dwell / 3600:.3g} h")
    b.set_xlim(100, 1e6)
    b.set_ylim(1e-4, 1e6)
    b.set_xticks([1e2, 1e4, 1e6])
    b.set_yticks([1e-3, 1, 60, 3600, 86400])
    b.set_yticklabels(["1 ms", "1 s", "1 min", "1 h", "1 day"])
    b.minorticks_off()
    b.set_xlabel("points in the map")
    b.set_ylabel("time to record the map")
    panel(a, "a", dx=-0.13, dy=1.03)
    panel(b, "b", dx=-0.2, dy=1.03)
    save(fig, "raman-imaging")


def box(ax, x, y, w, h, label, gate=False):
    ax.add_patch(Rectangle((x, y - h / 2), w, h, facecolor="white" if gate else TINT,
                           edgecolor=INK if gate else "none", linewidth=1.0))
    ax.text(x + w / 2, y, label, ha="center", va="center", fontsize=7.5, linespacing=1.25)


def beam(ax, x0, x1, y, glow=True):
    """Collected light: Raman (blue), with the fluorescence travelling beside it until the gate."""
    arrow(ax, (x0, y), (x1, y), RAMAN)
    if glow:
        arrow(ax, (x0, y - 1.5), (x1, y - 1.5), FLUO)


def fig_gate_setups():
    fig, ax = plt.subplots(figsize=(W, 3.9))
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.99)
    bare(ax)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 78)
    rows = [(64, "a", "Kerr gate: an optical shutter in front of the spectrograph, a few picoseconds"),
            (38, "b", "intensified CCD: a switched image intensifier in front of the camera, about 150 ps"),
            (12, "c", "SPAD array: the detector chip gates itself, well under a nanosecond")]
    for y, letter, title in rows:
        ax.text(0, y + 10.5, letter, fontweight="bold", fontsize=9.5)
        ax.text(3, y + 10.5, title, fontsize=8)
        box(ax, 0, y, 11, 8, "pulsed\nlaser")
        arrow(ax, (11, y), (16, y), LASER)
        box(ax, 16, y, 9, 8, "sample")

    y = 64
    beam(ax, 25, 29, y)
    box(ax, 29, y, 10, 9, "polarizer")
    beam(ax, 39, 41, y)
    box(ax, 41, y, 12, 9, "Kerr\nliquid", gate=True)
    beam(ax, 53, 55, y)
    box(ax, 55, y, 12, 9, "crossed\npolarizer")
    beam(ax, 67, 72, y, glow=False)
    box(ax, 72, y, 13, 9, "spectrograph")
    beam(ax, 85, 89, y, glow=False)
    box(ax, 89, y, 10, 9, "CCD")
    ax.plot([5.5, 5.5, 47], [y - 4, y - 9, y - 9], color=LASER, lw=1.0, ls=(0, (3, 2)))
    arrow(ax, (47, y - 9), (47, y - 4.5), LASER)
    ax.text(27, y - 8.2, "gate pulse, split from the laser", ha="center", va="bottom", fontsize=7.5, color=LASER)

    for y in (38, 12):
        beam(ax, 25, 41, y)
        ax.text(33, y + 1.2, "filter", ha="center", va="bottom", fontsize=7.5)
        box(ax, 41, y, 13, 9, "spectrograph")
        beam(ax, 54, 72, y)

    y = 38
    box(ax, 72, y, 15, 9, "image\nintensifier", gate=True)
    beam(ax, 87, 89, y, glow=False)
    box(ax, 89, y, 10, 9, "CCD")
    y = 12
    box(ax, 72, y, 27, 9, "SPAD array\nwith gate", gate=True)
    for y, x in ((38, 79.5), (12, 85.5)):
        ax.plot([5.5, 5.5, x], [y - 4, y - 9, y - 9], color=INK, lw=0.75, ls=(0, (3, 2)))
        arrow(ax, (x, y - 9), (x, y - 4.5), INK, lw=0.75)
        ax.text(41, y - 8.2, "electronic trigger, with an adjustable delay", ha="center", va="bottom", fontsize=7.5)

    ax.text(63, 39.2, "Raman", color=RAMAN, fontsize=7.5, ha="center", va="bottom")
    ax.text(63, 35.6, "fluorescence", color=FLUO, fontsize=7.5, ha="center", va="top")
    ax.set_ylim(0, 78)
    save(fig, "time-gate-setups")


def fig_mapping():
    fig = plt.figure(figsize=(W, 4.3))
    top = fig.add_axes([0.0, 0.54, 1.0, 0.45])
    bare(top)
    top.set_xlim(0, 100)
    top.set_ylim(0, 30)
    top.set_aspect("equal", adjustable="datalim")
    n, c = 6, 2.6

    def grid(x0, lit):
        for i in range(n):
            for j in range(n):
                top.add_patch(Rectangle((x0 + i * c, 6 + j * c), c, c, facecolor=LASER if lit(i, j) else TINT,
                                        edgecolor="white", linewidth=0.8))

    side = n * c
    xs = (7, 42, 77)
    grid(xs[0], lambda i, j: (i, j) == (2, 3))
    grid(xs[1], lambda i, j: i == 2)
    grid(xs[2], lambda i, j: True)
    arrow(top, (xs[0], 4.2), (xs[0] + side, 4.2), INK, lw=0.75)
    arrow(top, (xs[0] - 1.8, 6 + side), (xs[0] - 1.8, 6), INK, lw=0.75)
    arrow(top, (xs[1], 4.2), (xs[1] + side, 4.2), INK, lw=0.75)
    for x, title, how in zip(xs, ("point mapping", "line scanning", "wide-field imaging"),
                             ("one spectrum at a time;\nstep in x and y", "a row of spectra at once;\nstep in x only",
                              "every pixel at once, one band;\nstep through wavenumber")):
        top.text(x + side / 2, 6 + side + 1.6, title, ha="center", va="bottom", fontsize=8)
        top.text(x + side / 2, 3.2, how, ha="center", va="top", fontsize=7.5)

    # A simulated sample: two round grains of compound A in a matrix of compound B.
    rng = np.random.default_rng(3)
    m = 48
    yy, xx = np.mgrid[0:m, 0:m]
    a_frac = np.zeros((m, m))
    for cx, cy, r in ((15, 30, 9), (33, 14, 6)):
        a_frac = np.maximum(a_frac, np.clip((r - np.hypot(xx - cx, yy - cy)) / 2 + 0.5, 0, 1))
    x = np.linspace(800, 1400, 400)
    sa = lorentz(x, 1000, 14, 1.0) + lorentz(x, 1220, 20, 0.35)
    sb = lorentz(x, 1095, 24, 0.7) + lorentz(x, 1310, 18, 0.5)

    b = fig.add_axes([0.07, 0.09, 0.46, 0.34])
    for frac, off, col, lab in ((1.0, 1.25, RAMAN, "point 1, compound A"), (0.0, 0.0, INK, "point 2, compound B")):
        y = frac * sa + (1 - frac) * sb + off + rng.normal(0, 0.025, x.size)
        b.plot(x, y, color=col, lw=0.9)
        b.text(1395, off + 0.62, lab, ha="right", fontsize=7.5, color=col)
    b.axvspan(985, 1015, color=tone(RAMAN, 0.18), lw=0, zorder=0)
    b.text(978, 2.38, "band\nmapped", ha="right", va="top", fontsize=7.5, color=RAMAN)
    b.set_xlim(800, 1400)
    b.set_ylim(-0.15, 2.45)
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_ylabel("intensity")
    b.set_xticks([800, 1000, 1200, 1400])
    b.set_xlabel("Raman shift (cm$^{-1}$)")

    d = fig.add_axes([0.595, 0.05, 0.26, 0.40])
    noisy = a_frac + rng.normal(0, 0.04, a_frac.shape)
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("raman", ["#F4F6F8", RAMAN])
    d.imshow(noisy, cmap=cmap, vmin=0, vmax=1, origin="lower", interpolation="nearest")
    bare(d)
    for px, py, lab in ((15, 30, "1"), (36, 36, "2")):
        d.plot(px, py, "o", ms=11, mfc="white", mec=INK, mew=0.75)
        d.text(px, py, lab, ha="center", va="center_baseline", fontsize=7)
    d.text(49.5, 24, "height of the\n1000 cm$^{-1}$\nband at\neach point", va="center", fontsize=7.5)

    fig.text(0.005, 0.985, "a", fontweight="bold", fontsize=9.5, va="top")
    fig.text(0.005, 0.47, "b", fontweight="bold", fontsize=9.5, va="top")
    fig.text(0.575, 0.47, "c", fontweight="bold", fontsize=9.5, va="top")
    save(fig, "raman-mapping")


def fig_mapping_measured():
    """A real SERDS map of a rock: photo, four component maps and their recovered signatures."""
    folder = Path(__file__).resolve().parent / "data" / "serds-ca-rock-map"
    prof = json.loads((folder / "profiles.json").read_text())["components"]
    # Colours follow the published maps, so each line matches its map.
    parts = (("calcite", "calcite", "#1E9E5A"), ("brucite", "brucite", "#D9483B"),
             ("ldh", "layered double\nhydroxide (tentative)", "#0F8F8F"), ("serpentine", "serpentine group", "#7A5BC9"))
    fig = plt.figure(figsize=(W, 5.4))
    names = ["hsi_large_rock_photo"] + [f"soft_{k}_map" for k, _, _ in parts]
    titles = ["photograph"] + [lab for _, lab, _ in parts]
    colors = [INK] + [c for _, _, c in parts]
    for i, (n, title, col) in enumerate(zip(names, titles, colors)):
        ax = fig.add_axes([0.005 + i * 0.199, 0.615, 0.192, 0.32])
        ax.imshow(plt.imread(folder / f"{n}.webp"))
        bare(ax)
        ax.set_title(title, fontsize=7.5, color=col, pad=3)
    b = fig.add_axes([0.04, 0.085, 0.76, 0.46])
    for k, (key, lab, col) in enumerate(parts):
        x, y = np.array(prof[key]["shift"]), np.array(prof[key]["intensity"])
        off = (len(parts) - 1 - k) * 1.5
        b.axhline(off, color=FRAME, lw=0.4, zorder=0)
        b.plot(x, y / np.abs(y).max() * 0.68 + off, color=col, lw=0.9)
        b.text(1312, off, lab, va="center", fontsize=7.5, color=col, clip_on=False)
    b.set_xlim(250, 1300)
    b.set_ylim(-0.85, 5.35)
    b.set_yticks([])
    b.spines["left"].set_visible(False)
    b.set_ylabel("SERDS signature")
    b.set_xlabel("Raman shift (cm$^{-1}$)")
    fig.text(0.005, 0.99, "a", fontweight="bold", fontsize=9.5, va="top")
    fig.text(0.005, 0.575, "b", fontweight="bold", fontsize=9.5, va="top")
    save(fig, "raman-mapping-measured")


def fig_serds_samples():
    """Four real samples: the conventional spectrum and the SERDS difference."""
    d = json.loads((Path(__file__).resolve().parent / "data" / "serds-ca-samples.json").read_text())["samples"]
    order = ("orange", "oak", "pulp", "wine")
    fig, axes = plt.subplots(len(order), 2, figsize=(W, 5.6))
    fig.subplots_adjust(left=0.035, right=0.99, top=0.945, bottom=0.075, hspace=0.42, wspace=0.08)
    for row, key in zip(axes, order):
        for ax, kind, col in zip(row, ("conventional", "serds"), (FLUO, RAMAN)):
            x, y = np.array(d[key][kind]["shift"]), np.array(d[key][kind]["intensity"])
            if kind == "serds":
                ax.axhline(0, color=FRAME, lw=0.4, zorder=0)
            ax.plot(x, y, color=col, lw=0.8)
            full = d[key]["conventional"]["shift"]
            ax.set_xlim(full[0], full[-1])
            ax.set_yticks([])
            ax.spines["left"].set_visible(False)
            ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5, steps=[1, 2, 5, 10]))
            ax.tick_params(labelsize=7.5)
        row[0].set_title(d[key]["name"], loc="left", fontsize=8, pad=2)
    axes[0, 0].text(0.99, 1.06, "conventional", transform=axes[0, 0].transAxes, ha="right", color=FLUO, fontsize=8)
    axes[0, 1].text(0.99, 1.06, "SERDS difference", transform=axes[0, 1].transAxes, ha="right", color=RAMAN, fontsize=8)
    for ax in axes[-1]:
        ax.set_xlabel("Raman shift (cm$^{-1}$)")
    save(fig, "serds-samples")


if __name__ == "__main__":
    for f in (fig_spectrum_map, fig_raman_effect, fig_modulation, fig_instrument, fig_fluorescence_measured, fig_shot_noise, fig_serds_measured, fig_serds, fig_sers_distance,
              fig_time_gate, fig_gate_setups, fig_coherent, fig_mapping, fig_imaging, fig_mapping_measured, fig_serds_samples):
        f()
