import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT} from '../theme';

// Prop library: one visual object per script line (picked by build.py from the VISUAL column).
const useIn = (delay = 0) => {
  const f = useCurrentFrame() - delay;
  const {fps} = useVideoConfig();
  return {f, s: spring({frame: f, fps, config: {damping: 13, mass: 0.7}})};
};
const txt = (size: number, color: string = C.white, weight = 900): React.CSSProperties => ({
  fontFamily: FONT, fontWeight: weight, fontSize: size, fill: color, letterSpacing: 2,
} as React.CSSProperties);

export const Ixia: React.FC<{size?: number}> = ({size = 560}) => {
  const {f, s} = useIn();
  return (
    <svg width={size} height={size} viewBox="0 0 400 400" style={{transform: `scale(${s})`, overflow: 'visible'}}>
      <defs>
        <radialGradient id="ixia-core">
          <stop offset="0" stopColor="#F4FFD0" />
          <stop offset="0.35" stopColor={C.lime} />
          <stop offset="1" stopColor={C.lime} stopOpacity="0" />
        </radialGradient>
      </defs>
      <circle cx="200" cy="200" r={150 + Math.sin(f / 8) * 8} fill="url(#ixia-core)" opacity={0.55} />
      <circle cx="200" cy="200" r="150" fill="none" stroke={C.gold} strokeWidth="8" strokeDasharray="30 12" transform={`rotate(${f * 1.5} 200 200)`} />
      <circle cx="200" cy="200" r="118" fill="#050505" />
      {Array.from({length: 13}).map((_, i) => {
        const h = 16 + Math.abs(Math.sin(f / 4 + i * 0.7)) * 70 * (1 - Math.abs(i - 6) / 8);
        return <rect key={i} x={122 + i * 12} y={200 - h / 2} width={7} height={h} rx={3.5} fill={C.lime} />;
      })}
      <text x="200" y="372" textAnchor="middle" style={txt(40, C.lime)}>IXIA</text>
    </svg>
  );
};

const Card: React.FC<{n: number}> = ({n}) => {
  const {f, s} = useIn();
  return (
    <svg width="420" height="560" viewBox="0 0 300 400" style={{transform: `rotate(${interpolate(s, [0, 1], [-25, -4])}deg) scale(${s})`}}>
      <rect x="6" y="6" width="288" height="388" rx="24" fill={C.ink} stroke={C.gold} strokeWidth="6" />
      <rect x="22" y="22" width="256" height="356" rx="16" fill="none" stroke={C.gold} strokeOpacity={0.3} strokeWidth="2" />
      <text x="150" y="120" textAnchor="middle" style={txt(34, C.gold)}>MISSION</text>
      <text x="150" y="250" textAnchor="middle" style={txt(130, C.lime)}>{String(n).padStart(2, '0')}</text>
      <rect x="60" y="300" width={interpolate(f, [10, 40], [0, 180], {extrapolateRight: 'clamp', extrapolateLeft: 'clamp'})} height="10" rx="5" fill={C.lime} />
    </svg>
  );
};

const Proof: React.FC = () => {
  const {s} = useIn(6);
  return (
    <svg width="520" height="520" viewBox="0 0 400 400" style={{transform: `scale(${interpolate(s, [0, 1], [2.2, 1])}) rotate(-12deg)`, opacity: Math.min(1, s * 2)}}>
      <circle cx="200" cy="200" r="170" fill="none" stroke={C.lime} strokeWidth="14" />
      <circle cx="200" cy="200" r="146" fill="none" stroke={C.lime} strokeWidth="4" />
      <path d="M130 200 L180 250 L280 140" stroke={C.lime} strokeWidth="26" fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <text x="200" y="330" textAnchor="middle" style={txt(48, C.lime)}>PROOF</text>
    </svg>
  );
};

const Ladder: React.FC = () => {
  const {f} = useIn();
  const lit = Math.min(11, Math.floor(f / 4));
  return (
    <svg width="760" height="640" viewBox="0 0 760 640">
      {Array.from({length: 11}).map((_, i) => {
        const x = 20 + i * 62;
        const h = 40 + i * 50;
        const locked = i >= 7;
        return (
          <g key={i}>
            <rect x={x} y={620 - h} width="56" height={h} rx="6" fill={i < lit ? (locked ? C.gold : C.lime) : '#1A1A1A'} opacity={locked ? 0.85 : 1} />
            <text x={x + 28} y={610} textAnchor="middle" style={txt(26, '#000')}>{i + 1}</text>
          </g>
        );
      })}
      <rect x={20 + 7 * 62 - 10} y="40" width="8" height="580" fill={C.gold} />
      <g transform={`translate(${20 + 7 * 62 - 34} 20)`}>
        <rect width="56" height="46" rx="8" fill={C.gold} />
        <path d="M12 0 V-14 a16 16 0 0 1 32 0 V0" stroke={C.gold} strokeWidth="8" fill="none" />
      </g>
    </svg>
  );
};

