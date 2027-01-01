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


def keyframes(name, fn):
    """CSS keyframes following fn(phase), phase running over one period."""
    rows = "".join(f"{100 * i / N:.2f}%{{transform:{fn(math.sin(2 * math.pi * i / N), i / N)}}}" for i in range(N + 1))
    return f"@keyframes {name}{{{rows}}}"


def anim(cls, name, fn, period, still=0.25):
    """A class that runs the keyframes, with a still frame at the phase `still`."""
    frozen = fn(math.sin(2 * math.pi * still), still)
    return f".{cls}{{transform:{frozen};animation:{name} {period}s linear infinite}}" + keyframes(name, fn)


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
    T = 2.4
    css, body = "", ""
    # left: a permanent dipole, nothing moves
    body += text(20, 22, "a", 14, anchor="start", extra='font-weight="bold"')
    body += text(110, 22, "polarity", 13, extra='font-weight="bold"')
    body += text(110, 40, "uneven charge, with no field", 11, SOFT)
    body += f'<ellipse cx="122" cy="135" rx="66" ry="46" fill="{CLOUD}"/>'
    body += f'<line x1="78" y1="135" x2="128" y2="135" stroke="{INK}" stroke-width="3"/>'
    body += atom(78, 135, 11, "H") + atom(128, 135, 24, "Cl")
    body += text(58, 112, "δ+", 14) + text(188, 112, "δ−", 14)
    body += f'<line x1="150" y1="200" x2="70" y2="200" stroke="{INK}" stroke-width="2" marker-end="url(#tip)"/>'
    body += text(110, 220, "permanent dipole moment, μ", 11)
    body += f'<line x1="228" y1="14" x2="228" y2="262" stroke="{FRAME}" stroke-width="0.8"/>'
    # right: induced dipoles in a field
    body += text(244, 22, "b", 14, anchor="start", extra='font-weight="bold"')
    body += text(450, 22, "polarizability", 13, extra='font-weight="bold"')
    body += text(450, 40, "how far the field of light can push the electrons", 11, SOFT)
    # the field arrow: up at phase 0.25
    css += anim("field", "field", lambda s, p: f"scaleY({s:.3f})", T)
    body += (f'<g transform="translate(290,135)"><g class="field"><line x1="0" y1="42" x2="0" y2="-42" stroke="{LASER}" '
             f'stroke-width="3" marker-end="url(#tip)"/></g></g>')
    body += text(290, 200, "field of", 11, LASER) + text(290, 214, "the light, E", 11, LASER)
    for cx, amp, cls, title, sub in ((405, 7, "small", "held tightly", "small α"), (550, 22, "large", "held loosely", "large α")):
        # electrons are negative, so the cloud moves against the field
        css += anim(cls, cls, lambda s, p, a=amp: f"translateY({a * s:.2f}px)", T)
        css += anim(cls + "i", cls + "i", lambda s, p, a=amp: f"scaleY({s * a / 22:.3f})", T)
        body += f'<g class="{cls}"><ellipse cx="{cx}" cy="135" rx="52" ry="40" fill="{CLOUD}" opacity="0.9"/></g>'
        body += f'<line x1="{cx - 17}" y1="135" x2="{cx + 17}" y2="135" stroke="{INK}" stroke-width="3"/>'
        body += atom(cx - 20, 135, 11, "") + atom(cx + 20, 135, 11, "")
        body += (f'<g transform="translate({cx + 62},135)"><g class="{cls}i"><line x1="0" y1="-26" x2="0" y2="26" stroke="{RAMAN}" '
                 f'stroke-width="3" marker-start="url(#tip)"/></g></g>')
        body += text(cx, 214, title, 12) + text(cx, 232, sub, 12)
    body += text(450, 258, "blue arrow: the induced dipole, αE, which flips with the field and radiates light", 11, RAMAN)
    svg("polarity-polarizability", 660, 270, css, body,
        "Left: hydrogen chloride has a permanent dipole. Right: an oscillating field pushes electron clouds back and "
        "forth, a little for a tightly held cloud and far for a loosely held one.")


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
