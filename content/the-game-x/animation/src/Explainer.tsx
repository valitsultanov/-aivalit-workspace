import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {C, Explainer as E, FPS, T, timeline, vo} from './theme';
import SYNC from './sfx-sync.json';
import {XHero} from './components/XHero';
import {Prop, Ixia} from './components/Props';
import {Scene} from './components/Scenes';
import {Background, BigWord, SlamWord, Caption, EndCard, Hook, LoopMark, TopBar, fontCss, pickWord} from './components/Chrome';

const sfx = (n: string) => staticFile(`sfx/${n}.wav`);
const Sfx: React.FC<{name: string; at?: number; vol?: number; len?: number}> = ({name, at = 0, vol = 0.6, len = 60}) => (
  <Sequence from={Math.max(0, at)} durationInFrames={len} layout="none"><Audio src={sfx(name)} volume={vol} /></Sequence>
);
// sync points measured in the real recordings by tools/sound_kit_real.py
const apex = (n: keyof typeof SYNC) => Math.round(((SYNC[n] as {apex_s?: number}).apex_s ?? 0) * FPS);
const MUSIC_STOP = Math.round(SYNC.bed.stop_s * FPS);
const WHOOSH = ['whoosh', 'whoosh2', 'whoosh3'];

const Stage: React.FC<{children: React.ReactNode; dur: number}> = ({children, dur}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 6, dur - 6, dur], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const y = interpolate(f, [0, 8], [40, 0], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{opacity: o, transform: `translateY(${y}px)`}}>{children}</AbsoluteFill>;
};

export const Explainer: React.FC<{e: E}> = ({e}) => {
  const f = useCurrentFrame();
  const tl = timeline(e);
  const progress = Math.min(1, f / tl.endFrom);
  const ticks = tl.lines.map((l) => l.from / tl.endFrom);
  const voice = !!vo(e.id);
  // music sits ~13 dB under the voice, a little fuller in the hook; the track's own hard stop lands on the end card
  const bedVol = (fr: number) => (voice ? interpolate(fr, [0, 8, T.hook - 2, T.hook + 10], [0, 0.3, 0.3, 0.16], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0.32);
  const HIT = T.hook - 4;
  return (
    <AbsoluteFill style={{backgroundColor: C.black}}>
      <style>{fontCss}</style>
      <Background accent={e.accent} />
      <Audio src={sfx('bed')} trimBefore={Math.max(0, MUSIC_STOP - tl.endFrom)} volume={(fr) => bedVol(fr) * interpolate(fr, [tl.endFrom + 6, tl.endFrom + 20], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
      <Sfx name="riser" at={Math.max(0, HIT - 3 - apex('riser'))} vol={0.8} />
      {voice && <Sequence from={T.hook} layout="none"><Audio src={staticFile(`vo/${e.id}.mp3`)} volume={1} /></Sequence>}
      <Sfx name="impact" at={HIT - apex('impact')} vol={1} len={100} />
      <Sequence durationInFrames={T.hook}>
        <Hook text={e.hook} />
        <div style={{position: 'absolute', left: 0, right: 0, top: 1180, display: 'flex', justifyContent: 'center'}}>
          <XHero form={e.form} size={300} mood="shock" delay={6} />
        </div>
      </Sequence>
      {e.lines.map((l, i) => {
        const {from, dur} = tl.lines[i];
        const isLast = i === e.lines.length - 1;
        const mood = /\?|out\b|over\b|no\.|not /i.test(l.vo) ? 'shock' : isLast || /win|level up|cheer/i.test(l.vo) ? 'happy' : 'idle';
        const isSolo = (k: number) => !e.lines[k].scene && (e.lines[k].prop === 'hero' || !e.lines[k].prop);
        let run = 0;
        for (let k = i - 1; k >= 0 && isSolo(k); k--) run++;
        const slam = isSolo(i) && run % 2 === 1;
        const solo = isSolo(i) && !slam;
        return (
          <Sequence key={i} from={from} durationInFrames={dur}>
            <Sfx name={WHOOSH[i % 3]} vol={voice ? 0.22 : 0.35} />
            {i > 0 && /\?\s*["”]?$/.test(e.lines[i - 1].vo.trim()) && <Sfx name="ding" at={6 - apex('ding')} vol={0.4} />}
            {l.scene?.type === 'cross' && <Sfx name="stamp" at={16 - apex('stamp')} vol={0.75} />}
            {l.scene && ['stat', 'steps', 'button'].includes(l.scene.type) && <Sfx name="pop" at={4 - apex('pop')} vol={0.5} />}
            {l.scene?.type === 'viewer' && <Sfx name="pop" at={2 - apex('pop')} vol={0.4} />}
            {l.scene?.type === 'list' && l.scene.items?.map((_, k) => <Sfx key={k} name="tick" at={Math.round(k * Math.max(8, Math.min(20, (dur - 20) / (l.scene?.items?.length ?? 1)))) + 3 - apex('tick')} vol={0.55} />)}
            <Stage dur={dur}>
              {solo ? (
                <>
                <BigWord word={pickWord(l.vo)} color={e.accent} />
                <div style={{position: 'absolute', left: 0, right: 0, top: 400, display: 'flex', justifyContent: 'center', transform: `translateX(${[0, -110, 110][i % 3]}px) rotate(${[0, -4, 4][i % 3]}deg)`}}>
                  <XHero form={e.form} size={540} mood={mood} />
                </div>
                </>
              ) : (
                <>
                  {slam ? <SlamWord word={pickWord(l.vo)} color={e.accent} /> : (
                  <div style={{position: 'absolute', left: 0, right: 0, top: 360, height: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'scale(0.92)'}}>
                    {l.scene ? <Scene spec={l.scene} accent={e.accent} dur={dur} /> : l.prop === 'ixia' && isLast ? <Ixia /> : <Prop name={l.prop} vo={l.vo} index={i} />}
                  </div>)}
                  <div style={{position: 'absolute', left: 40, top: 1030}}>
                    <XHero form={e.form} size={250} mood={mood} delay={4} />
                  </div>
                </>
              )}
              {!(l.scene && ['viewer', 'quote'].includes(l.scene.type)) && <Caption text={l.vo} dur={dur} color={e.accent === C.gold ? C.gold : e.accent} compact={!solo} />}
              <LoopMark state={/\?\s*$|\?\s*["”]?$/.test(l.vo.trim()) ? 'open' : i > 0 && /\?\s*["”]?$/.test(e.lines[i - 1].vo.trim()) ? 'closed' : 'none'} />
            </Stage>
          </Sequence>
        );
      })}
      <Sfx name="hit_end" at={tl.endFrom - apex('hit_end')} vol={0.6} len={95} />
      <Sequence from={tl.endFrom} durationInFrames={T.end}>
        <Sfx name="logo" at={8} vol={0.5} len={85} />
        <EndCard cta={e.cta_text} comment={e.comment} />
      </Sequence>
      {f >= T.hook && f < tl.endFrom && <TopBar id={e.id} title={e.title} progress={progress} ticks={ticks} />}
    </AbsoluteFill>
  );
};
