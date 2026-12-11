import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../theme';

// Parametric scenes: each one is filled with the exact words / numbers of its script line,
// so no two lines look the same even though the visual language stays one.
export type SceneSpec = {
  type: 'viewer' | 'cross' | 'stat' | 'button' | 'versus' | 'steps' | 'quote' | 'list' | 'bars';
  text?: string;
  sub?: string;
  items?: string[];
  a?: string;
  b?: string;
  n?: number;
  k?: number;
  bad?: boolean;
};

const useSpring = (delay = 0, damping = 12) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: {damping, mass: 0.7}});
};
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const box: React.CSSProperties = {position: 'absolute', left: 60, right: 60, top: 0, bottom: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: FONT};
const fit = (t: string, big: number, small: number, max = 10) => (t.length > max * 2 ? small : t.length > max ? (big + small) / 2 : big);

// A comment from the viewer: the question the audience is already thinking, as a social comment.
const Viewer: React.FC<{text: string; accent: string}> = ({text, accent}) => {
  const f = useCurrentFrame();
  const s = useSpring(0, 14);
  const typed = Math.floor(interpolate(f, [12, 12 + text.length * 1.1], [0, text.length], clamp));
  const dots = f < 12;
  const heart = useSpring(24 + text.length * 1.1, 8);
  return (
    <div style={box}>
      <div style={{transform: `translateY(${(1 - s) * 120}px) scale(${0.85 + s * 0.15})`, opacity: s, width: 900, background: '#141418', border: `3px solid ${accent}66`, borderRadius: 48, padding: '40px 46px', boxShadow: `0 30px 80px #000, 0 0 60px ${accent}22`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 24}}>
          <div style={{width: 96, height: 96, borderRadius: 48, background: `linear-gradient(135deg, ${accent}, ${C.gold})`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 900, fontSize: 56, color: C.black}}>?</div>
          <div>
            <div style={{fontWeight: 800, fontSize: 38, color: C.white}}>you</div>
            <div style={{fontWeight: 600, fontSize: 28, color: C.grey}}>just now · reply</div>
          </div>
        </div>
        <div style={{marginTop: 30, minHeight: 90, fontWeight: 800, fontSize: fit(text, 70, 54, 22), lineHeight: 1.15, color: C.white}}>
          {dots ? <span style={{color: C.grey, letterSpacing: 10}}>{'•'.repeat(1 + (Math.floor(f / 4) % 3))}</span> : text.slice(0, typed)}
          {!dots && typed < text.length && <span style={{color: accent}}>|</span>}
        </div>
        <div style={{marginTop: 24, display: 'flex', gap: 40, fontWeight: 700, fontSize: 30, color: C.grey}}>
          <span style={{color: heart > 0.5 ? C.red : C.grey, transform: `scale(${1 + Math.sin(heart * Math.PI) * 0.6})`, display: 'inline-block'}}>♥</span>
          <span>Reply</span>
          <span>Share</span>
        </div>
      </div>
    </div>
  );
};

// A word / object that the line rejects: stamped big, then struck through.
const Cross: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const s = useSpring(0, 10);
  const strike = interpolate(f, [16, 26], [0, 1], clamp);
  const shake = f > 26 && f < 34 ? Math.sin(f * 3) * 10 : 0;
  const size = fit(text, 170, 96, 7);
  return (
    <div style={box}>
      <div style={{position: 'relative', transform: `scale(${0.6 + s * 0.4}) translateX(${shake}px)`, padding: '20px 40px', border: `6px solid ${C.white}${strike > 0.9 ? '55' : 'ff'}`, borderRadius: 30}}>
        <div style={{fontWeight: 900, fontSize: size, color: C.white, opacity: 1 - strike * 0.55, letterSpacing: 4, textAlign: 'center', lineHeight: 1.05}}>{text}</div>
        <div style={{position: 'absolute', left: -30, top: '50%', height: 22, width: `calc(${strike * 100}% + 60px)`, background: C.red, borderRadius: 11, transform: 'rotate(-8deg)', boxShadow: `0 0 30px ${C.red}`}} />
      </div>
      <div style={{marginTop: 50, fontWeight: 900, fontSize: 120, color: C.red, opacity: strike, transform: `scale(${0.5 + strike * 0.5})`}}>✕</div>
    </div>
  );
};

