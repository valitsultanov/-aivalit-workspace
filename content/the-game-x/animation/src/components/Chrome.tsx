import React from 'react';
import {AbsoluteFill, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../theme';

// Fonts are shipped inside the project so every render looks the same.
export const fontCss = `
@font-face{font-family:Montserrat;font-weight:900;src:url(${staticFile('fonts/montserrat-latin-900-normal.woff2')}) format('woff2');}
@font-face{font-family:Montserrat;font-weight:800;src:url(${staticFile('fonts/montserrat-latin-800-normal.woff2')}) format('woff2');}
@font-face{font-family:Montserrat;font-weight:600;src:url(${staticFile('fonts/montserrat-latin-600-normal.woff2')}) format('woff2');}`;

export const Background: React.FC<{accent: string}> = ({accent}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 42%, #2A1F08 0%, ${C.black} 62%)`}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% 45%, ${accent}22 0%, transparent 45%)`}} />
      {Array.from({length: 70}).map((_, i) => {
        const x = random(`x${i}`) * 1080;
        const y = (random(`y${i}`) * 1920 - f * (0.4 + random(`s${i}`) * 1.2) + 1920) % 1920;
        const r = 1 + random(`r${i}`) * 3.5;
        return <div key={i} style={{position: 'absolute', left: x, top: y, width: r, height: r, borderRadius: r, background: C.goldLight, opacity: 0.25 + random(`o${i}`) * 0.5, boxShadow: `0 0 ${r * 3}px ${C.gold}`}} />;
      })}
      <AbsoluteFill style={{boxShadow: 'inset 0 0 260px 80px #000'}} />
    </AbsoluteFill>
  );
};

// Brand lexicon: these words get the lime highlight in captions.
export const KEY = /^(game|x|mission|missions|proof|ixia|level|levels|11|33|48|111|life|media|business|real|team|producer|ai|play|playing|over|win|rating|happiness|story|show|private|move|money|fair|honest|out|alone|attention|trust|fame|famous|faster|deal|clients?)$/i;

export const Caption: React.FC<{text: string; dur: number; color: string; compact?: boolean}> = ({text, dur, color, compact}) => {
  const f = useCurrentFrame();
  const words = text.split(/\s+/);
  const per = Math.max(4, (dur - 18) / words.length);
  return (
    <div style={{position: 'absolute', left: compact ? 300 : 70, right: compact ? 60 : 70, top: compact ? 1110 : 1230, minHeight: compact ? 340 : 300, display: 'flex', flexWrap: 'wrap', alignContent: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: words.length > 12 ? 52 : words.length > 8 ? 58 : 66, lineHeight: 1.12, textTransform: 'uppercase', letterSpacing: 1}}>
      {words.map((w, i) => {
        const t = f - i * per;
        const on = interpolate(t, [0, 5], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        const clean = w.replace(/[^\w]/g, '');
        const hi = KEY.test(clean);
        return (
          <span key={i} style={{display: 'inline-block', marginRight: 18, opacity: 0.18 + on * 0.82, transform: `translateY(${(1 - on) * 18}px)`, color: hi ? color : C.white, textShadow: hi ? `0 0 24px ${color}88` : '0 4px 18px #000'}}>
            {w}
          </span>
        );
      })}
    </div>
  );
};

export const TopBar: React.FC<{id: string; title: string; progress: number; ticks: number[]}> = ({id, title, progress, ticks}) => (
  <div style={{position: 'absolute', top: 90, left: 70, right: 70, fontFamily: FONT}}>
    <div style={{display: 'flex', justifyContent: 'space-between', color: C.gold, fontWeight: 800, fontSize: 30, letterSpacing: 4}}>
      <span>
        THE GAME <span style={{color: C.lime}}>X</span>
      </span>
      <span style={{opacity: 0.6}}>{id}</span>
    </div>
    <div style={{marginTop: 18, height: 8, background: '#1D1D1D', borderRadius: 4, position: 'relative'}}>
      <div style={{width: `${progress * 100}%`, height: 8, borderRadius: 4, background: `linear-gradient(90deg, ${C.gold}, ${C.lime})`, boxShadow: `0 0 14px ${C.lime}`}} />
      {ticks.map((t, i) => (
        <div key={i} style={{position: 'absolute', left: `${t * 100}%`, top: -4, width: 4, height: 16, background: progress >= t ? C.lime : '#444'}} />
      ))}
    </div>
    <div style={{marginTop: 16, color: C.white, opacity: 0.55, fontWeight: 600, fontSize: 28, letterSpacing: 2, textTransform: 'uppercase'}}>{title}</div>
  </div>
);

export const Hook: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 10, mass: 0.5}});
  const glitch = f < 8 ? (random(`g${f}`) - 0.5) * 30 : 0;
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: 760, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: text.length > 30 ? 92 : 118, lineHeight: 1.02, color: C.white, textTransform: 'uppercase', transform: `scale(${0.6 + s * 0.4}) translateX(${glitch}px)`, textShadow: `0 0 40px ${C.lime}66, 4px 0 0 ${C.lime}${f < 8 ? 'cc' : '00'}`}}>
      {text}
    </div>
  );
};

