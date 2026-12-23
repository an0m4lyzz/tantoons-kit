// Harbor water: a real mirror of the scene (three's Reflector) broken up by slow painted ripples, tinted like the Blender water.
// Wakes are gentle bends in the reflection around the dock and the boat. There are no drawn white rings or hard highlight shapes.
import * as THREE from 'three';
import {Reflector} from 'three/examples/jsm/objects/Reflector.js';
import {NOINK} from '../../engine/look/ink';
const VERT = `uniform mat4 textureMatrix; varying vec4 vUv; varying vec3 vW; void main(){ vUv = textureMatrix * vec4(position,1.); vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`;
const FRAG = `uniform vec3 color; uniform sampler2D tDiffuse; uniform float t; uniform vec3 deep, shal, haze; uniform vec4 A, B; varying vec4 vUv; varying vec3 vW;
float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
float fb(vec2 p){ return n(p)*.55 + n(p*2.1+vec2(5.,t*.25))*.3 + n(p*4.3-vec2(t*.3,2.))*.15; }
float ring(vec4 q){ if (q.w < .5) return 0.; float d = length((vW.xz-q.xy)*vec2(1.,.92)) - q.z; return d < 0. ? 0. : sin(d*7. - t*3.2)*exp(-d*1.15)*smoothstep(0.,.35,d); }
void main(){
  vec2 p = vW.xz*vec2(.55,1.5) + vec2(t*.12, t*.2); float e = .05, a = fb(p); vec2 g = vec2(fb(p+vec2(e,0.))-a, fb(p+vec2(0.,e))-a)/e; float w = ring(A)+ring(B); g += w*.35;
  float dist = length(cameraPosition - vW); vec3 v = normalize(cameraPosition - vW);
  vec4 uv = vUv; float k = .055/(1.+dist*.02); uv.xy += g*vec2(.55,1.)*k*uv.w;
  vec3 r = vec3(0.); for(int i=0;i<4;i++){ vec4 q = uv; q.y += (float(i)-1.5)*.007*uv.w; r += texture2DProj(tDiffuse, q).rgb*.25; }   // stretched, soft reflection
  float fr = clamp(.1 + .8*pow(1.-max(v.y+g.y*.05,0.), 3.2), 0., .62);
  vec3 c = mix(deep, shal, smoothstep(.34,.7,a + w*.05)); c = mix(c, r*vec3(.8,.95,1.), fr);
  c += vec3(1.,.72,.42)*.05*smoothstep(.62,.8,a)*(.4+fr);   // faint warm shimmer, never a hard white patch
  c = mix(c, haze, smoothstep(24.,150.,dist)*.55);
  gl_FragColor = vec4(c,1.); }`;
export function makeWater() {
  const mesh = new Reflector(new THREE.PlaneGeometry(500, 500), {textureWidth: 540, textureHeight: 960, clipBias: 0.002, multisample: 0, shader: {name: 'HarborWater', uniforms: {color: {value: null}, tDiffuse: {value: null}, textureMatrix: {value: null}, t: {value: 0},
    deep: {value: new THREE.Color('#0b5f76')}, shal: {value: new THREE.Color('#2c918f')}, haze: {value: new THREE.Color('#e8a591')}, A: {value: new THREE.Vector4()}, B: {value: new THREE.Vector4()}}, vertexShader: VERT, fragmentShader: FRAG}} as any);
  mesh.rotation.x = -Math.PI / 2; mesh.layers.set(NOINK); mesh.frustumCulled = false;
  const mat = mesh.material as THREE.ShaderMaterial; mat.toneMapped = false;
  // the mirror is drawn once per frame (the engine renders the scene several times for ink and shading)
  const orig = mesh.onBeforeRender; let last = -1, cur = 0;
  mesh.onBeforeRender = function (this: any, ...a: any[]) { if (last === cur) return; last = cur; const s = a[1] as THREE.Scene, o = s.overrideMaterial; s.overrideMaterial = null; (orig as any).apply(this, a); s.overrideMaterial = o; } as any;
  return {mesh, set: (f: number, raft: number[], boat: number[] | null) => { cur = f; last = -1; mat.uniforms.t.value = f / 30; mat.uniforms.A.value.set(raft[0], raft[2], 1.75, 1); if (boat) mat.uniforms.B.value.set(boat[0], boat[2], 1.25, 1); else mat.uniforms.B.value.set(0, 0, 0, 0); }};
}
