// GLB movement files -> plain JSON (skeleton + keys)      node dump.mjs <folder of .glb> <out.json> name name ...
import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import {MeshoptDecoder} from 'meshoptimizer';import fs from 'fs';
await MeshoptDecoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
const [,,dir,out,...names]=process.argv;const O={};
for(const n of names){const d=await io.read(`${dir}/${n}.glb`),N=d.getRoot().listNodes(),id=new Map(N.map((x,i)=>[x,i]));const par=N.map(()=>-1);N.forEach((x,i)=>x.listChildren().forEach(c=>par[id.get(c)]=i));
const a=d.getRoot().listAnimations()[0];const arr=(s,k)=>{const r=[];for(let i=0;i<s.getCount();i++)r.push(s.getElement(i,[]));return r};
O[n]={names:N.map(x=>x.getName()),par,t:N.map(x=>x.getTranslation()),r:N.map(x=>x.getRotation()),ch:a.listChannels().map(c=>({n:id.get(c.getTargetNode()),p:c.getTargetPath(),step:c.getSampler().getInterpolation()==='STEP',x:arr(c.getSampler().getInput()).map(v=>v[0]),v:arr(c.getSampler().getOutput())}))}}
fs.writeFileSync(out,JSON.stringify(O));console.log('saved',Object.keys(O).length);