// A number, formula or key phrase as a neon sign. Whole numbers count up.
const Stat: React.FC<{text: string; sub?: string; accent: string}> = ({text, sub, accent}) => {
  const f = useCurrentFrame();
  const s = useSpring(0, 9);
  const num = /^\d{1,4}$/.test(text) ? parseInt(text, 10) : null;
  const shown = num !== null ? String(Math.round(interpolate(f, [4, 26], [0, num], clamp))) : text;
  const flick = f < 10 && f % 3 === 0 ? 0.4 : 1;
  const size = fit(text, 230, 120, 5);
  return (
    <div style={box}>
      <div style={{transform: `scale(${0.5 + s * 0.5})`, opacity: flick, fontWeight: 900, fontSize: size, color: C.white, textAlign: 'center', lineHeight: 1, letterSpacing: 4, textShadow: `0 0 20px ${accent}, 0 0 60px ${accent}, 0 0 120px ${accent}88`, WebkitTextStroke: `3px ${accent}`}}>{shown}</div>
      {sub && <div style={{marginTop: 40, fontWeight: 800, fontSize: 48, color: C.gold, letterSpacing: 8, opacity: interpolate(f, [14, 24], [0, 1], clamp)}}>{sub}</div>}
    </div>
  );
};

// A UI button that gets pressed.
const Button: React.FC<{text: string; accent: string}> = ({text, accent}) => {
  const f = useCurrentFrame();
  const s = useSpring(0, 12);
  const press = f > 26 && f < 32 ? 0.92 : 1;
  const ripple = interpolate(f, [28, 48], [0, 1], clamp);
  const cx = interpolate(f, [8, 26], [380, 40], clamp);
  return (
    <div style={box}>
      <div style={{position: 'relative', transform: `scale(${s * press})`}}>
        <div style={{padding: '46px 70px', borderRadius: 80, background: f > 28 ? accent : '#141418', border: `5px solid ${accent}`, fontWeight: 900, fontSize: fit(text, 64, 46, 16), color: f > 28 ? C.black : C.white, textAlign: 'center', letterSpacing: 2, boxShadow: `0 0 ${40 + ripple * 80}px ${accent}88`}}>{text}</div>
        <div style={{position: 'absolute', left: '50%', top: '50%', width: 400, height: 400, marginLeft: -200, marginTop: -200, borderRadius: 200, border: `6px solid ${accent}`, opacity: ripple > 0 ? 1 - ripple : 0, transform: `scale(${ripple * 1.6})`}} />
        <div style={{position: 'absolute', left: `calc(50% + ${cx}px)`, top: `calc(50% + ${cx * 0.4}px)`, fontSize: 90}}>👆</div>
      </div>
    </div>
  );
};

// Two options stacked: the first fades, the second wins.
const Versus: React.FC<{a: string; b: string; accent: string}> = ({a, b, accent}) => {
  const f = useCurrentFrame();
  const sa = useSpring(0, 12);
  const sb = useSpring(10, 12);
  const win = interpolate(f, [26, 36], [0, 1], clamp);
  const card = (t: string, s: number, side: number, glow: boolean): React.CSSProperties => ({
    width: 860, minHeight: 210, borderRadius: 36, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '20px 40px',
    background: glow ? '#1A1F0A' : '#141418', border: `5px solid ${glow ? accent : '#444'}`,
    fontWeight: 900, fontSize: fit(t, 92, 58, 10), color: glow ? C.white : `rgba(245,245,245,${1 - win * 0.55})`, lineHeight: 1.08, letterSpacing: 2,
    transform: `translateX(${(1 - s) * side * 500}px) scale(${glow ? 1 + win * 0.05 : 1 - win * 0.08})`, opacity: s,
    boxShadow: glow ? `0 0 ${win * 90}px ${accent}` : 'none',
  });
  return (
    <div style={{...box, gap: 0}}>
      <div style={card(a, sa, -1, false)}>{a}</div>
      <div style={{width: 130, height: 130, margin: '-22px 0', borderRadius: 65, background: C.gold, display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 900, fontSize: 52, color: C.black, zIndex: 2, transform: `scale(${sb}) rotate(${(1 - sb) * 180}deg)`, boxShadow: '0 0 0 10px #07070A'}}>VS</div>
      <div style={card(b, sb, 1, true)}>{b}</div>
    </div>
  );
};

