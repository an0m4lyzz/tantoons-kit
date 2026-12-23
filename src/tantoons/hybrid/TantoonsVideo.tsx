// The one composition every Tantoons episode renders. MODE comes from the render script (--props):
//   hybrid : frames 0..hook-1 are the Blender hook (public/<story>/hook/f0000.png ...), the rest is the fast engine
//   fast   : the whole episode is the fast engine
// Both halves use the same stage, camera, captions and grade. The hook frames get a short dissolve over the matching fast-engine frames.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, getInputProps} from 'remotion';
import '@fontsource/archivo-black/400.css';
import {Video} from '../../engine/render/Video';
import {SafeCaption} from '../captions/SafeCaption';
import {CAPTIONS, HOOK_FRAMES, STORY} from '@story/episode';
export const DISSOLVE = 8;
export const modeOf = () => ((getInputProps() as any).mode === 'hybrid' ? 'hybrid' : 'fast') as 'hybrid' | 'fast';
export const TantoonsVideo: React.FC = () => {
  const f = useCurrentFrame(), {width, height} = useVideoConfig(), hy = modeOf() === 'hybrid', inHook = hy && f < HOOK_FRAMES, blend = inHook && f >= HOOK_FRAMES - DISSOLVE, o = blend ? 1 - (f - (HOOK_FRAMES - DISSOLVE) + 1) / (DISSOLVE + 1) : 1;
  return <AbsoluteFill style={{backgroundColor: '#000'}}>
    {(!inHook || blend) && <Video />}
    {inHook && <AbsoluteFill style={{opacity: o}}><Img src={staticFile(`${STORY}/hook/f${String(f).padStart(4, '0')}.png`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>}
    {!(getInputProps() as any).nocap && <SafeCaption t={f / 30} caps={CAPTIONS} width={width} height={height} />}
  </AbsoluteFill>; };
