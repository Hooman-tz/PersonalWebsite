// One lens at a time. The light is a point source, traced element by element to a
// screen beside the results. Each ring marks the spot whose image falls on one result,
// upside down as a real lens would have it.
//
// The aberrations are simplified and exaggerated enough to see: the single lens focuses
// blue before red and its edge rays early, the achromatic doublet corrects most of the
// colour, and the three-element lens (positive, negative, positive) corrects both.
//
// Everything is worked out as (along the axis, across it). Wide screens run the axis
// left to right; phones run it top to bottom, with the results listed underneath.
import { CREAM, fit, loop, rgb, still } from "./light";

const root = document.querySelector<HTMLElement>("[data-lens]");
if (root) start(root);

function start(root: HTMLElement) {
  const bench = root.querySelector<HTMLElement>(".bench")!;
  const canvas = bench.querySelector("canvas")!;
  const ctx = canvas.getContext("2d")!;
  const items = [...bench.querySelectorAll<HTMLElement>(".targets li")];
  const hint = root.querySelector<HTMLElement>("[data-hint]")!;
  const list = items[0].parentElement!;
  const WAVES = [450, 480, 510, 540, 570, 600, 640];

  const kit = root.querySelector<HTMLElement>("[data-kit]")!;
  const slider = kit.querySelector<HTMLInputElement>("[data-focal]")!;
  const readout = kit.querySelector<HTMLOutputElement>("[data-readout]")!;
  const about = kit.querySelector<HTMLElement>("[data-about]")!;
  kit.hidden = false;

  // at: position along the axis in lens radii. power: share of the total. size: radius.
  interface Element { at: number; power: number; size: number }
  interface Lens { about: string; colour: (nm: number) => number; edge: number; elements: Element[] }
  const LENSES: Record<string, Lens> = {
    single: { about: "Blue focuses before red (chromatic aberration), and edge rays focus short (spherical).", colour: (nm) => (550 - nm) * 0.0006, edge: 0.05, elements: [{ at: 0, power: 1, size: 1 }] },
    doublet: { about: "Crown and flint glass cemented together, so red and blue share a focus.", colour: (nm) => -(((nm - 550) / 100) ** 2) * 0.004, edge: 0.022, elements: [{ at: 0, power: 1, size: 1 }] },
    triplet: { about: "A Cooke triplet: a negative element between two positive ones reduces both errors.", colour: () => 0, edge: 0, elements: [{ at: -0.2, power: 1, size: 1 }, { at: 0, power: -0.75, size: 0.86 }, { at: 0.2, power: 0.95, size: 0.94 }] },
  };
  let type = "single";

  let dpr = 1, phone = false, middle = 0;
  // Along the axis: ring plane, lens, screen. Across it: lens radius, gap between results.
  let rings = 0, glass = 0, screen = 0, r = 0, pitch = 0;
  // Lens strength (1 over focal length), image size over object size, and glass thickness.
  let strength = 0, scale = -1, bulge = 0;
  let range = [0, 0];
  const goal = { x: 0, y: 0 }, now = { x: 0, y: 0 };
  let focused = -1, touched = false;

  // Half the thickness of an element at height v. Negative elements are thin in the middle.
  const thick = (e: Element, v: number) => {
    const u = Math.min(1, (v / (r * e.size)) ** 2);
    const alone = LENSES[type].elements.length === 1;
    return 2 + bulge * (alone ? 1 : 0.42) * (e.power > 0 ? 1 - u : u);
  };
  const depth = () => bulge * 1.1 + (LENSES[type].elements.length > 1 ? 0.2 * r : 0);

  type Path = [number, number][];
  // From a source through height v on the first element to the screen. "ideal" leaves
  // out the aberrations, which is what decides whether a result counts as in focus.
  const trace = (x: number, y: number, v: number, nm = 550, ideal = false) => {
    const lens = LENSES[type], path: Path = [[x, y]];
    let px = x, height = v, slope = 0;
    for (const [i, e] of lens.elements.entries()) {
      const plane = glass + e.at * r;
      if (i === 0) slope = (v - y) / (plane - x);
      else height += slope * (plane - px);
      if (!ideal && Math.abs(height) > r * e.size) { path.push([plane, height]); return { path, land: NaN, slope }; } // stopped by the mount
      const t = thick(e, height);
      const wrong = ideal ? 0 : lens.colour(nm) + lens.edge * (height / r) ** 2;
      const after = slope - height * strength * e.power * (1 + wrong);
      path.push([plane - t, height - slope * t], [plane + t, height + after * t]);
      slope = after;
      px = plane;
    }
    const land = height + slope * (screen - px);
    path.push([screen, land]);
    return { path, land, slope };
  };
  // Finds the strength that images the ring plane onto the screen.
  const solve = () => {
    const past = () => trace(rings, 0, 1, 550, true).land < 0;
    // Walk up to the first focus: a much stronger lens would focus twice on the way.
    strength = 1e-4;
    while (!past() && strength < 1) strength *= 1.05;
    let weak = strength / 1.05, strong = strength;
    for (let i = 0; i < 30; i++) {
      strength = (weak + strong) / 2;
      if (past()) strong = strength; else weak = strength;
    }
    scale = trace(rings, 1, 0, 550, true).land;
    const focal = 1 / Math.abs(trace(-1e7, 0, 1, 550, true).slope);
    bulge = Math.min(0.34 * r, (phone ? 0.075 : 0.14) * r * (r / focal));
    readout.textContent = `${Math.round(focal)} mm`;
  };

  const image = (i: number) => (i - (items.length - 1) / 2) * pitch;
  const ring = (i: number) => image(i) / scale;
  const aim = (i: number) => { goal.x = rings; goal.y = ring(i); queue(); };
  const nearest = (y: number) => items.reduce((best, _, i) => (Math.abs(ring(i) - y) < Math.abs(ring(best) - y) ? i : best), 0);

  const mark = (next: number) => {
    if (next === focused) return;
    focused = next;
    items.forEach((item, i) => item.classList.toggle("is-on", i === next));
    canvas.style.cursor = next >= 0 ? "pointer" : "";
    hint.textContent = phone
      ? "Drag the light to a ring, then tap it to open the result."
      : next >= 0 ? "In focus. Click to open it." : "Put the light on a ring to bring a result into focus.";
  };

  const draw = (time = 0) => {
    const k = still.matches ? 1 : 0.16;
    now.x += (goal.x - now.x) * k;
    now.y += (goal.y - now.y) * k;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (phone) ctx.setTransform(0, dpr, dpr, 0, dpr * middle, 0);
    else ctx.setTransform(dpr, 0, 0, dpr, 0, dpr * middle);
    const heights = Array.from({ length: 27 }, (_, i) => ((i - 13) / 13) * r * 0.93);

    // Rings, and the screen that stops the light beside the results.
    // The rings pulse until the visitor first moves the light.
    const beat = still.matches || touched ? 1 : (time / 1800) % 1;
    items.forEach((_, i) => {
      const on = i === focused, circle = (size: number) => { ctx.beginPath(); ctx.arc(rings, ring(i), size, 0, Math.PI * 2); };
      ctx.lineWidth = 1.75;
      ctx.strokeStyle = on ? "#c6f432" : "rgba(241,244,230,.85)";
      ctx.fillStyle = "rgba(241,244,230,.14)";
      circle(9); ctx.fill(); ctx.stroke();
      if (beat < 1 && !on) {
        ctx.strokeStyle = `rgba(198,244,50,${(0.8 * (1 - beat)).toFixed(2)})`;
        circle(9 + 11 * beat); ctx.stroke();
      }
    });
    ctx.lineWidth = 1.5;
    ctx.fillStyle = "rgba(241,244,230,.35)";
    const reach = image(items.length - 1) + pitch * 0.45;
    ctx.fillRect(screen, -reach, 2, reach * 2);
    items.forEach((_, i) => {
      ctx.fillStyle = i === focused ? "#c6f432" : "rgba(241,244,230,.7)";
      ctx.fillRect(screen, image(i) - 9, 4, 18);
    });

    ctx.globalCompositeOperation = "lighter";
    ctx.lineWidth = 1;
    ctx.strokeStyle = "rgba(255,255,240,.34)";
    const line = (path: Path) => {
      ctx.beginPath();
      path.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
      ctx.stroke();
    };
    // White light in; after the first element each colour goes its own way.
    heights.forEach((v) => line(trace(now.x, now.y, v).path.slice(0, 2)));
    WAVES.forEach((nm) => {
      ctx.strokeStyle = `rgba(${rgb(nm).join(",")},.15)`;
      ctx.lineWidth = 1.3;
      heights.forEach((v) => line(trace(now.x, now.y, v, nm).path.slice(1)));
    });

    const dot = (x: number, y: number, size: number, strength: number) => {
      const g = ctx.createRadialGradient(x, y, 0, x, y, size);
      g.addColorStop(0, `rgba(255,255,245,${strength})`);
      g.addColorStop(0.18, `rgba(255,255,220,${strength * 0.6})`);
      g.addColorStop(1, "rgba(198,244,50,0)");
      ctx.fillStyle = g;
      ctx.fillRect(x - size, y - size, size * 2, size * 2);
    };
    dot(now.x, now.y, 34, 1);
    const at = (v: number) => trace(now.x, now.y, v, 550, true).land;
    const land = at(0), blur = Math.abs(at(r * 0.9) - at(-r * 0.9)) / 2;
    const sharp = Math.min(1, 14 / (blur + 8));
    dot(screen, land, 40, sharp);
    ctx.globalCompositeOperation = "source-over";

    LENSES[type].elements.forEach((e) => {
      const plane = glass + e.at * r, size = r * e.size, steps = 40;
      const v = (i: number) => -size + (2 * size * i) / steps;
      const T = thick(e, 0);
      const face = (x: (v: number) => number, down: boolean) => { for (let i = 0; i <= steps; i++) { const u = v(down ? i : steps - i); ctx.lineTo(plane + x(u), u); } };
      const g = ctx.createLinearGradient(plane - T, 0, plane + T, 0);
      g.addColorStop(0, "rgba(241,244,230,.34)");
      g.addColorStop(0.3, "rgba(241,244,230,.07)");
      g.addColorStop(0.75, "rgba(241,244,230,.05)");
      g.addColorStop(1, "rgba(241,244,230,.26)");
      ctx.strokeStyle = CREAM;
      ctx.lineWidth = 1.75;
      ctx.lineJoin = "round";
      ctx.beginPath();
      face((u) => thick(e, u), true);
      face((u) => -thick(e, u), false);
      ctx.closePath();
      ctx.fillStyle = g;
      ctx.fill();
      ctx.stroke();
      if (type !== "doublet") return;
      // The second glass, cemented to the back: hollow in front, flat behind.
      ctx.beginPath();
      face((u) => thick(e, u), true);
      face(() => T + r * 0.035, false);
      ctx.closePath();
      ctx.fillStyle = "rgba(198,244,50,.16)";
      ctx.fill();
      ctx.stroke();
    });

    mark(sharp > 0.55 ? items.findIndex((_, i) => Math.abs(land - image(i)) < pitch * 0.3) : -1);
  };
  const queue = loop(root, draw);

  // ---- Input ----
  const place = (e: PointerEvent) => {
    const box = canvas.getBoundingClientRect();
    const px = e.clientX - box.left, py = e.clientY - box.top;
    return phone ? { x: py, y: px - middle } : { x: px, y: py - middle };
  };
  const move = (e: PointerEvent) => {
    const p = place(e);
    touched = true;
    if (phone) {
      // A thumb only has to slide sideways: the light stays in the ring plane.
      goal.x = rings;
      goal.y = Math.max(ring(items.length - 1), Math.min(ring(0), p.y));
    } else {
      if (p.x > glass - depth() - 10) return; // past the lens the light stays put, so the results can be reached
      const i = nearest(p.y);
      if (Math.hypot(p.x - rings, p.y - ring(i)) < 34) return aim(i);
      goal.x = p.x;
      goal.y = p.y;
    }
    queue();
  };
  // A press opens the result only if it was already in focus and the press did not drag
  // the light. On touch screens it also has to land on the light itself.
  let press = { x: 0, y: 0, open: -1 };
  canvas.addEventListener("pointerdown", (e) => {
    const p = place(e);
    const onLight = e.pointerType === "mouse" && !phone ? true : Math.hypot(p.x - now.x, p.y - now.y) < 32;
    press = { x: e.clientX, y: e.clientY, open: onLight && Math.hypot(goal.x - now.x, goal.y - now.y) < 14 ? focused : -1 };
    if (!onLight || e.pointerType === "mouse") move(e);
  });
  canvas.addEventListener("pointermove", (e) => {
    if (phone && e.pointerType === "mouse" && !e.buttons) return;
    if (e.pointerType !== "mouse" && Math.hypot(e.clientX - press.x, e.clientY - press.y) < 8) return;
    move(e);
  });
  const settle = () => { if (phone) aim(nearest(goal.y)); };
  canvas.addEventListener("pointerup", settle);
  canvas.addEventListener("pointercancel", settle);
  canvas.addEventListener("click", (e) => {
    if (press.open < 0 || Math.hypot(e.clientX - press.x, e.clientY - press.y) > 8) return;
    items[press.open].querySelector("a")!.click();
  });
  items.forEach((item, i) => {
    item.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") aim(i); });
    item.addEventListener("focusin", () => aim(i));
  });

  const size = () => {
    bench.classList.add("is-live");
    phone = matchMedia("(max-width: 760px)").matches;
    const w = canvas.clientWidth, h = canvas.clientHeight;
    dpr = fit(canvas, w, h);
    if (phone) {
      middle = w / 2;
      glass = h * 0.54;
      screen = h - 14;
      r = Math.min(w / 2 - 14, 190);
      pitch = Math.min(96, (w - 32) / items.length);
      range = [glass - 0.7 * (screen - glass), 26];
      items.forEach((item) => { item.style.top = ""; });
    } else {
      middle = h / 2;
      screen = list.offsetLeft - 28;
      const left = Math.max(48, (w - 1236) / 2 + 60);
      glass = left + (screen - left) * 0.56;
      r = Math.min(h * 0.46, 250);
      pitch = Math.min(88, (h - 20) / items.length);
      // At the longest focal length the outer rings still have to fit on the canvas.
      const reach = ((screen - glass) * (h / 2 - 34)) / (pitch * (items.length - 1) / 2);
      range = [glass - Math.max(150, r * 0.72), Math.max(left, glass - reach)];
      items.forEach((item, i) => { item.style.top = `${middle + image(i) - item.offsetHeight / 2}px`; });
    }
    const keep = Math.max(0, focused);
    focused = -2; // so the hint is rewritten for this layout
    swap(keep);
  };
  // Refits the lens after a new type, focal length or layout. A longer focal length moves
  // the rings away from the lens; a result that was in focus stays in focus.
  const swap = (keep = focused) => {
    rings = range[0] + ((range[1] - range[0]) * Number(slider.value)) / 100;
    about.textContent = LENSES[type].about;
    solve();
    slider.setAttribute("aria-valuetext", readout.textContent!);
    if (keep >= 0) { aim(keep); now.x = goal.x; now.y = goal.y; }
    draw();
  };
  slider.addEventListener("input", () => swap());
  kit.addEventListener("change", (e) => {
    const input = e.target as HTMLInputElement;
    if (input.type === "radio") { type = input.value; swap(); }
  });
  new ResizeObserver(size).observe(bench);
  document.fonts.ready.then(size);
}
