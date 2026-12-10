// THE GAME X — visual language tokens ("LIFE IS A GAME").
// Change here = change in all 100 videos.
export const C = {
  black: '#07070A',
  ink: '#0E0D0B',
  gold: '#E9B949',
  goldLight: '#FFD873',
  goldDark: '#8A6A1E',
  lime: '#C8FF2E',
  cyan: '#3EE6FF',
  white: '#F5F5F5',
  grey: '#8C8C8C',
  red: '#FF3B3B',
};
export const LINE_COLORS = {LIFE: C.lime, MEDIA: C.cyan, BUSINESS: C.gold};
export const FONT = "Montserrat, Inter, 'Noto Color Emoji', sans-serif";
export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const T = {hook: 45, end: 120, minLine: 66, wps: 2.7, pad: 15};
export type Form = 'ORIGINAL' | 'BOXER' | 'KARATE' | 'ATHLETE' | 'BUSINESS' | 'AI' | 'GOD';
export type Line = {vo: string; visual: string; prop: string; scene?: import('./components/Scenes').SceneSpec | null};
export type Explainer = {
  id: string; title: string; pillar: string; len: number; emotion: string; trigger: string;
  cta: string; cta_text: string; accent: string; hook: string; comment: string; caption: string;
  form: Form; lines: Line[]; words: number;
};
export const lineFrames = (l: Line) =>
  Math.max(T.minLine, Math.round((l.vo.split(/\s+/).length / T.wps) * FPS) + T.pad);
export const timeline = (e: Explainer) => {
  let at = T.hook;
  const lines = e.lines.map((l) => {
    const d = lineFrames(l);
    const r = {from: at, dur: d};
    at += d;
    return r;
  });
  return {lines, endFrom: at, total: at + T.end};
};
