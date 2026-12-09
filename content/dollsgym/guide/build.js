// Builds the paid 21-day guide and the free 3-day starter as HTML + PDF.
// Run: node content/dollsgym/guide/build.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const OUT = __dirname;

const ex = {
  squat: ['Squat', 'Feet hip-width, sit back like there is a chair behind you, chest up, knees track over toes.', 'Box squat to a chair', 'Pause squat (3 sec at the bottom)'],
  glute: ['Glute bridge', 'Lie on your back, feet flat, push through heels, squeeze glutes at the top for 1 sec.', 'Half range, slow', 'Single-leg bridge'],
  lunge: ['Reverse lunge', 'Step back, lower the back knee toward the floor, push through the front heel to return.', 'Hold a wall or chair', 'Add a knee drive at the top'],
  kick: ['Donkey kick', 'On all fours, keep the knee bent 90°, press the heel up to the ceiling, no lower-back arch.', 'Smaller range', '2-sec squeeze at the top'],
  side: ['Side-lying leg raise', 'Lie on your side, top leg straight and slightly behind you, lift without rolling the hips.', 'Bend the bottom knee', 'Add a pulse at the top'],
  wall: ['Wall sit', 'Back flat on the wall, slide down until knees are near 90°, hold.', 'Higher position', 'Lift one heel, then switch'],
  plank: ['Forearm plank', 'Elbows under shoulders, long line from head to heels, belly button pulled in.', 'Knees down', 'Shoulder taps from a high plank'],
  dead: ['Dead bug', 'On your back, arms up, knees at 90°. Lower opposite arm and leg, keep lower back pressed down.', 'Move legs only', 'Slow 4-sec lower'],
  bird: ['Bird dog', 'On all fours, reach opposite arm and leg long, hold 2 sec, switch.', 'Arm only, then leg only', 'Touch elbow to knee between reps'],
  cross: ['Bicycle crunch', 'Shoulders off the floor, rotate elbow toward the opposite knee, slow and controlled.', 'Feet on the floor, rotate only', 'Slow 3-count each side'],
  side_pl: ['Side plank', 'Elbow under shoulder, hips lifted in one line, hold each side.', 'Bottom knee down', 'Top leg lifted'],
  push: ['Push-up', 'Hands under shoulders, body in one line, lower chest toward the floor.', 'Hands on a wall or table', 'Full push-up from toes'],
  dip: ['Chair dip', 'Hands on a sturdy chair edge, bend elbows to ~90°, press back up.', 'Feet close, knees bent', 'Legs straight'],
  jack: ['Jumping jack', 'Classic jacks at a steady pace. Breathe.', 'Step-out jacks (no jump)', 'Faster pace'],
  climb: ['Mountain climber', 'High plank, drive knees toward chest one at a time.', 'Slow step-in climbers', 'Faster pace'],
  wbridge: ['Wall glute bridge', 'Lie on your back, feet flat on the wall, knees at 90°. Press feet into the wall and lift hips, squeeze 1 sec.', 'Feet lower on the wall', 'Single leg, other leg straight up'],
  wpush: ['Wall push-up', 'Hands on the wall at chest height, body in one line, bend elbows and bring chest toward the wall.', 'Stand closer to the wall', 'Step feet further back'],
  wside: ['Standing side leg lift', 'One hand on the wall, stand tall, lift the outer leg out to the side without leaning.', 'Smaller lift', '2-sec hold at the top'],
  wroll: ['Wall roll-down', 'Back against the wall, feet a step forward. Roll the spine down one bone at a time, then roll back up.', 'Roll down halfway', 'Pause 3 breaths at the bottom'],
  wangel: ['Wall angel', 'Back, head and arms against the wall, slide arms up and down like a snow angel. Great for posture.', 'Smaller range', 'Slow 4-sec lift'],
  superman: ['Superman hold', 'On your belly, lift arms, chest and legs a little off the floor, hold.', 'Arms only', 'Add small flutters'],
};

