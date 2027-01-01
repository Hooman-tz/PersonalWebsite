// Shared by the landing scenes.

// Rough on-screen colour of a wavelength in nanometres, softened to sit on the olive.
const STOPS: [number, number, number, number][] = [
  [425, 120, 90, 255], [455, 80, 130, 255], [490, 60, 215, 240], [515, 70, 245, 130], [532, 95, 255, 95],
  [555, 190, 250, 60], [580, 255, 225, 60], [600, 255, 175, 55], [625, 255, 110, 60], [650, 255, 70, 65], [680, 225, 50, 60],
];
export const rgb = (nm: number): [number, number, number] => {
  const i = Math.min(STOPS.length - 1, Math.max(1, STOPS.findIndex(([n]) => n >= nm)));
  const [a, b] = [STOPS[i - 1], STOPS[i]];
  const t = Math.max(0, Math.min(1, (nm - a[0]) / (b[0] - a[0])));
  return [1, 2, 3].map((k) => Math.round(a[k] + (b[k] - a[k]) * t)) as [number, number, number];
};
export const CREAM = "#f1f4e6";
export const still = matchMedia("(prefers-reduced-motion: reduce)");

// Runs draw() while the scene is on screen; with reduced motion, only on request.
export function loop(root: Element, draw: (time: number) => void) {
  let frame = 0, visible = true;
  const tick = (time: number) => {
    frame = 0;
    draw(time);
    if (visible && !still.matches) queue();
  };
  const queue = () => { frame ||= requestAnimationFrame(tick); };
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; if (visible) queue(); }).observe(root);
  return queue;
}

// Text size relative to the usual 16 px: it grows on very large windows.
export const rem = () => parseFloat(getComputedStyle(document.documentElement).fontSize) / 16;

// Sizes the canvas for the screen's pixel density and returns that density.
export function fit(canvas: HTMLCanvasElement, w: number, h: number) {
  const dpr = Math.min(devicePixelRatio || 1, 2);
  canvas.width = Math.round(w * dpr);
  canvas.height = Math.round(h * dpr);
  return dpr;
}
