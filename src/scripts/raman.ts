// An upright backscatter Raman microscope, seen from the side, with 532 nm excitation.
//
// What is real: thin-lens tracing of the collected light, the slit clipping it, the
// grating equation for 2400 lines/mm at 45 degrees, and wavelengths computed from
// Raman shift. The spectrum is drawn pixel by pixel under the detector that records it. Polystyrene and acetaminophen use the ASTM E1840 peak positions and
// relative intensities (tabulated at chem.ualberta.ca/~mccreery/ramanmaterials.html).
// Wood pulp uses the band positions for pulp cellulose nanofibrils in table 18.1 of Agarwal
// (research.fs.usda.gov/treesearch/54403), with heights set from its very strong to weak ratings.
// Milk uses main fat, protein and lactose band positions from the literature, with
// heights chosen by eye. The noise is simulated and averages down as scans add up.
import { CREAM, fit, loop, rem, rgb, still } from "./light";

const root = document.querySelector<HTMLElement>("[data-raman]");
if (root) start(root);

type Peak = [shift: number, height: number];
interface Sample { name: string; tint: string; peaks: Peak[]; glow: number }

function start(root: HTMLElement) {
  const pin = root.querySelector<HTMLElement>(".beam-pin")!;
  const bench = root.querySelector<HTMLElement>(".bench")!;
  const canvas = bench.querySelector("canvas")!;
  const ctx = canvas.getContext("2d")!;
  const side = bench.querySelector<HTMLElement>(".topic-side")!;
  const topics = [...bench.querySelectorAll<HTMLElement>(".topics > li")];
  const picks = [...bench.querySelectorAll<HTMLElement>(".picks button")];
  const hint = bench.querySelector<HTMLElement>("[data-hint]")!;
  const header = document.querySelector<HTMLElement>(".site-header");
  if (still.matches) hint.textContent = "Pick a project, or point at the optics to try them. Illustration at 532 nm.";
  const resting = hint.textContent!;

  const SAMPLES: Sample[] = [
    { name: "Polystyrene", tint: "#dfe6ee", glow: 0.02, peaks: [[620.9, 16], [795.8, 10], [1001.4, 100], [1031.8, 27], [1155.3, 13], [1450.5, 8], [1583.1, 12], [1602.3, 28], [2852.4, 9], [2904.5, 13], [3054.3, 32]] },
    { name: "Acetaminophen", tint: "#ffffff", glow: 0.04, peaks: [[213.3, 17], [329.2, 11], [390.9, 25], [465.1, 11], [504, 11], [651.6, 33], [710.8, 17], [797.2, 45], [834.5, 14], [857.9, 82], [968.7, 12], [1105.5, 7], [1168.5, 70], [1236.8, 75], [1278.5, 42], [1323.9, 100], [1371.5, 38], [1515.1, 9], [1561.5, 37], [1648.4, 73], [2931.1, 29], [3064.6, 26], [3102.4, 20], [3326.6, 7]] },
    { name: "Wood pulp", tint: "#d9c39a", glow: 0.3, peaks: [[352, 10], [380, 60], [436, 32], [460, 30], [520, 18], [898, 40], [997, 14], [1095, 100], [1120, 70], [1148, 24], [1294, 10], [1340, 24], [1379, 60], [1467, 40], [2894, 100]] },
    { name: "Milk", tint: "#fbf6e4", glow: 1.7, peaks: [[1005, 22], [1065, 26], [1085, 28], [1125, 30], [1301, 42], [1440, 70], [1655, 46], [1745, 18], [2850, 100], [2885, 86]] },
  ];

  const LASER = 532, LOW = 200, HIGH = 3400, N = 420;
  const nm = (shift: number) => 1 / (1 / LASER - shift / 1e7);
  const css = (c: number[], a: number) => `rgba(${c.map(Math.round).join(",")},${a.toFixed(3)})`;
  const GREEN = rgb(LASER);
  // Broad fluorescence, peaking in the middle of the range.
  const hump = (shift: number) => Math.exp(-(((shift - 1500) / 1500) ** 2));
  // The mixed colour of everything a sample scatters.
  const blend = SAMPLES.map((s) => {
    const sum = [0, 0, 0];
    let total = 0;
    s.peaks.forEach(([p, a]) => { rgb(nm(p)).forEach((v, k) => { sum[k] += v * a; }); total += a; });
    return sum.map((v) => v / total);
  });

  // Positions, in units of a 1236 by 540 drawing. Light leaves the sample upwards along
  // x = MX, turns left at the fold mirror and follows y = AXIS to the grating at GX.
  const W = 1236, H = 540, AXIS = 64, MX = 1060, GX = 600;
  const Y = { sample: 400, objective: 340, dichroic: 262, filter: 180 };
  const X = { focus: 960, slit: 898, collimator: 836, dump: 500 };
  const F = { objective: 60, focus: 62, collimator: 62, camera: 190 };
  const CAMERA = 122, CCD = CAMERA + F.camera, PITCH = 48, NA = 0.25;
  const LINES = 2400e-6; // rulings per nanometre

  // The grating equation, both ways: wavelength to place on the detector, and back.
  const landing = (wave: number) => Math.tan(Math.asin(Math.min(0.99, LINES * wave - Math.SQRT1_2)) - Math.PI / 4);
  const ends = [landing(nm(LOW)), landing(nm(HIGH))];
  const across = (shift: number) => (landing(nm(shift)) - ends[0]) / (ends[1] - ends[0]);
  const PIXELS = Float32Array.from({ length: N }, (_, i) => {
    const beta = Math.PI / 4 + Math.atan(ends[0] + ((ends[1] - ends[0]) * i) / (N - 1));
    return 1e7 / LASER - (1e7 * LINES) / (Math.sin(beta) + Math.SQRT1_2);
  });
  const shiftAt = (i: number) => PIXELS[i];
  const chip = [GX + ends[0] * F.camera, GX + ends[1] * F.camera];

  let w = 0, h = 0, dpr = 1, small = false;
  let scale = 1, ox = 0, oy = 0, em = 1;
  let plot = { x: 0, y: 0, w: 0, h: 0 };

  // Visitor state. "part" is the optic being touched, "pick" the sample wanted.
  const ease = (t: number) => { const c = Math.max(0, Math.min(1, t)); return c * c * (3 - 2 * c); };
  let scrolled = 0, current = 0, part = "", near = false;
  const goal = { stage: 0, defocus: 0, filter: 0, gap: 4 };
  const now = { ...goal };
  let scans = 0;
  const mean = new Float32Array(N);
  const spare = { v: 0, has: false };
  const gauss = () => {
    if (spare.has) { spare.has = false; return spare.v; }
    const r = Math.sqrt(-2 * Math.log(1 - Math.random())), a = 2 * Math.PI * Math.random();
    spare.v = r * Math.sin(a); spare.has = true;
    return r * Math.cos(a);
  };

  // ---- Light ----
  interface Ray { v: number; m: number }
  const go = (r: Ray, d: number): Ray => ({ v: r.v + r.m * d, m: r.m });
  const lens = (r: Ray, f: number): Ray => ({ v: r.v, m: r.m - r.v / f });
  // Where a ray sits on the page: "along" is the distance travelled from the sample, "v"
  // its offset from the axis.
  const TURN = Y.sample - AXIS;
  const at = (along: number, v: number): [number, number] => (along <= TURN ? [MX + v, Y.sample - along] : [MX - along + TURN, AXIS + v]);
  // One collected ray from the sample to the slit, as a list of points.
  const collect = (k: number) => {
    const lift = F.objective + now.defocus, toFocus = TURN + MX - X.focus;
    let r = go({ v: 0, m: k * NA }, lift);
    const points: [number, number][] = [at(0, 0), at(lift, r.v)];
    r = lens(r, F.objective);
    const turn = go(r, TURN - lift).v;
    points.push([MX + turn, AXIS + turn]);
    r = go(r, toFocus - lift); points.push(at(toFocus, r.v));
    r = go(lens(r, F.focus), X.focus - X.slit); points.push([X.slit, AXIS + r.v]);
    return { points, r, through: Math.abs(r.v) <= now.gap / 2 + 0.05 };
  };
  // Share of the collected light that passes the slit, times how well the laser is focused.
  const throughput = () => {
    let pass = 0;
    for (let i = -20; i <= 20; i++) if (collect(i / 20).through) pass++;
    return (pass / 41) / (1 + (now.defocus / 9) ** 2);
  };
  // Where a wavelength leaves the grating, crosses the camera lens and lands.
  const disperse = (v: number, wave: number) => {
    const slope = landing(wave), x = GX + v, y = AXIS + v;
    return { x, y, lx: x + slope * (CAMERA - y), end: GX + slope * F.camera };
  };

  // ---- Spectrum ----
  // How much of the light comes from each sample. Between two, one fades into the next.
  const lit = () => {
    const i = Math.min(SAMPLES.length - 1, Math.floor(now.stage)), t = ease((now.stage - i - 0.3) / 0.4);
    return t > 0 && i + 1 < SAMPLES.length ? [{ i, share: 1 - t }, { i: i + 1, share: t }] : [{ i, share: 1 }];
  };
  const truth = (shift: number, s: Sample, width: number) => {
    let sum = 0;
    for (const [p, a] of s.peaks) { const d = (shift - p) / width; if (Math.abs(d) < 30) sum += a / (1 + d * d); }
    return sum / 100;
  };
  const record = (times: number) => {
    const width = 7 + (now.gap - 4) * 2.4;
    const light = throughput() * (1 + (now.gap - 4) * 0.025);
    const clean = new Float32Array(N);
    for (const { i: k, share } of lit()) {
      const s = SAMPLES[k];
      for (let i = 0; i < N; i++) clean[i] += (share * light * (truth(shiftAt(i), s, width) + s.glow * hump(shiftAt(i)))) / (1.12 + s.glow);
    }
    for (let n = 0; n < times; n++) {
      scans++;
      const share = Math.max(1 / scans, 1 / 90);
      for (let i = 0; i < N; i++) {
        const shift = shiftAt(i);
        let counts = clean[i];
        counts += now.filter * (5 * Math.exp(-shift / 230) + 0.22);
        counts += gauss() * (0.03 + 0.17 * Math.sqrt(counts));
        mean[i] += (counts - mean[i]) * share;
      }
    }
  };

  // ---- Drawing ----
  const path = (points: [number, number][]) => {
    ctx.beginPath();
    points.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
  };
  const lensShape = (x: number, y: number, r: number, bulge: number, turned = false) => {
    ctx.save();
    ctx.translate(x, y);
    if (turned) ctx.rotate(Math.PI / 2);
    ctx.beginPath();
    ctx.moveTo(0, -r);
    ctx.quadraticCurveTo(bulge * 2, 0, 0, r);
    ctx.quadraticCurveTo(-bulge * 2, 0, 0, -r);
    ctx.fillStyle = "rgba(241,244,230,.16)";
    ctx.fill();
    ctx.stroke();
    ctx.restore();
  };

  const optics = () => {
    const lights = lit(), mix = [0, 1, 2].map((k) => lights.reduce((sum, { i, share }) => sum + blend[i][k] * share, 0));
    ctx.lineJoin = "round";
    ctx.lineCap = "round";

    // Flat stage: samples lie on a plate that slides along a rail.
    const left = MX - PITCH / 2 - now.stage * PITCH;
    ctx.fillStyle = "#2a3216";
    ctx.fillRect(MX - PITCH * 3.5 - 14, Y.sample + 24, PITCH * 7 + 28, 8);
    ctx.fillStyle = "#c9d1b4";
    ctx.beginPath(); ctx.roundRect(left - 6, Y.sample + 10, PITCH * SAMPLES.length + 12, 14, 3); ctx.fill();
    SAMPLES.forEach((each, i) => {
      ctx.fillStyle = each.tint;
      ctx.beginPath(); ctx.roundRect(left + PITCH * i + 7, Y.sample, PITCH - 14, 11, 3); ctx.fill();
    });

    ctx.globalCompositeOperation = "lighter";
    const lensY = Y.objective - now.defocus;

    // Laser: in from the right through the cleanup filter, down off the dichroic,
    // focused by the objective.
    const beam = 8;
    ctx.fillStyle = css(GREEN, 0.75);
    path([[1152, Y.dichroic - beam], [MX + beam, Y.dichroic - beam], [MX - beam, Y.dichroic + beam], [1152, Y.dichroic + beam]]);
    ctx.fill();
    path([[MX + beam, Y.dichroic - beam], [MX + beam, lensY], [MX - beam, lensY], [MX - beam, Y.dichroic + beam]]);
    ctx.fill();
    const spot = beam * (1 - (Y.sample - lensY) / F.objective);
    path([[MX - beam, lensY], [MX - spot, Y.sample], [MX + spot, Y.sample], [MX + beam, lensY]]);
    ctx.fill();
    const flare = ctx.createRadialGradient(MX, Y.sample, 0, MX, Y.sample, 26);
    flare.addColorStop(0, css(GREEN, 0.95));
    flare.addColorStop(0.25, css(mix, 0.5));
    flare.addColorStop(1, css(mix, 0));
    ctx.fillStyle = flare;
    ctx.fillRect(MX - 26, Y.sample - 26, 52, 52);

    // Collected light: Raman passes the dichroic. A trace of laser light leaks through
    // it and stops at the edge filter, unless someone has pulled the filter out.
    const l = collect(-1).points, r = collect(1).points;
    path([l[0], l[1], [l[2][0], r[2][1]], r[3], r[4], l[4], l[3], l[2], r[2], r[1]]);
    ctx.fillStyle = css(mix, 0.34);
    ctx.fill();
    ctx.lineWidth = 1;
    ctx.strokeStyle = css(mix, 0.6);
    [-1, -0.67, -0.33, 0, 0.33, 0.67, 1].forEach((k) => { path(collect(k).points); ctx.stroke(); });
    const out = now.filter > 0.5;
    ctx.fillStyle = css(GREEN, 0.16 + now.filter * 0.4);
    if (!out) ctx.fillRect(MX - 15, Y.filter, 30, Y.dichroic - Y.filter - 8);
    else {
      path([[MX - 15, Y.dichroic - 8], [MX - 15, AXIS + 15], [X.focus, AXIS + 15], [X.slit, AXIS], [X.focus, AXIS - 15], [MX - 15, AXIS - 15], [MX + 15, AXIS + 15], [MX + 15, Y.dichroic - 8]]);
      ctx.fill();
    }

    // Past the slit: collimated again, then sorted by the grating.
    const open = Array.from({ length: 41 }, (_, i) => collect((i - 20) / 20)).filter((r) => r.through);
    if (open.length) {
      const edges = [open[0], open[open.length - 1]].map(({ r }) => {
        const c = go(r, X.slit - X.collimator);
        return { slit: r.v, c: c.v, g: go(lens(c, F.collimator), X.collimator - GX).v };
      });
      const strength = Math.min(1, throughput() * 1.4);
      const [a, b] = edges;
      const inside = (colour: string) => {
        path([[X.slit, AXIS + a.slit], [X.collimator, AXIS + a.c], [GX + a.g, AXIS + a.g], [GX + b.g, AXIS + b.g], [X.collimator, AXIS + b.c], [X.slit, AXIS + b.slit]]);
        ctx.fillStyle = colour;
        ctx.fill();
      };
      inside(css(mix, 0.12 + 0.4 * strength));
      if (out) inside(css(GREEN, 0.55));
      // Undiffracted light carries straight on into a beam dump.
      path([[GX + a.g, AXIS + a.g], [X.dump, AXIS + a.g], [X.dump, AXIS + b.g], [GX + b.g, AXIS + b.g]]);
      ctx.fillStyle = css(mix, 0.12 * strength);
      ctx.fill();

      const band = (wave: number, alpha: number) => {
        const p = disperse(a.g, wave), q = disperse(b.g, wave), c = rgb(wave), wide = 1.6 + (now.gap - 4) * 0.24;
        path([[p.x, p.y], [p.lx, CAMERA], [p.end, CCD], [q.lx, CAMERA], [q.x, q.y]]);
        ctx.fillStyle = css(c, Math.min(0.85, alpha));
        ctx.fill();
        ctx.fillStyle = css(c, Math.min(1, alpha * 2.6));
        ctx.fillRect(p.end - wide / 2, CCD, wide, 9);
      };
      let glow = 0;
      for (const { i, share } of lights) {
        SAMPLES[i].peaks.forEach(([p, height]) => band(nm(p), (height / 100) * 0.5 * strength * share));
        glow += Math.min(0.05, SAMPLES[i].glow * 0.035) * share;
      }
      for (let shift = LOW; shift <= HIGH; shift += 80) band(nm(shift), glow * hump(shift) * strength);
      if (out) band(LASER, 0.85);
    }
    ctx.globalCompositeOperation = "source-over";

    // Hardware.
    ctx.strokeStyle = CREAM;
    ctx.lineWidth = 1.6;
    ctx.fillStyle = "#c9d1b4";
    ctx.beginPath(); ctx.roundRect(1150, Y.dichroic - 24, 86, 48, 5); ctx.fill();
    ctx.fillStyle = "#8b9670";
    for (let x = 1178; x <= 1222; x += 14) ctx.fillRect(x, Y.dichroic - 16, 5, 32);
    ctx.fillStyle = "rgba(241,244,230,.3)";
    ctx.fillRect(1118, Y.dichroic - 20, 7, 40); ctx.strokeRect(1118, Y.dichroic - 20, 7, 40);

    // Objective: tapered nose pointing down at the sample.
    ctx.beginPath();
    ctx.moveTo(MX - 10, lensY + 32); ctx.lineTo(MX - 21, lensY + 12); ctx.lineTo(MX - 21, lensY - 30);
    ctx.lineTo(MX + 21, lensY - 30); ctx.lineTo(MX + 21, lensY + 12); ctx.lineTo(MX + 10, lensY + 32);
    ctx.closePath();
    ctx.fillStyle = "rgba(241,244,230,.14)"; ctx.fill(); ctx.stroke();
    path([[MX - 21, lensY - 18], [MX + 21, lensY - 18]]); ctx.stroke();

    const plate = (x: number, y: number, turn: number, half: number, thickness: number, fill: string) => {
      ctx.save();
      ctx.translate(x, y); ctx.rotate(turn);
      ctx.fillStyle = fill;
      ctx.fillRect(-half, -thickness / 2, half * 2, thickness); ctx.strokeRect(-half, -thickness / 2, half * 2, thickness);
      ctx.restore();
    };
    plate(MX, Y.dichroic, -Math.PI / 4, 31, 5, css(GREEN, 0.35));
    plate(MX + 3, AXIS - 3, Math.PI / 4, 31, 7, "#c9d1b4"); // fold mirror
    plate(MX + now.filter * 46, Y.filter, 0, 23, 8, "rgba(255,150,60,.5)");

    lensShape(X.focus, AXIS, 23, 6);
    ctx.fillStyle = "#c9d1b4";
    ctx.fillRect(X.slit - 2.5, AXIS - 34, 5, 34 - now.gap / 2);
    ctx.fillRect(X.slit - 2.5, AXIS + now.gap / 2, 5, 34 - now.gap / 2);
    lensShape(X.collimator, AXIS, 23, 6);

    // Volume holographic grating: fringes inside a glass plate.
    plate(GX, AXIS, Math.PI / 4, 34, 10, "rgba(241,244,230,.16)");
    ctx.save();
    ctx.translate(GX, AXIS); ctx.rotate(Math.PI / 4);
    ctx.lineWidth = 0.8;
    for (let x = -31; x <= 31; x += 3.1) { path([[x, -4], [x, 4]]); ctx.stroke(); }
    ctx.restore();
    ctx.lineWidth = 1.6;
    lensShape(GX, CAMERA, 34, 7, true);
    ctx.fillStyle = "#2a3216";
    ctx.beginPath(); ctx.roundRect(X.dump - 16, AXIS - 20, 16, 40, 3); ctx.fill(); ctx.stroke();
    ctx.strokeRect(chip[0] - 10, CCD, chip[1] - chip[0] + 20, 9);

    // Part names stay out of the way until someone points at the optics.
    if (small || !near) return;
    ctx.font = `500 ${(14 * em) / scale}px "Instrument Sans Variable", system-ui, sans-serif`;
    const name = (text: string, x: number, y: number, align: CanvasTextAlign, live = false) => {
      ctx.textAlign = align;
      ctx.fillStyle = live ? "#c6f432" : "#d3dcbc";
      ctx.fillText(text, x, y);
    };
    name("Slit", X.slit, 18, "center", true);
    name("Grating", GX, 18, "center");
    name("Edge filter", MX - 36, Y.filter + 5, "right", true);
    name("Dichroic", MX - 36, Y.dichroic + 5, "right");
    name("Objective", MX - 36, Y.objective + 1, "right", true);
    name("532 nm laser", 1236, Y.dichroic + 44, "right");
    name("CCD", chip[0] - 20, CCD + 10, "right");
  };

  // Each detector pixel is drawn straight down into the spectrum, in the same order.
  const spectrum = () => {
    const { x, y, w: pw, h: ph } = plot;
    const px = (i: number) => x + (pw * i) / (N - 1);
    const py = (v: number) => y + ph - Math.min(1, Math.max(-0.03, v)) * ph * 0.94;
    const pixel = (u: number) => ox + scale * (chip[0] + u * (chip[1] - chip[0]));
    const from = oy + scale * (CCD + 12);
    ctx.fillStyle = "rgba(241,244,230,.05)";
    path([[pixel(0), from], [pixel(1), from], [x + pw, y], [x + pw, y + ph], [x, y + ph], [x, y]]);
    ctx.fill();
    ctx.lineWidth = 1.2;
    const light = Math.min(1, throughput() * 1.4);
    for (const { i, share } of lit()) SAMPLES[i].peaks.forEach(([p, height]) => {
      const u = across(p);
      ctx.strokeStyle = css(rgb(nm(p)), share * (0.1 + 0.6 * light * (height / 100)));
      path([[pixel(u), from], [x + u * pw, y]]);
      ctx.stroke();
    });

    const trace = () => { for (let i = 0; i < N; i++) ctx.lineTo(px(i), py(mean[i])); };
    const g = ctx.createLinearGradient(x, 0, x + pw, 0);
    for (let i = 0; i <= 8; i++) g.addColorStop(i / 8, css(rgb(nm(shiftAt(Math.round((i / 8) * (N - 1))))), 0.5));
    ctx.beginPath(); ctx.moveTo(x, y + ph); trace(); ctx.lineTo(x + pw, y + ph); ctx.closePath();
    ctx.fillStyle = g; ctx.fill();
    ctx.beginPath(); trace();
    ctx.strokeStyle = CREAM; ctx.lineWidth = 1.25; ctx.lineJoin = "round"; ctx.stroke();

    ctx.strokeStyle = "rgba(241,244,230,.6)";
    ctx.lineWidth = 1;
    path([[x, y + ph], [x + pw, y + ph]]); ctx.stroke();
    ctx.fillStyle = "#d3dcbc";
    ctx.textAlign = "center";
    ctx.font = `500 ${(small ? 12 : 13) * em}px "Instrument Sans Variable", system-ui, sans-serif`;
    const tight = pw < 370 * em, step = !small && tight ? 1000 : 500;
    for (let shift = step; shift <= 3000; shift += step) {
      const tx = x + pw * across(shift);
      path([[tx, y + ph], [tx, y + ph + 5]]); ctx.stroke();
      ctx.fillText(String(shift), tx, y + ph + 18 * em);
    }
    // Phones have no caption, so the note goes in the gap between the two arms.
    if (small) return ctx.fillText("Simulated", ox + scale * 840, oy + scale * 200);
    ctx.textAlign = "right";
    ctx.fillText("Raman shift (cm\u207b\u00b9)", x + pw, y + ph + (tight ? 58 : 40) * em);
    ctx.textAlign = "left";
    ctx.fillText(`${SAMPLES[current].name}, simulated, ${Math.min(scans, 90)} exposures`, x, y + ph + 40 * em);
  };

  // Easing runs on elapsed time, so it feels the same on 60 and 120 Hz screens. The
  // stage follows the scroll closely; the optics settle more slowly.
  let last = 0, owed = 0;
  const draw = (time = last) => {
    const dt = Math.min(50, Math.max(0, time - last));
    last = time;
    (Object.keys(goal) as (keyof typeof goal)[]).forEach((key) => {
      now[key] += (goal[key] - now[key]) * (still.matches ? 1 : 1 - Math.exp(-dt / (key === "stage" ? 60 : 110)));
    });
    // The recording starts over whenever a different mix of light arrives.
    if (Math.abs(now.stage - Math.round(now.stage)) > 0.3) scans = Math.min(scans, 5);
    const wanted = Math.round(now.stage);
    if (wanted !== current) { current = wanted; scans = Math.min(scans, 5); mark(); }
    owed += dt;
    if (still.matches) { scans = 0; mean.fill(0); record(60); } else if (owed > 15 || !scans) { owed = 0; record(1); }

    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    spectrum();
    ctx.setTransform(dpr * scale, 0, 0, dpr * scale, dpr * ox, dpr * oy);
    optics();
  };
  const queue = loop(root, draw);
  const mark = () => [topics, picks].forEach((set) => set.forEach((el, i) => el.classList.toggle("is-on", i === current)));

  // ---- Input ----
  const choose = () => { goal.stage = scrolled; queue(); };
  const touch = (next: string, y = 0) => {
    goal.defocus = next === "objective" ? Math.max(-22, Math.min(22, (Y.objective - y) * 0.6)) : 0;
    goal.filter = next === "filter" ? 1 : 0;
    goal.gap = next === "slit" ? 22 : 4;
    if (next !== part) {
      part = next;
      hint.textContent = { objective: "Out of focus, so less light gets through the slit.", filter: "Edge filter out: Rayleigh-scattered laser light floods the detector.", slit: "Wider slit: more light, but lower spectral resolution." }[next] ?? resting;
      canvas.style.cursor = next ? "pointer" : "";
    }
    queue();
  };
  const point = (e: PointerEvent) => {
    const box = bench.getBoundingClientRect();
    const x = (e.clientX - box.left - ox) / scale, y = (e.clientY - box.top - oy) / scale;
    near = x > X.dump - 30;
    const over = Math.abs(x - MX) < 44;
    touch(over && y > 300 && y < 388 ? "objective" : over && y > 150 && y < 212 ? "filter" : Math.abs(x - X.slit) < 32 && y > 4 && y < 112 ? "slit" : "", y);
  };
  bench.addEventListener("pointermove", point);
  bench.addEventListener("pointerdown", point);
  bench.addEventListener("pointerleave", () => { near = false; touch(""); });
  bench.addEventListener("pointercancel", () => touch(""));
  const travel = () => root.offsetHeight - pin.offsetHeight;
  // Where the scene sticks. On phones the name and buttons scroll away first.
  let intro = 0;
  const rest = () => (header?.offsetHeight ?? 0) - intro;
  // The scroll runs from just before the first sample to just after the last.
  const EDGE = 0.15, SPAN = SAMPLES.length - 1 + EDGE * 2;
  picks.forEach((pick, i) => pick.addEventListener("click", () => {
    // Scrolling drives the stage, so picking a project scrolls to its part of the page.
    if (travel() > 10) scrollBy({ top: root.getBoundingClientRect().top - rest() + (travel() * (i + EDGE)) / SPAN });
    else { scrolled = i; choose(); }
  }));
  const onScroll = () => {
    if (travel() <= 10) return choose();
    const p = (rest() - root.getBoundingClientRect().top) / travel();
    const t = Math.max(0, Math.min(SAMPLES.length - 1, p * SPAN - EDGE)), i = Math.floor(t);
    // The stage moves with the scroll and slows down as each sample reaches the beam.
    scrolled = still.matches ? Math.round(t) : i + ease((t - i - 0.12) / 0.76);
    choose();
  };
  addEventListener("scroll", onScroll, { passive: true });

  const size = () => {
    root.style.setProperty("--beam-top", `${header?.offsetHeight ?? 0}px`);
    intro = matchMedia("(max-width: 640px)").matches ? pin.querySelector<HTMLElement>(".beam-top")?.offsetHeight ?? 0 : 0;
    root.style.setProperty("--intro", `${intro}px`);
    em = rem();
    w = bench.clientWidth;
    h = bench.clientHeight;
    small = matchMedia("(max-width: 900px)").matches;
    dpr = fit(canvas, w, h);
    bench.classList.add("is-live");
    const gutter = document.querySelector(".beam-line")!.getBoundingClientRect().left - bench.getBoundingClientRect().left;
    if (small) {
      // Topic above, optics in the middle, spectrum across the full width below.
      const from = 478, to = 1240, low = Y.sample + 36;
      const top = side.offsetTop + side.offsetHeight + 10;
      const room = h - top - 4;
      scale = Math.max(0.12, Math.min(w / (to - from), Math.min(room * 0.68, room - 74) / low));
      ox = (w - (to - from) * scale) / 2 - from * scale;
      oy = top;
      const y = top + low * scale + 10;
      plot = { x: gutter, y, w: w - gutter * 2, h: Math.max(36, top + room - y - 24) };
    } else {
      // The project panel takes the left side; the setup fits in what remains.
      scale = Math.min((w - gutter * 2 - side.offsetWidth - 40) / (W - 408), (h - 44) / H);
      ox = w - gutter - W * scale;
      oy = Math.max(0, (h - 44 - H * scale) * 0.5);
      plot = { x: ox + 408 * scale, y: oy + 366 * scale, w: 396 * scale, h: 118 * scale };
    }
    onScroll();
    now.stage = goal.stage;
    draw();
  };
  mark();
  new ResizeObserver(size).observe(bench);
  document.fonts.ready.then(size);
}