const workouts = {
  A: { name: 'Workout A · Glutes & Legs', time: '20 min', rounds: 3, list: [['squat', '15'], ['glute', '15'], ['lunge', '10 / leg'], ['kick', '12 / leg'], ['side', '12 / leg'], ['wall', '30 sec']] },
  B: { name: 'Workout B · Core & Posture', time: '18 min', rounds: 3, list: [['plank', '30 sec'], ['dead', '10 / side'], ['bird', '8 / side'], ['cross', '12 / side'], ['side_pl', '20 sec / side'], ['superman', '20 sec']] },
  C: { name: 'Workout C · Wall Pilates', time: '20 min', rounds: 3, list: [['wbridge', '15'], ['wpush', '10–12'], ['wall', '30 sec'], ['wside', '12 / leg'], ['wroll', '6 slow'], ['wangel', '10']] },
};

// 21-day calendar. W = 25-min walk, S = stretch / rest.
const plan = ['A', 'B', 'W', 'C', 'A', 'S', 'W', 'B', 'A', 'W', 'C', 'B', 'S', 'W', 'A', 'C', 'W', 'B', 'A', 'S', 'C'];
const label = { A: 'Glutes & Legs', B: 'Core', C: 'Wall Pilates', W: 'Walk 25 min', S: 'Stretch / rest' };

const weeks = [
  ['Week 1 · Learn it', '3 rounds. Rest 30 sec between exercises, 60 sec between rounds. Use the easier version if form breaks.'],
  ['Week 2 · Own it', '3 rounds. Rest 20 sec between exercises. Try the standard version of every move.'],
  ['Week 3 · Level up', '4 rounds. Rest 20 sec. Swap in the harder version on at least two moves.'],
];

const warm = ['Arm circles · 30 sec', 'Hip circles · 30 sec', 'Bodyweight good mornings · 10', 'March in place, knees high · 45 sec', 'Cat–cow · 6 slow reps'];
const cool = ['Child’s pose · 40 sec', 'Figure-4 glute stretch · 30 sec / side', 'Hamstring stretch · 30 sec / side', 'Hip flexor lunge stretch · 30 sec / side', '5 slow breaths lying down'];

const css = `
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font:11pt/1.5 'DM Sans',Arial,sans-serif;color:#2a0f24}
.pg{width:210mm;height:297mm;padding:18mm 16mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.pg:last-child{page-break-after:auto}
.cover{background:linear-gradient(160deg,#ff4fa3 0%,#ff86c0 55%,#7fe0da 100%);color:#fff;display:flex;flex-direction:column;justify-content:flex-end}
.logo{font:64pt/1 'Yellowtail',cursive;position:absolute;top:22mm;left:16mm;color:#fff;text-shadow:0 3px 0 #c2186f}
.cover h1{font:800 40pt/1.02 'Outfit',sans-serif;margin:0 0 6mm;max-width:150mm}
.cover p{font-size:14pt;margin:0 0 3mm;max-width:140mm}
.pill{display:inline-block;background:#2a0f24;color:#fff;border-radius:99px;padding:2mm 5mm;font-weight:700;margin-right:3mm}
.blob{position:absolute;border-radius:50%;opacity:.35;background:#fff}
h2{font:800 24pt/1.1 'Outfit',sans-serif;margin:0 0 5mm;color:#e0157c}
h3{font:700 14pt/1.2 'Outfit',sans-serif;margin:6mm 0 2mm}
.band{background:#ffe6f2;border-radius:6mm;padding:6mm 7mm;margin:4mm 0}
.aqua{background:#e2f8f6}
table{width:100%;border-collapse:collapse;font-size:10pt}
th{background:#2a0f24;color:#fff;text-align:left;padding:2.2mm 3mm;font-weight:700}
td{border-bottom:1px solid #f3c6dc;padding:2.4mm 3mm;vertical-align:top}
td.n{white-space:nowrap;font-weight:700;color:#e0157c}
.small{font-size:9pt;color:#6b4a5f}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:2.5mm}
.d{border:1.5px solid #f3c6dc;border-radius:3mm;padding:2.5mm;height:27mm;font-size:9pt}
.d b{display:block;font:800 13pt 'Outfit';color:#e0157c}
.d.A{background:#ffe6f2}.d.B{background:#e2f8f6}.d.C{background:#fff1c9}
.box{display:inline-block;width:4mm;height:4mm;border:1.5px solid #e0157c;border-radius:1mm;vertical-align:-0.6mm;margin-right:2mm}
ul{padding-left:5mm;margin:2mm 0}li{margin:1mm 0}
.foot{position:absolute;bottom:10mm;left:16mm;right:16mm;font-size:8pt;color:#9b7a8f;display:flex;justify-content:space-between}
.two{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
`;

