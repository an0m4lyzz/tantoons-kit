// Tantoons captions: bold, case kept exactly as written, one gold keyword, always inside the safe zone (x 8-84 %, y 14-78 %).
// Font: Archivo Black, bundled with the engine (@fontsource/archivo-black). Long captions shrink to fit instead of leaving the zone.
import React from 'react';
import {SAFE, CAPTION_HL} from '../rigs/design';
export type Cap = {from: number; to: number; text: string; key?: string; color?: 'gold' | 'cobalt'};   // seconds; key = word(s) to highlight
let g: CanvasRenderingContext2D | null = null;
const width = (t: string, px: number) => { if (typeof document === 'undefined') return t.length * px * 0.62; g ??= document.createElement('canvas').getContext('2d')!; g.font = `400 ${px}px "Archivo Black"`; return g.measureText(t).width; };
/** caption box as frame fractions; used by the component and by the layout check */
export function capBox(text: string, W = 1080, H = 1920, y = 0.7, size = 96) { const max = (SAFE.x1 - SAFE.x0) * W - 28; let px = size; while (width(text, px) > max && px > 40) px -= 2; const w = width(text, px) + 28, h = px * 1.3, cx = (SAFE.x0 + SAFE.x1) / 2, cy = Math.min(SAFE.y1 - h / 2 / H, Math.max(SAFE.y0 + h / 2 / H, y)); return {px, cx, cy, x0: cx - w / 2 / W, x1: cx + w / 2 / W, y0: cy - h / 2 / H, y1: cy + h / 2 / H}; }
export const SafeCaption: React.FC<{t: number; caps: Cap[]; width: number; height: number; y?: number}> = ({t, caps, width: W, height: H, y}) => {
  const c = caps.find((q) => t >= q.from && t < q.to); if (!c) return null; const k = W / 1080, b = capBox(c.text, 1080, 1920, y), pop = Math.min(1, 0.88 + (t - c.from) * 1.4), [a, z] = c.key && c.text.includes(c.key) ? [c.text.slice(0, c.text.indexOf(c.key)), c.text.slice(c.text.indexOf(c.key) + c.key.length)] : [c.text, ''];
  return <div style={{position: 'absolute', left: `${b.cx * 100}%`, top: `${b.cy * 100}%`, transform: `translate(-50%,-50%) scale(${pop})`, whiteSpace: 'pre', fontFamily: '"Archivo Black", Impact, sans-serif', fontSize: b.px * k, lineHeight: 1.1, color: '#fff', WebkitTextStroke: `${13 * k}px #161018`, paintOrder: 'stroke fill'}}>
    {a}{c.key && c.text.includes(c.key) && <span style={{color: CAPTION_HL[c.color ?? 'gold']}}>{c.key}</span>}{z}</div>; };
