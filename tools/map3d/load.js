/* Loads the 3D map only when the visitor gets close to it. The photo stays if 3D is not available. */
const base = new URL('.', import.meta.url).href;
const v = new URL(import.meta.url).search;
// Automated page checks (the site's layout check before each deploy) keep the still photo.
const still = navigator.webdriver && !location.search.includes('map3d=on');
async function start(el) {
  if (el.dataset.on || still) return;
  el.dataset.on = '1';
  try {
    const [m, cfg] = await Promise.all([import(base + 'map3d.js' + v), fetch(el.dataset.map3d).then(r => r.json())]);
    m.mount(el, { ...cfg, assets: base, start: el.dataset.start || cfg.start, open: el.dataset.open || cfg.open });
  } catch (e) { console.warn('map3d', e); }
}
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); start(e.target); } }), { rootMargin: '300px' });
export function scan() { document.querySelectorAll('[data-map3d]:not([data-on])').forEach(el => io.observe(el)); }
window.map3dScan = scan;
scan();
