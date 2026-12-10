import React from 'react';
import {Composition, Folder} from 'remotion';
import data from '../../explainers/explainers.json';
import {Explainer} from './Explainer';
import {Explainer as E, FPS, H, W, timeline} from './theme';

const all = data as unknown as E[];

export const RemotionRoot: React.FC = () => (
  <>
    {['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'].map((p) => (
      <Folder key={p} name={`Block-${p}`}>
        {all
          .filter((e) => e.pillar === p)
          .map((e) => (
            <Composition key={e.id} id={e.id} component={Explainer} durationInFrames={timeline(e).total} fps={FPS} width={W} height={H} defaultProps={{e}} />
          ))}
      </Folder>
    ))}
  </>
);
