// Review stills: one frame per line (mid-line) -> out/review/<id>.jpg strip.  node lines.mjs TGX-058
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import {execSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
const data = JSON.parse(fs.readFileSync(new URL('../explainers/explainers.json', import.meta.url)));
const browserExecutable = process.env.REMOTION_CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
fs.mkdirSync('out/review', {recursive: true});
const T = {hook: 45, minLine: 66, wps: 2.7, pad: 15};
for (const id of process.argv.slice(2)) {
  const e = data.find((x) => x.id === id);
  const composition = await selectComposition({serveUrl, id, inputProps: {e}, browserExecutable});
  let from = T.hook; const frames = [];
  for (const l of e.lines) {
    const dur = Math.max(T.minLine, Math.round((l.vo.split(/\s+/).length / T.wps) * 30) + T.pad);
    frames.push(from + Math.round(dur * 0.7)); from += dur;
  }
  frames.push(composition.durationInFrames - 20);
  const files = [];
  for (const fr of frames) { const o = `out/review/${id}-${fr}.png`; await renderStill({composition, serveUrl, output: o, frame: fr, inputProps: {e}, browserExecutable}); files.push(o); }
  execSync(`ffmpeg -v error -y ${files.map((f) => `-i ${f}`).join(' ')} -filter_complex "${files.map((_, k) => `[${k}]scale=270:-1[v${k}]`).join(';')};${files.map((_, k) => `[v${k}]`).join('')}hstack=${files.length}" out/review/${id}.jpg`);
  files.forEach((f) => fs.unlinkSync(f));
  console.log('review', id);
}
