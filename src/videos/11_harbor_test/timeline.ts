// Harbor test, 10 s, no narration (timings are placeholders). A real episode generates this file from audio_manifest.json.
export const FPS = 30, OLD_TOTAL = 300;
export const WORDS: [string, number, number][] = [], CAPS: [number, number][] = [], WORDS_REAL = WORDS;
export const SHOT_START: Record<string, number> = {hook: 0, row: 168};
export const SHOT_REAL: Record<string, number> = {hook: 0, row: 5.6};
export const END_REAL = 10, VOICE_END = 10, WARP: [number, number][] = [[0, 0], [10, 10]];
export const warp = (t: number) => t;