export const Medallion: React.FC<{size?: number}> = ({size = 460}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 12}});
  const spin = interpolate(f, [0, 40], [180, 0], {extrapolateRight: 'clamp'});
  return (
    <svg width={size} height={size} viewBox="0 0 400 400" style={{transform: `scale(${s}) rotateY(${spin}deg)`}}>
      <defs>
        <linearGradient id="med-gold" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={C.goldLight} />
          <stop offset="0.5" stopColor={C.gold} />
          <stop offset="1" stopColor={C.goldDark} />
        </linearGradient>
        <path id="med-arc" d="M200,200 m-150,0 a150,150 0 1,1 300,0 a150,150 0 1,1 -300,0" />
      </defs>
      <circle cx="200" cy="200" r="190" fill="url(#med-gold)" />
      <circle cx="200" cy="200" r="172" fill="#0B0B0B" />
      <circle cx="200" cy="200" r="124" fill="none" stroke={C.gold} strokeWidth="4" />
      <text style={{fontFamily: FONT, fontWeight: 900, fontSize: 22, fill: C.gold, letterSpacing: 1.5}}>
        <textPath href="#med-arc">THE GAME X · LIFE IS A GAME · THE GAME X · LIFE IS A GAME ·</textPath>
      </text>
      <g transform="translate(200 200)" style={{filter: `drop-shadow(0 0 18px ${C.lime})`}}>
        <rect x="-22" y="-92" width="44" height="184" rx="8" fill={C.lime} transform="rotate(35)" />
        <rect x="-22" y="-92" width="44" height="184" rx="8" fill={C.lime} transform="rotate(-35)" />
      </g>
    </svg>
  );
};

export const EndCard: React.FC<{cta: string; comment: string}> = ({cta, comment}) => {
  const f = useCurrentFrame();
  const fade = interpolate(f, [18, 32], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{alignItems: 'center', fontFamily: FONT, textAlign: 'center'}}>
      <div style={{marginTop: 330}}>
        <Medallion />
      </div>
      <div style={{marginTop: 40, fontWeight: 900, fontSize: 96, color: C.white, letterSpacing: 2}}>
        THE GAME <span style={{color: C.lime}}>X</span>
      </div>
      <div style={{fontWeight: 600, fontSize: 34, color: C.gold, letterSpacing: 14, marginTop: 6}}>LIFE IS A GAME</div>
      <div style={{opacity: fade, display: 'flex', gap: 18, marginTop: 34, justifyContent: 'center'}}>
        {['10 MISSIONS', 'REAL PROOF', 'TEAM + AI'].map((t) => (
          <div key={t} style={{border: `3px solid ${C.gold}`, borderRadius: 40, padding: '10px 22px', fontWeight: 800, fontSize: 30, color: C.white, letterSpacing: 2}}>{t}</div>
        ))}
      </div>
      <div style={{opacity: fade, marginTop: 50, marginLeft: 80, marginRight: 80, fontWeight: 900, fontSize: 54, color: C.lime, lineHeight: 1.15, textTransform: 'uppercase'}}>{cta}</div>
      <div style={{opacity: fade, marginTop: 50, marginLeft: 90, marginRight: 90, fontWeight: 700, fontSize: 44, color: C.white, lineHeight: 1.3}}>
        <span style={{color: C.gold}}>COMMENT ↓ </span>
        {comment}
      </div>
    </AbsoluteFill>
  );
};

