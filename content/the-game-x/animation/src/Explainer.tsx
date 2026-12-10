import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame} from 'remotion';
import {C, Explainer as E, T, timeline} from './theme';
import {XHero} from './components/XHero';
import {Prop, Ixia} from './components/Props';
import {Background, BigWord, Caption, EndCard, Hook, LoopMark, TopBar, fontCss, pickWord} from './components/Chrome';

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
  return (
    <AbsoluteFill style={{backgroundColor: C.black}}>
      <style>{fontCss}</style>
      <Background accent={e.accent} />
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
        const solo = l.prop === 'hero' || !l.prop;
        return (
          <Sequence key={i} from={from} durationInFrames={dur}>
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
                  <div style={{position: 'absolute', left: 0, right: 0, top: 360, height: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'scale(0.92)'}}>
                    {l.prop === 'ixia' && isLast ? <Ixia /> : <Prop name={l.prop} vo={l.vo} index={i} />}
                  </div>
                  <div style={{position: 'absolute', left: 40, top: 1030}}>
                    <XHero form={e.form} size={250} mood={mood} delay={4} />
                  </div>
                </>
              )}
              <Caption text={l.vo} dur={dur} color={e.accent === C.gold ? C.gold : e.accent} compact={!solo} />
              <LoopMark state={/\?\s*$|\?\s*["”]?$/.test(l.vo.trim()) ? 'open' : i > 0 && /\?\s*["”]?$/.test(e.lines[i - 1].vo.trim()) ? 'closed' : 'none'} />
            </Stage>
          </Sequence>
        );
      })}
      <Sequence from={tl.endFrom} durationInFrames={T.end}>
        <EndCard cta={e.cta_text} comment={e.comment} />
      </Sequence>
      {f >= T.hook && f < tl.endFrom && <TopBar id={e.id} title={e.title} progress={progress} ticks={ticks} />}
    </AbsoluteFill>
  );
};