const Ring: React.FC<{label: string}> = ({label}) => {
  const {f, s} = useIn();
  const p = interpolate(f, [0, 50], [0, 1], {extrapolateRight: 'clamp'});
  const r = 190;
  const len = 2 * Math.PI * r;
  return (
    <svg width="560" height="560" viewBox="0 0 440 440" style={{transform: `scale(${s})`}}>
      <circle cx="220" cy="220" r={r} fill="none" stroke="#1C1C1C" strokeWidth="26" />
      <circle cx="220" cy="220" r={r} fill="none" stroke={C.lime} strokeWidth="26" strokeLinecap="round" strokeDasharray={`${len * p} ${len}`} transform="rotate(-90 220 220)" />
      <text x="220" y="262" textAnchor="middle" style={txt(label.length > 3 ? 90 : 140, C.white)}>{label}</text>
      <text x="220" y="320" textAnchor="middle" style={txt(30, C.gold, 800)}>{label === '48H' ? 'NO MOVE' : 'DAYS'}</text>
    </svg>
  );
};

const GameOver: React.FC = () => {
  const {f} = useIn();
  const burst = interpolate(f, [25, 45], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <svg width="560" height="600" viewBox="0 0 400 430">
      <g opacity={1 - burst}>
        <path d="M110 40 H290 L210 200 L290 360 H110 L190 200 Z" fill="none" stroke={C.gold} strokeWidth="12" strokeLinejoin="round" />
        <path d={`M140 ${60 + f} H260 L200 190 Z`} fill={C.lime} opacity={0.9} />
        <path d="M150 340 H250 L200 260 Z" fill={C.lime} opacity={interpolate(f, [0, 30], [0.2, 1], {extrapolateRight: 'clamp'})} />
      </g>
      {Array.from({length: 12}).map((_, i) => {
        const a = (i / 12) * Math.PI * 2;
        return <rect key={i} x={200 + Math.cos(a) * 160 * burst - 8} y={200 + Math.sin(a) * 160 * burst - 8} width="16" height="16" fill={C.red} opacity={burst} transform={`rotate(${i * 30} 200 200)`} />;
      })}
      <text x="200" y="420" textAnchor="middle" style={txt(50, burst > 0.5 ? C.red : C.gold)}>{burst > 0.5 ? 'GAME OVER' : '48H'}</text>
    </svg>
  );
};

const Gate: React.FC = () => {
  const {f, s} = useIn();
  const open = interpolate(f, [30, 55], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <svg width="600" height="600" viewBox="0 0 400 400" style={{transform: `scale(${s})`}}>
      <rect x="40" y="40" width="320" height="340" rx="20" fill="none" stroke={C.gold} strokeWidth="10" />
      <g transform={`translate(${-open * 120} 0)`}>
        {[0, 1, 2].map((i) => <rect key={i} x={70 + i * 40} y="60" width="14" height="300" fill={C.gold} />)}
      </g>
      <g transform={`translate(${open * 120} 0)`}>
        {[0, 1, 2].map((i) => <rect key={i} x={236 + i * 40} y="60" width="14" height="300" fill={C.gold} />)}
      </g>
      <g opacity={1 - open} transform="translate(170 170)">
        <rect width="60" height="50" rx="8" fill={C.lime} />
        <path d="M14 0 V-16 a16 16 0 0 1 32 0 V0" stroke={C.lime} strokeWidth="8" fill="none" />
      </g>
    </svg>
  );
};

const Crowd: React.FC = () => {
  const {f} = useIn();
  return (
    <svg width="900" height="520" viewBox="0 0 900 520">
      {Array.from({length: 3}).map((_, row) =>
        Array.from({length: 9 - row}).map((__, i) => {
          const x = 70 + i * 100 + row * 50;
          const y = 470 - row * 110;
          const up = Math.max(0, Math.sin((f + i * 7 + row * 11) / 6)) * 10;
          return (
            <g key={`${row}-${i}`} transform={`translate(${x} ${y - up})`} opacity={1 - row * 0.25}>
              <circle cx="0" cy="-60" r="24" fill={C.gold} />
              <rect x="-26" y="-34" width="52" height="60" rx="22" fill={C.gold} />
            </g>
          );
        }),
      )}
      {Array.from({length: 7}).map((_, i) => {
        const t = ((f * 2 + i * 37) % 140) / 140;
        return <text key={i} x={120 + i * 110} y={300 - t * 300} style={txt(54, C.lime)} opacity={1 - t}>♥</text>;
      })}
    </svg>
  );
};

