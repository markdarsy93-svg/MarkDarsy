# 3D map viewer

Self-hosted 3D map used on palmjebelali-resale.com, dubaipalmresale.com and findyourproperty.ae.
No API keys and no outside map service.

- `map3d.js`, `map3d.css`: viewer source (three.js, bundled). `load.js`: starts it when the visitor scrolls near it.
- Build: `npm i three@0.180.0 esbuild` then
  `npx esbuild map3d.js --bundle --minify --format=esm --loader:.css=text --target=es2020 --outfile=OUT/map3d.js` and copy `load.js` next to it.
- Data folders next to `map3d.js`:
  - `pja/`: Nakheel's official aerial of Palm Jebel Ali (photo tiles), `villas.bin` (villa and building positions read from that aerial), `fronds.json`.
  - `dubai/`: Copernicus Sentinel-2 photo (2026), building shapes, roads and lakes from OpenStreetMap / Overture Maps. The credit line in the map must stay.
- Page markup: `<div class="map3d-box" data-map3d="/map3d/config.json"><img src="poster"></div>` plus `<script type="module" src="/map3d/load.js">`.
- `config.json`: `start` ("pja" or "dubai"), `fronds` and `places` (card text), `credits`, `t` (translated labels).
- Never put villa or land numbers in the cards.
