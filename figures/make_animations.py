"""Animated schematics for part 2 of the series. Plain SVG with CSS animation, no scripts.

    python figures/make_animations.py

Motion amplitudes are exaggerated. In the carbon dioxide figure the three
speeds are in the ratio of the real vibrational frequencies. Readers who ask
their system for reduced motion see a still frame.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "public" / "images" / "writing"
OUT.mkdir(parents=True, exist_ok=True)

INK, SOFT, FRAME = "#1c2114", "#5b646b", "#8A949C"
LASER, RAMAN, IR, CLOUD = "#009988", "#0077BB", "#EE7733", "#BFE3F3"
N = 24  # keyframes per period


def keyframes(name, fn, n=N):
    """CSS keyframes following fn(phase), phase running over one period."""
    rows = "".join(f"{100 * i / n:.3f}%{{transform:{fn(math.sin(2 * math.pi * i / n), i / n)}}}" for i in range(n + 1))
    return f"@keyframes {name}{{{rows}}}"


def anim(cls, name, fn, period, still=0.25, n=N):
    """A class that runs the keyframes, with a still frame at the phase `still`."""
    frozen = fn(math.sin(2 * math.pi * still), still)
    return f".{cls}{{transform:{frozen};animation:{name} {period}s linear infinite}}" + keyframes(name, fn, n)


def text(x, y, s, size=12, fill=INK, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def atom(x, y, r, label, cls=""):
    g = (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>'
         f'<text x="{x}" y="{y + 4}" font-size="12" fill="#fff" text-anchor="middle">{label}</text>')
    return f'<g class="{cls}">{g}</g>' if cls else g


def svg(name, w, h, css, body, label):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="Arial, Helvetica, sans-serif" role="img" aria-label="{label}">'
           f'<style>{css}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>'
           f'<defs><marker id="tip" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="7" markerHeight="7" '
           f'orient="auto-start-reverse"><path d="M0 0L8 4L0 8Z" fill="context-stroke"/></marker></defs>{body}</svg>')
    (OUT / f"{name}.svg").write_text(doc)
    print(f"wrote {name}.svg")


def polarity():
    """Two motions in panel b: nuclei vibrate slowly, electrons follow the light quickly."""
    T, cycles, n = 4.8, 8, 192  # one vibration lasts T; the light completes `cycles` swings in it
    css, body = "", ""
    # a: a permanent dipole, nothing moves
    body += text(14, 22, "a", 14, anchor="start", extra='font-weight="bold"')
    body += text(100, 22, "polarity", 13, extra='font-weight="bold"')
    body += text(100, 40, "uneven charge, with no light", 11, SOFT)
    body += f'<ellipse cx="112" cy="140" rx="66" ry="46" fill="{CLOUD}"/>'
    body += f'<line x1="68" y1="140" x2="118" y2="140" stroke="{INK}" stroke-width="3"/>'
    body += atom(68, 140, 11, "H") + atom(118, 140, 24, "Cl")
    body += text(48, 117, "δ+", 14) + text(178, 117, "δ−", 14)
    body += f'<line x1="140" y1="205" x2="60" y2="205" stroke="{INK}" stroke-width="2" marker-end="url(#tip)"/>'
    body += text(100, 225, "permanent dipole moment, μ", 11)
    body += f'<line x1="204" y1="14" x2="204" y2="392" stroke="{FRAME}" stroke-width="0.8"/>'
    # b
    body += text(218, 22, "b", 14, anchor="start", extra='font-weight="bold"')
    body += text(436, 22, "polarizability, while the molecule vibrates", 13, extra='font-weight="bold"')
    body += text(436, 40, "nuclei vibrate slowly; electrons follow the light quickly", 11, SOFT)

    def light(p):
        return math.cos(2 * math.pi * cycles * p)

    css += anim("field", "field", lambda s, p: f"scaleY({light(p):.3f})", T, n=n)
    body += (f'<g transform="translate(240,140)"><g class="field"><line x1="0" y1="40" x2="0" y2="-40" stroke="{LASER}" '
             f'stroke-width="3" marker-end="url(#tip)"/></g></g>')
    body += text(240, 205, "field of", 11, LASER) + text(240, 219, "the light, E", 11, LASER)

    # key, centre, electron swing (alpha), change of alpha over a vibration, bond half-length,
    # bond stretch, atom radius, cloud half-axes, labels
    mols = (
        ("s", 338, 6, 0.15, 15, 3, 8, 34, 24, "N", "small, tightly held (N₂)", "small α, changes a little"),
        ("l", 546, 20, 0.40, 30, 8, 19, 70, 46, "I", "large, loosely held (I₂)", "large α, changes a lot"),
    )
    for k, cx, a0, depth, half, stretch, r, rx, ry, sym, title, sub_ in mols:
        def alpha(s, a0=a0, depth=depth):
            return a0 * (1 + depth * s)

        # electrons: the cloud grows with the bond (outer group) and swings against the field (inner group)
        css += anim(k + "g", k + "g", lambda s, p, st=stretch, h=half, d=depth:
                    f"scale({1 + st / h * s * 0.8:.3f},{1 + d * s * 0.4:.3f})", T, n=n)
        css += anim(k + "e", k + "e", lambda s, p, al=alpha: f"translateY({al(s) * light(p):.2f}px)", T, n=n)
        body += (f'<g class="{k}e"><g transform="translate({cx},140)"><g class="{k}g">'
                 f'<ellipse rx="{rx}" ry="{ry}" fill="{CLOUD}"/></g></g></g>')
        # nuclei: slow vibration only
        css += anim(k + "L", k + "L", lambda s, p, st=stretch: f"translateX({-st * s:.2f}px)", T, n=n)
        css += anim(k + "R", k + "R", lambda s, p, st=stretch: f"translateX({st * s:.2f}px)", T, n=n)
        css += anim(k + "b", k + "b", lambda s, p, st=stretch, h=half: f"scaleX({1 + st / h * s:.3f})", T, n=n)
        body += (f'<g transform="translate({cx},140)"><g class="{k}b"><line x1="{-half}" y1="0" x2="{half}" y2="0" '
                 f'stroke="{INK}" stroke-width="3"/></g></g>')
        body += atom(cx - half, 140, r, sym if r > 10 else "", k + "L") + atom(cx + half, 140, r, sym if r > 10 else "", k + "R")
        body += text(cx, 240, title, 12) + text(cx, 256, sub_, 12)
        # the induced dipole against time, same vertical scale for both molecules
        x0, y0, w = cx - 88, 322, 176
        m = 240
        pts = " ".join(f"{x0 + w * j / m:.1f},{y0 - 1.5 * alpha(math.sin(2 * math.pi * j / m)) * light(j / m):.1f}"
                       for j in range(m + 1))
        for sign in (1, -1):
            env = " ".join(f"{x0 + w * j / 60:.1f},{y0 - sign * 1.5 * alpha(math.sin(2 * math.pi * j / 60)):.1f}"
                           for j in range(61))
            body += f'<polyline points="{env}" fill="none" stroke="{FRAME}" stroke-width="0.8" stroke-dasharray="3 3"/>'
        body += f'<polyline points="{pts}" fill="none" stroke="{RAMAN}" stroke-width="1.4"/>'
        css += anim(k + "d", k + "d", lambda s, p, al=alpha, x0=x0, w=w, y0=y0:
                    f"translate({x0 + w * p:.2f}px,{y0 - 1.5 * al(s) * light(p):.2f}px)", T, n=n)
        body += f'<circle class="{k}d" r="4.5" fill="{INK}"/>'
    body += text(436, 386, "induced dipole αE over one vibration (blue); its swing follows the bond length (dashed)", 11, RAMAN)
    svg("polarity-polarizability", 660, 398, css, body,
        "Left: hydrogen chloride has a permanent dipole. Right: nitrogen and iodine molecules vibrate while their "
        "electron clouds swing quickly in the field of light. The large iodine cloud swings much farther, and its "
        "swing changes much more as the bond stretches.")


def co2():
    base = 4.0  # seconds for the 667 cm-1 bend
    rows = [
        ("s", "symmetric stretch", 1388, "Raman active", RAMAN, "flat", "wave"),
        ("b", "bend", 667, "infrared active", IR, "wave", "flat"),
        ("a", "antisymmetric stretch", 2349, "infrared active", IR, "wave", "flat"),
    ]
    css, body = "", ""
    body += text(110, 22, "motion (exaggerated)", 11, SOFT)
    body += text(330, 22, "dipole moment, μ", 12) + text(478, 22, "polarizability, α", 12)
    for i, (k, name, wn, verdict, col, mu, al) in enumerate(rows):
        y = 85 + 110 * i
        T = round(base * 667 / wn, 3)
        if i:
            body += f'<line x1="14" y1="{y - 56}" x2="646" y2="{y - 56}" stroke="{FRAME}" stroke-width="0.6"/>'
        # displacements keep the centre of mass still (O = 16, C = 12)
        left = {"s": lambda s: (-11 * s, 0), "b": lambda s: (0, 6 * s), "a": lambda s: (6 * s, 0)}[k]
        right = {"s": lambda s: (11 * s, 0), "b": lambda s: (0, 6 * s), "a": lambda s: (6 * s, 0)}[k]
        mid = {"s": lambda s: (0, 0), "b": lambda s: (0, -16 * s), "a": lambda s: (-16 * s, 0)}[k]
        for part, fn in (("l", left), ("m", mid), ("r", right)):
            css += anim(k + part, k + part, lambda s, p, f=fn: "translate({:.2f}px,{:.2f}px)".format(*f(s)), T)
        cloud = {"s": lambda s, p: f"scale({1 + 0.16 * s:.3f},{1 + 0.10 * s:.3f})",
                 "b": lambda s, p: "scale(1,1)", "a": lambda s, p: "scale(1,1)"}[k]
        css += anim(k + "c", k + "c", cloud, T)
        body += f'<g transform="translate(110,{y})"><g class="{k}c"><ellipse rx="80" ry="30" fill="{CLOUD}"/></g></g>'
        body += atom(56, y, 15, "O", k + "l") + atom(110, y, 13, "C", k + "m") + atom(164, y, 15, "O", k + "r")
        body += text(110, y + 45, f"{name}, {wn} cm⁻¹", 12)
        for x0, kind, c in ((272, mu, IR), (420, al, RAMAN)):
            body += f'<line x1="{x0}" y1="{y}" x2="{x0 + 116}" y2="{y}" stroke="{FRAME}" stroke-width="0.6" stroke-dasharray="3 3"/>'
            amp = 26 if kind == "wave" else 0
            pts = " ".join(f"{x0 + 116 * j / 60:.1f},{y - amp * math.sin(2 * math.pi * j / 60):.1f}" for j in range(61))
            body += f'<polyline points="{pts}" fill="none" stroke="{c if amp else FRAME}" stroke-width="2"/>'
            cls = f"{k}{x0}"
            css += anim(cls, cls, lambda s, p, x=x0, a=amp, y=y: f"translate({x + 116 * p:.2f}px,{y - a * s:.2f}px)", T)
            body += f'<circle class="{cls}" r="5" fill="{INK}"/>'
            body += text(x0 + 58, y + 45, "changes" if amp else "no change", 11, c if amp else SOFT)
        body += text(600, y + 4, verdict.split()[0], 14, col, extra='font-weight="bold"')
        body += text(600, y + 20, "active", 11, col)
    body += text(330, 374, "each trace covers one full vibration; the three speeds are to scale with one another", 11, SOFT)
    svg("co2-vibrations", 660, 386, css, body,
        "Three animated vibrations of carbon dioxide. The symmetric stretch changes the polarizability but not the "
        "dipole moment. The bend and the antisymmetric stretch change the dipole moment but not, to first order, the "
        "polarizability.")


if __name__ == "__main__":
    polarity()
    co2()
