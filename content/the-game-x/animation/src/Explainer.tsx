import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {C, Explainer as E, T, timeline, vo} from './theme';
import {XHero} from './components/XHero';
import {Prop, Ixia} from './components/Props';
import {Scene} from './components/Scenes';
import {Background, BigWord, SlamWord, Caption, EndCard, Hook, LoopMark, TopBar, fontCss, pickWord} from './components/Chrome';

const sfx = (n: string) => staticFile(`sfx/${n}.wav`);
const Sfx: React.FC<{name: string; at?: number; vol?: number}> = ({name, at = 0, vol = 0.6}) => (
  <Sequence from={at} durationInFrames={60} layout="none"><Audio src={sfx(name)} volume={vol} /></Sequence>
);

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
  const bedVol = voice ? 0.13 : 0.32;
  return (
    <AbsoluteFill style={{backgroundColor: C.black}}>
      <style>{fontCss}</style>
      <Background accent={e.accent} />
      <Audio src={sfx('bed')} loop volume={(fr) => bedVol * interpolate(fr, [0, 20, tl.total - 40, tl.total], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
      <Sfx name="riser" at={5} vol={1} />
      {voice && <Sequence from={T.hook} layout="none"><Audio src={staticFile(`vo/${e.id}.mp3`)} volume={1} /></Sequence>}
      <Sfx name="impact" at={T.hook - 4} vol={1} />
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
            <Sfx name="whoosh" vol={voice ? 0.18 : 0.35} />
            {i > 0 && /\?\s*["”]?$/.test(e.lines[i - 1].vo.trim()) && <Sfx name="ding" at={6} vol={0.45} />}
            {l.scene?.type === 'cross' && <Sfx name="stamp" at={16} vol={0.7} />}
            {l.scene && ['stat', 'steps', 'button'].includes(l.scene.type) && <Sfx name="pop" at={4} vol={0.5} />}
            {l.scene?.type === 'viewer' && <Sfx name="pop" at={0} vol={0.4} />}
            {l.scene?.type === 'list' && l.scene.items?.map((_, k) => <Sfx key={k} name="tick" at={k * Math.max(8, Math.min(20, (dur - 20) / (l.scene?.items?.length ?? 1)))} vol={0.6} />)}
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
      <Sequence from={tl.endFrom} durationInFrames={T.end}>
        <Sfx name="impact" vol={0.7} />
        <Sfx name="logo" at={6} vol={0.55} />
        <EndCard cta={e.cta_text} comment={e.comment} />
      </Sequence>
      {f >= T.hook && f < tl.endFrom && <TopBar id={e.id} title={e.title} progress={progress} ticks={ticks} />}
    </AbsoluteFill>
  );
};