const esc = s => String(s).replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
const foot = (n, t) => `<div class="foot"><span>Dolls Gym · ${t}</span><span>${n}</span></div>`;

function workoutPage(key, n, t) {
  const w = workouts[key];
  const rows = w.list.map(([k, reps]) => {
    const [nm, how, easy, hard] = ex[k];
    return `<tr><td><b>${esc(nm)}</b><br><span class="small">${esc(how)}</span></td><td class="n">${esc(reps)}</td><td class="small">${esc(easy)}</td><td class="small">${esc(hard)}</td></tr>`;
  }).join('');
  return `<section class="pg"><h2>${esc(w.name)}</h2>
  <p><span class="pill">${w.time}</span><span class="pill" style="background:#e0157c">${w.rounds} rounds</span> No equipment. A mat or towel helps.</p>
  <table><tr><th style="width:42%">Exercise</th><th>Reps</th><th>Easier</th><th>Harder</th></tr>${rows}</table>
  <div class="band aqua"><b>How to do it:</b> warm up 4 minutes, then go through the list top to bottom = 1 round. Rest, repeat. Finish with the cool-down. Move slowly, breathe out on the effort.</div>
  ${foot(n, t)}</section>`;
}

function build(full) {
  const t = full ? '21-Day Home Plan' : 'Free 3-Day Starter';
  let n = 1, pages = [];
  pages.push(`<section class="pg cover">
    <div class="blob" style="width:120mm;height:120mm;right:-30mm;top:20mm"></div>
    <div class="blob" style="width:60mm;height:60mm;right:40mm;top:110mm"></div>
    <div class="logo">Dolls Gym</div>
    <h1>${full ? 'The 21-Day<br>Home Plan' : 'The 3-Day<br>Home Starter'}</h1>
    <p>${full ? '20 minutes a day. No equipment. No gym membership. Glutes, core and wall Pilates you can do in your bedroom. Low impact, no jumping.' : 'Three short workouts to try the Dolls Gym method at home: glutes, core and wall Pilates. 20 minutes, no equipment.'}</p>
    <p style="margin-top:4mm"><span class="pill">No equipment</span><span class="pill">20 min</span><span class="pill">Low impact</span></p>
    <p class="small" style="color:#fff;margin-top:10mm">dollsgym.ai · for personal use only</p></section>`);

  n++;
  pages.push(`<section class="pg"><h2>Start here</h2>
    <p>This plan is built for real life: a small room, no equipment and about 20 minutes. It trains glutes and legs, core and posture, and your whole body with low-impact wall Pilates (no jumping), with walks and stretch days in between so you recover.</p>
    <h3>The rules</h3>
    <ul><li><b>Show up, don’t go hard.</b> Finishing every day beats one perfect workout.</li>
    <li><b>Form first.</b> If a move hurts (not burns, hurts), switch to the easier version or skip it.</li>
    <li><b>Rest between exercises:</b> 20–30 seconds. Between rounds: 60 seconds.</li>
    <li><b>Track it.</b> Tick the box after each day. That streak is the real program.</li></ul>
    <div class="two"><div class="band"><h3 style="margin-top:0">Warm-up · 4 min</h3><ul>${warm.map(x => `<li>${x}</li>`).join('')}</ul></div>
    <div class="band aqua"><h3 style="margin-top:0">Cool-down · 4 min</h3><ul>${cool.map(x => `<li>${x}</li>`).join('')}</ul></div></div>
    <p class="small"><b>Safety:</b> this guide is general fitness information, not medical advice. Check with a doctor before starting if you are pregnant, injured, recovering from surgery or have a heart, joint or blood-pressure condition. Stop if you feel pain, dizziness or chest discomfort.</p>
    ${foot(n, t)}</section>`);

  for (const k of ['A', 'B', 'C']) { n++; pages.push(workoutPage(k, n, t)); }

  if (full) {
    n++;
    pages.push(`<section class="pg"><h2>Your 21 days</h2>
      <div class="cal">${plan.map((k, i) => `<div class="d ${k}"><b>Day ${i + 1}</b>${label[k]}<br><span class="box"></span></div>`).join('')}</div>
      <h3>How the weeks change</h3>
      <table>${weeks.map(([a, b]) => `<tr><td style="width:32%"><b>${a}</b></td><td>${b}</td></tr>`).join('')}</table>
      <p class="small" style="margin-top:4mm">Missed a day? Don’t double up. Just continue from the day you are on.</p>
      ${foot(n, t)}</section>`);
    n++;
    pages.push(`<section class="pg"><h2>Walk, stretch, eat</h2>
      <h3>Walk days</h3><p>25 minutes at a pace where you can talk but not sing. Outside, treadmill or around the house with a podcast. Want more? Add 5 minutes each week.</p>
      <h3>Stretch / rest days</h3><p>Do the cool-down twice, slowly. Sleep counts as training.</p>
      <h3>Simple food habits (no diet needed)</h3>
      <ul><li>Protein at every meal: eggs, yogurt, chicken, fish, tofu, beans.</li>
      <li>Half the plate vegetables or fruit.</li><li>A big glass of water before each meal.</li>
      <li>Keep your favourite treats. Just plan them instead of grazing.</li></ul>
      <div class="band"><h3 style="margin-top:0">Check-in: day 1 vs day 21</h3>
      <table><tr><th></th><th>Day 1</th><th>Day 21</th></tr>
      <tr><td>Wall sit (sec)</td><td></td><td></td></tr><tr><td>Plank (sec)</td><td></td><td></td></tr>
      <tr><td>Push-ups (any version)</td><td></td><td></td></tr><tr><td>Energy, 1–10</td><td></td><td></td></tr></table></div>
      ${foot(n, t)}</section>`);
    n++;
    pages.push(`<section class="pg cover" style="justify-content:center">
      <div class="logo">Dolls Gym</div>
      <h1>You did 21 days.</h1>
      <p>Post your day-21 check-in and tag <b>@dollsgym.ai</b>. We share our favourites in Stories.</p>
      <p style="margin-top:6mm"><b>Ready for the next level?</b> The 6-Week Glute Program adds resistance bands and progressive weekly plans. Find it via the link in our bio.</p>
      </section>`);
  } else {
    n++;
    pages.push(`<section class="pg cover" style="justify-content:center">
      <div class="logo">Dolls Gym</div>
      <h1>Liked these 3 days?</h1>
      <p>The full <b>21-Day Home Plan</b> gives you the complete calendar, weekly progressions, walk and stretch days, food habits and a check-in tracker.</p>
      <p style="margin-top:6mm"><span class="pill">$1.99</span> link in bio · @dollsgym.ai</p></section>`);
  }

  return `<!DOCTYPE html><html><head><meta charset="utf-8"><title>Dolls Gym · ${t}</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;700&family=Outfit:wght@700;800&family=Yellowtail&display=swap" rel="stylesheet">
<style>${css}</style></head><body>${pages.join('')}</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  for (const [full, file] of [[true, 'DollsGym_21-Day_Home_Plan'], [false, 'DollsGym_Free_3-Day_Starter']]) {
    const html = build(full);
    const htmlPath = path.join(OUT, file + '.html');
    fs.writeFileSync(htmlPath, html);
    const page = await browser.newPage();
    await page.goto('file://' + htmlPath, { waitUntil: 'networkidle' });
    await page.pdf({ path: path.join(OUT, file + '.pdf'), format: 'A4', printBackground: true });
    console.log('built', file);
  }
  await browser.close();
})();