// A path of N steps; step k lights up.
const Steps: React.FC<{n: number; k: number; text?: string; accent: string}> = ({n, k, text, accent}) => {
  const f = useCurrentFrame();
  const gap = 860 / Math.max(1, n - 1);
  return (
    <div style={box}>
      <svg width="960" height="420" viewBox="0 0 960 420" style={{overflow: 'visible'}}>
        <line x1="50" y1="200" x2={50 + gap * (n - 1)} y2="200" stroke="#333" strokeWidth="10" strokeDasharray="4 18" strokeLinecap="round" />
        <line x1="50" y1="200" x2={50 + gap * (k - 1) * interpolate(f, [4, 4 + k * 6], [0, 1], clamp)} y2="200" stroke={accent} strokeWidth="10" strokeLinecap="round" />
        {Array.from({length: n}).map((_, i) => {
          const on = i < k && f > 4 + (i + 1) * 6;
          const cur = i === k - 1;
          const r = cur ? 62 + Math.sin(f / 4) * 4 : 44;
          return (
            <g key={i} transform={`translate(${50 + gap * i} 200)`}>
              <circle r={r} fill={on ? (cur ? accent : C.gold) : '#141418'} stroke={on ? accent : '#555'} strokeWidth="6" style={{filter: cur && on ? `drop-shadow(0 0 24px ${accent})` : 'none'}} />
              <text y="16" textAnchor="middle" style={{fontFamily: FONT, fontWeight: 900, fontSize: cur ? 52 : 40, fill: on ? C.black : C.grey}}>{i + 1}</text>
            </g>
          );
        })}
      </svg>
      {text && <div style={{marginTop: 10, fontWeight: 900, fontSize: fit(text, 84, 56, 10), color: C.white, letterSpacing: 4, textAlign: 'center', opacity: interpolate(f, [k * 6 + 6, k * 6 + 16], [0, 1], clamp)}}>{text}</div>}
    </div>
  );
};

// Something people say: a big quote card.
const Quote: React.FC<{text: string; sub?: string; accent: string}> = ({text, sub, accent}) => {
  const f = useCurrentFrame();
  const s = useSpring(0, 13);
  const words = text.split(' ');
  const shown = Math.ceil(interpolate(f, [6, 6 + words.length * 3], [0, words.length], clamp));
  return (
    <div style={box}>
      <div style={{transform: `rotate(${-3 + s * 1.5}deg) scale(${0.8 + s * 0.2})`, opacity: s, background: '#F5F5F5', color: C.black, borderRadius: 40, padding: '70px 60px 60px', width: 900, position: 'relative', boxShadow: `14px 14px 0 ${accent}`}}>
        <div style={{position: 'absolute', top: -70, left: 40, fontSize: 220, fontWeight: 900, color: C.gold, lineHeight: 1}}>“</div>
        <div style={{fontWeight: 900, fontSize: fit(text, 74, 52, 28), lineHeight: 1.12}}>{words.slice(0, shown).join(' ')}</div>
        {sub && <div style={{marginTop: 24, fontWeight: 700, fontSize: 32, color: '#555'}}>— {sub}</div>}
      </div>
    </div>
  );
};