const Doors: React.FC = () => {
  const {f} = useIn();
  const items: [string, string][] = [['LIFE', C.lime], ['MEDIA', C.cyan], ['BUSINESS', C.gold]];
  return (
    <svg width="960" height="560" viewBox="0 0 960 560">
      {items.map(([label, col], i) => {
        const s = interpolate(f, [i * 8, i * 8 + 14], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return (
          <g key={label} transform={`translate(${40 + i * 310} ${80 + (1 - s) * 80})`} opacity={s}>
            <rect width="260" height="400" rx="20" fill={C.ink} stroke={col} strokeWidth="10" />
            <rect x="20" y="20" width="220" height="360" rx="12" fill={col} opacity={0.15} />
            <circle cx="210" cy="210" r="12" fill={col} />
            <text x="130" y="470" textAnchor="middle" style={txt(label.length > 5 ? 40 : 50, col)}>{label}</text>
          </g>
        );
      })}
    </svg>
  );
};

const Flag: React.FC = () => {
  const {f, s} = useIn();
  return (
    <svg width="700" height="560" viewBox="0 0 500 400" style={{transform: `scale(${s})`}}>
      <polygon points="20,380 250,60 480,380" fill="#151515" stroke={C.gold} strokeWidth="8" strokeLinejoin="round" />
      <polygon points="190,145 250,60 310,145 280,130 250,150 220,130" fill={C.white} opacity={0.85} />
      <rect x="246" y="-30" width="8" height="95" fill={C.gold} />
      <path d={`M254 -30 Q ${300 + Math.sin(f / 5) * 10} -10 330 -20 Q ${300 + Math.sin(f / 5 + 1) * 10} 0 254 10 Z`} fill={C.lime} />
    </svg>
  );
};

const Loop: React.FC = () => {
  const {f, s} = useIn();
  return (
    <svg width="520" height="520" viewBox="0 0 400 400" style={{transform: `scale(${s}) rotate(${f * 0.8}deg)`}}>
      <circle cx="200" cy="200" r="150" fill="none" stroke={C.lime} strokeWidth="26" strokeLinecap="round" strokeDasharray="800 200" />
      <text x="200" y="250" textAnchor="middle" style={txt(170, C.white)} transform={`rotate(${-f * 0.8} 200 200)`}>?</text>
    </svg>
  );
};

const Phone: React.FC = () => {
  const {f, s} = useIn();
  return (
    <svg width="400" height="680" viewBox="0 0 300 510" style={{transform: `scale(${s})`}}>
      <rect x="6" y="6" width="288" height="498" rx="40" fill={C.ink} stroke={C.gold} strokeWidth="8" />
      <rect x="110" y="22" width="80" height="14" rx="7" fill="#222" />
      <polygon points="120,210 200,255 120,300" fill={C.lime} />
      <circle cx="56" cy="70" r="12" fill={C.red} opacity={f % 30 < 15 ? 1 : 0.2} />
      <text x="76" y="80" style={txt(28, C.white, 800)}>REC</text>
      <rect x="40" y="430" width="220" height="10" rx="5" fill="#333" />
      <rect x="40" y="430" width={(f * 3) % 220} height="10" rx="5" fill={C.lime} />
    </svg>
  );
};

const Scales: React.FC = () => {
  const {f, s} = useIn();
  const tilt = interpolate(f, [0, 40], [14, 0], {extrapolateRight: 'clamp'}) * Math.cos(f / 6);
  return (
    <svg width="640" height="520" viewBox="0 0 500 400" style={{transform: `scale(${s})`}}>
      <rect x="244" y="80" width="12" height="280" fill={C.gold} />
      <rect x="170" y="360" width="160" height="20" rx="10" fill={C.gold} />
      <g transform={`rotate(${tilt} 250 90)`}>
        <rect x="60" y="84" width="380" height="12" rx="6" fill={C.gold} />
        <path d="M60 96 L20 200 H100 Z" fill="none" stroke={C.gold} strokeWidth="4" />
        <path d="M440 96 L400 200 H480 Z" fill="none" stroke={C.gold} strokeWidth="4" />
        <ellipse cx="60" cy="200" rx="50" ry="12" fill={C.lime} />
        <ellipse cx="440" cy="200" rx="50" ry="12" fill={C.lime} />
      </g>
    </svg>
  );
};

export const Prop: React.FC<{name: string; vo: string; index: number}> = ({name, vo, index}) => {
  const num = vo.match(/\b(111|33|48)\b/);
  switch (name) {
    case 'ixia':
      return <Ixia />;
    case 'card':
      return <Card n={(index % 10) + 1} />;
    case 'proof':
      return <Proof />;
    case 'ladder':
      return <Ladder />;
    case 'ring':
      return <Ring label={num ? (num[1] === '48' ? '48H' : num[1]) : '111'} />;
    case 'gameover':
      return <GameOver />;
    case 'gate':
      return <Gate />;
    case 'crowd':
      return <Crowd />;
    case 'doors':
      return <Doors />;
    case 'flag':
      return <Flag />;
    case 'loop':
      return <Loop />;
    case 'phone':
      return <Phone />;
    case 'scales':
      return <Scales />;
    default:
      return null;
  }
};
