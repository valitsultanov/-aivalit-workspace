// Render explainers to out/<id>.mp4.  Usage: node render.mjs [TGX-001 TGX-002 …|all] [--stills]
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const stills = args.includes('--stills');
const data = JSON.parse(fs.readFileSync(new URL('../explainers/explainers.json', import.meta.url)));
let ids = args.filter((a) => !a.startsWith('--'));
if (!ids.length || ids[0] === 'all') ids = data.map((e) => e.id);
const browserExecutable = process.env.REMOTION_CHROME || null;
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
fs.mkdirSync('out', {recursive: true});
for (const id of ids) {
  const e = data.find((x) => x.id === id);
  const composition = await selectComposition({serveUrl, id, inputProps: {e}, browserExecutable});
  if (stills) {
    for (const fr of [20, 120, Math.floor(composition.durationInFrames / 2), composition.durationInFrames - 30]) {
      await renderStill({composition, serveUrl, output: `out/${id}-f${fr}.png`, frame: fr, inputProps: {e}, browserExecutable});
    }
  } else {
    await renderMedia({composition, serveUrl, codec: 'h264', outputLocation: `out/${id}.mp4`, inputProps: {e}, browserExecutable, crf: 20});
  }
  console.log('done', id);
}