// Short beats stacked one by one (crossed when the line rejects them).
const List: React.FC<{items: string[]; bad?: boolean; accent: string; dur: number}> = ({items, bad, accent, dur}) => {
  const f = useCurrentFrame();
  const step = Math.max(8, Math.min(20, (dur - 20) / items.length));
  return (
    <div style={{...box, alignItems: 'stretch', gap: 26, left: 120, right: 120}}>
      {items.map((t, i) => {
        const p = interpolate(f, [i * step, i * step + 8], [0, 1], clamp);
        const neg = bad || /^(no|not|fake|zero|never|rented|borrowed|bought|without)\b/i.test(t);
        const x = neg ? interpolate(f, [i * step + 10, i * step + 16], [0, 1], clamp) : 0;
        return (
          <div key={i} style={{opacity: p, transform: `translateX(${(1 - p) * -200}px)`, display: 'flex', alignItems: 'center', gap: 30, background: '#141418', border: `4px solid ${neg ? '#444' : accent}`, borderRadius: 28, padding: '26px 34px'}}>
            <div style={{width: 70, height: 70, borderRadius: 35, flexShrink: 0, background: neg ? C.red : accent, display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 900, fontSize: 44, color: C.black, transform: `scale(${neg ? x : p})`}}>{neg ? '✕' : '✓'}</div>
            <div style={{position: 'relative', fontWeight: 900, fontSize: fit(t, 60, 44, 16), color: C.white, opacity: 1 - x * 0.45, textTransform: 'uppercase'}}>
              {t}
              {neg && <div style={{position: 'absolute', left: 0, top: '52%', height: 8, width: `${x * 100}%`, background: C.red}} />}
            </div>
          </div>
        );
      })}
    </div>
  );
};

// N bars; one (k) stays low — the weak spot.
const Bars: React.FC<{items: string[]; k: number; accent: string}> = ({items, k, accent}) => {
  const f = useCurrentFrame();
  return (
    <div style={{...box, flexDirection: 'row', alignItems: 'flex-end', gap: 50, top: 80, bottom: 80}}>
      {items.map((t, i) => {
        const low = i === k;
        const h = interpolate(f, [4 + i * 5, 22 + i * 5], [0, low ? 120 : 420 - i * 30], clamp);
        return (
          <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 20}}>
            <div style={{width: 200, height: h, borderRadius: 24, background: low ? C.red : [C.lime, C.cyan, C.gold][i % 3], boxShadow: low && f > 30 ? `0 0 ${20 + Math.sin(f / 3) * 20}px ${C.red}` : 'none'}} />
            <div style={{fontWeight: 900, fontSize: 40, color: low ? C.red : C.white, letterSpacing: 3}}>{t}</div>
          </div>
        );
      })}
    </div>
  );
};

export const Scene: React.FC<{spec: SceneSpec; accent: string; dur: number}> = ({spec, accent, dur}) => {
  switch (spec.type) {
    case 'viewer': return <Viewer text={spec.text ?? ''} accent={accent} />;
    case 'cross': return <Cross text={spec.text ?? ''} />;
    case 'stat': return <Stat text={spec.text ?? ''} sub={spec.sub} accent={accent} />;
    case 'button': return <Button text={spec.text ?? ''} accent={accent} />;
    case 'versus': return <Versus a={spec.a ?? ''} b={spec.b ?? ''} accent={accent} />;
    case 'steps': return <Steps n={spec.n ?? 4} k={spec.k ?? 1} text={spec.text} accent={accent} />;
    case 'quote': return <Quote text={spec.text ?? ''} sub={spec.sub} accent={accent} />;
    case 'list': return <List items={spec.items ?? []} bad={spec.bad} accent={accent} dur={dur} />;
    case 'bars': return <Bars items={spec.items ?? ['LIFE', 'MEDIA', 'BUSINESS']} k={spec.k ?? 0} accent={accent} />;
    default: return null;
  }
};