// Open/closed loop marker (dopamine loop made visible): "?" line opens it, the answer closes it.
export const LoopMark: React.FC<{state: 'open' | 'closed' | 'none'}> = ({state}) => {
  const f = useCurrentFrame();
  if (state === 'none') return null;
  const close = state === 'closed' ? interpolate(f, [4, 16], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  const r = 46;
  const len = 2 * Math.PI * r;
  const shown = len * (0.72 + 0.28 * close);
  return (
    <svg width="130" height="130" viewBox="0 0 120 120" style={{position: 'absolute', right: 70, top: 400, transform: `rotate(${state === 'open' ? f * 2 : 0}deg)`}}>
      <circle cx="60" cy="60" r={r} fill="none" stroke={C.lime} strokeWidth="10" strokeLinecap="round" strokeDasharray={`${shown} ${len}`} style={{filter: `drop-shadow(0 0 10px ${C.lime})`}} />
      <text x="60" y="78" textAnchor="middle" transform={`rotate(${state === 'open' ? -f * 2 : 0} 60 60)`} style={{fontFamily: FONT, fontWeight: 900, fontSize: 52, fill: C.white}}>
        {close > 0.5 ? '✓' : '?'}
      </text>
    </svg>
  );
};

// Word bomb: the key word of a hero-only line, huge and outlined behind the mascot.
export const pickWord = (vo: string) => {
  const ws = vo.replace(/[^\w\s'-]/g, ' ').split(/\s+/).filter(Boolean);
  const key = ws.find((w) => KEY.test(w) && w.length > 1);
  if (key) return key.toUpperCase();
  return [...ws].sort((a, b) => b.length - a.length)[0]?.toUpperCase() ?? '';
};
export const BigWord: React.FC<{word: string; color: string}> = ({word, color}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 12], [1.25, 1], {extrapolateRight: 'clamp'});
  const size = word.length > 8 ? 150 : word.length > 5 ? 200 : 260;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 560, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: size, color: 'transparent', WebkitTextStroke: `4px ${color}`, opacity: 0.38, transform: `scale(${s})`, letterSpacing: 4}}>
      {word}
    </div>
  );
};

// Type slam: alternate layout for back-to-back hero lines — the key word, solid and huge.
export const SlamWord: React.FC<{word: string; color: string}> = ({word, color}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 7, 11], [2.2, 0.94, 1], {extrapolateRight: 'clamp'});
  const bar = interpolate(f, [8, 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const size = word.length > 9 ? 130 : word.length > 6 ? 170 : word.length > 4 ? 220 : 280;
  return (
    <div style={{position: 'absolute', left: 40, right: 40, top: 480, height: 420, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: FONT}}>
      <div style={{fontWeight: 900, fontSize: size, color: C.white, letterSpacing: 2, lineHeight: 1, transform: `scale(${s})`, textShadow: `0 0 50px ${color}88, 6px 6px 0 ${color}`}}>{word}</div>
      <div style={{marginTop: 30, height: 14, width: `${bar * 70}%`, background: color, borderRadius: 7, boxShadow: `0 0 30px ${color}`}} />
    </div>
  );
};
