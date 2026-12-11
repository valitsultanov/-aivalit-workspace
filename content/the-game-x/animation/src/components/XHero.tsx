import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, Form} from '../theme';

// X-Hero mascot: gold helmet with fin, black visor, angular lime eyes, lime X on chest.
// One character, many forms. Pure SVG so every video renders it identically.
export const XHero: React.FC<{form: Form; size?: number; mood?: 'idle' | 'happy' | 'shock'; delay?: number}> = ({
  form,
  size = 520,
  mood = 'idle',
  delay = 0,
}) => {
  const f = useCurrentFrame() - delay;
  const {fps} = useVideoConfig();
  const pop = spring({frame: f, fps, config: {damping: 12, mass: 0.6}});
  const bob = Math.sin(f / 9) * 8;
  const sway = Math.sin(f / 13) * 6;
  const blink = f % 96 < 4 ? 0.15 : 1;
  const eyeGlow = 0.7 + 0.3 * Math.sin(f / 6);
  const id = `xh-${form}`;
  const jump = mood === 'happy' ? Math.abs(Math.sin(f / 5)) * -26 : 0;
  const shake = mood === 'shock' ? Math.sin(f * 2.2) * 5 : 0;

  return (
    <svg
      width={size}
      height={size * 1.3}
      viewBox="0 0 400 520"
      style={{overflow: 'visible', transform: `translateY(${bob + jump}px) translateX(${shake}px) scale(${pop})`}}
    >
      <defs>
        <linearGradient id={`${id}-gold`} x1="0" y1="0" x2="0.4" y2="1">
          <stop offset="0" stopColor={C.goldLight} />
          <stop offset="0.5" stopColor={C.gold} />
          <stop offset="1" stopColor={C.goldDark} />
        </linearGradient>
        <radialGradient id={`${id}-visor`} cx="0.4" cy="0.3" r="0.8">
          <stop offset="0" stopColor="#2A2A2A" />
          <stop offset="1" stopColor="#020202" />
        </radialGradient>
        <filter id={`${id}-glow`} x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation="6" result="b" />
          <feMerge>
            <feMergeNode in="b" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
      </defs>

      {/* aura */}
      <ellipse cx="200" cy="300" rx="190" ry="230" fill={form === 'GOD' ? C.goldLight : C.lime} opacity={form === 'GOD' ? 0.18 : 0.06} />

      {form === 'GOD' && (
        <g opacity={0.95} filter={`url(#${id}-glow)`}>
          <path d="M150 300 C 40 230, 0 150, 10 90 C 60 150, 100 170, 150 250 Z" fill={`url(#${id}-gold)`} transform={`rotate(${sway} 150 280)`} />
          <path d="M250 300 C 360 230, 400 150, 390 90 C 340 150, 300 170, 250 250 Z" fill={`url(#${id}-gold)`} transform={`rotate(${-sway} 250 280)`} />
          <ellipse cx="200" cy="38" rx="70" ry="14" fill="none" stroke={C.goldLight} strokeWidth="7" />
        </g>
      )}
      {form === 'ATHLETE' &&
        [0, 1, 2].map((i) => (
          <rect key={i} x={-60 - i * 30} y={250 + i * 40} width={110} height={8} rx={4} fill={C.lime} opacity={0.5 - i * 0.12} transform={`translate(${(f * 6 + i * 40) % 60} 0)`} />
        ))}
      {form === 'AI' &&
        [
          [-40, 150, -8],
          [330, 120, 8],
          [-20, 330, -5],
        ].map(([x, y, r], i) => (
          <g key={i} transform={`translate(${x} ${y + Math.sin(f / 10 + i) * 8}) rotate(${r})`} opacity={0.85}>
            <rect width="110" height="72" rx="8" fill="rgba(62,230,255,0.12)" stroke={C.cyan} strokeWidth="3" />
            <rect x="12" y="14" width="60" height="6" rx="3" fill={C.cyan} />
            <rect x="12" y="30" width="86" height="6" rx="3" fill={C.cyan} opacity={0.6} />
            <rect x="12" y="46" width={30 + ((f * 2 + i * 20) % 56)} height="6" rx="3" fill={C.lime} />
          </g>
        ))}

      {/* legs */}
      <rect x="150" y="390" width="42" height="80" rx="18" fill={form === 'BUSINESS' || form === 'ATHLETE' ? '#111' : `url(#${id}-gold)`} />
      <rect x="208" y="390" width="42" height="80" rx="18" fill={form === 'BUSINESS' || form === 'ATHLETE' ? '#111' : `url(#${id}-gold)`} />
      {form === 'ATHLETE' && (
        <>
          <rect x="166" y="395" width="8" height="70" fill={C.lime} />
          <rect x="226" y="395" width="8" height="70" fill={C.lime} />
        </>
      )}
      <ellipse cx="168" cy="475" rx="34" ry="16" fill={form === 'ATHLETE' ? C.lime : '#111'} />
      <ellipse cx="232" cy="475" rx="34" ry="16" fill={form === 'ATHLETE' ? C.lime : '#111'} />
      {form === 'BOXER' && <rect x="140" y="370" width="120" height="50" rx="14" fill="#111" stroke={C.lime} strokeWidth="6" />}

      {/* arms */}
      <g transform={`rotate(${sway} 130 300)`}>
        <rect x="80" y="285" width="50" height="95" rx="24" fill={form === 'BUSINESS' ? '#111' : `url(#${id}-gold)`} />
        {form === 'BOXER' ? <circle cx="100" cy="390" r="40" fill={C.lime} /> : <circle cx="105" cy="385" r="22" fill={`url(#${id}-gold)`} />}
      </g>
      <g transform={`rotate(${-sway} 270 300)`}>
        <rect x="270" y="285" width="50" height="95" rx="24" fill={form === 'BUSINESS' ? '#111' : `url(#${id}-gold)`} />
        {form === 'BOXER' ? <circle cx="300" cy="390" r="40" fill={C.lime} /> : <circle cx="295" cy="385" r="22" fill={`url(#${id}-gold)`} />}
        {form === 'BUSINESS' && (
          <g transform="translate(268 395)">
            <rect width="70" height="52" rx="6" fill="#111" stroke={C.gold} strokeWidth="4" />
            <rect x="24" y="-10" width="22" height="12" rx="3" fill="none" stroke={C.gold} strokeWidth="4" />
          </g>
        )}
      </g>

      {/* torso */}
      <rect x="128" y="265" width="144" height="140" rx="48" fill={`url(#${id}-gold)`} />
      {form === 'KARATE' && (
        <>
          <rect x="128" y="265" width="144" height="140" rx="48" fill="#F2F2F2" />
          <path d="M160 268 L200 340 L240 268" stroke="#CFCFCF" strokeWidth="8" fill="none" />
          <rect x="128" y="352" width="144" height="16" fill="#111" />
        </>
      )}
      {form === 'BUSINESS' && (
        <>
          <rect x="128" y="265" width="144" height="140" rx="48" fill="#111" />
          <path d="M165 268 L200 330 L235 268" stroke={C.gold} strokeWidth="5" fill="none" />
        </>
      )}
      {form === 'ATHLETE' && <rect x="128" y="265" width="144" height="140" rx="48" fill="#111" />}
      <circle cx="200" cy="330" r="34" fill="#0A0A0A" />
      <g filter={`url(#${id}-glow)`} opacity={eyeGlow}>
        <rect x="184" y="304" width="32" height="54" rx="5" fill={C.lime} transform="rotate(35 200 331)" />
        <rect x="184" y="304" width="32" height="54" rx="5" fill={C.lime} transform="rotate(-35 200 331)" />
      </g>

      {/* head */}
      <g transform={`rotate(${sway * 0.4} 200 180)`}>
        <polygon points="165,82 195,12 212,70 250,30 238,100" fill={`url(#${id}-gold)`} />
        <circle cx="80" cy="180" r="24" fill={`url(#${id}-gold)`} />
        <circle cx="320" cy="180" r="24" fill={`url(#${id}-gold)`} />
        <ellipse cx="200" cy="170" rx="122" ry="112" fill={`url(#${id}-gold)`} />
        <ellipse cx="200" cy="186" rx="92" ry="74" fill={`url(#${id}-visor)`} />
        <ellipse cx="170" cy="150" rx="30" ry="12" fill="#fff" opacity={0.08} />
        {form === 'KARATE' && (
          <>
            <rect x="80" y="112" width="240" height="22" fill="#111" />
            <path d="M310 120 L360 150 M310 126 L350 170" stroke="#111" strokeWidth="12" strokeLinecap="round" />
          </>
        )}
        <g filter={`url(#${id}-glow)`} opacity={eyeGlow} transform={`translate(0 ${190 * (1 - blink)}) scale(1 ${blink})`}>
          <polygon points="128,168 186,188 178,214 134,198" fill={C.lime} transform={mood === 'shock' ? 'translate(200 190) scale(1.18) translate(-200 -190)' : undefined} />
          <polygon points="272,168 214,188 222,214 266,198" fill={C.lime} transform={mood === 'shock' ? 'translate(200 190) scale(1.18) translate(-200 -190)' : undefined} />
        </g>
        {form === 'BUSINESS' && <rect x="118" y="164" width="164" height="44" rx="14" fill="#000" stroke={C.gold} strokeWidth="5" opacity={0.92} />}
        {form === 'AI' && <rect x="110" y="166" width="180" height="40" rx="10" fill="rgba(62,230,255,0.28)" stroke={C.cyan} strokeWidth="4" />}
      </g>
    </svg>
  );
};
