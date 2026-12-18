import {verifyDrawing} from './drawing-check';
import assert from 'node:assert/strict';
import episode from './episode.json';
import {actors,jars,modifiers,cameras,moods,compile,pose,Episode} from './library';
import {sound} from './audio';
import {writeFileSync} from 'node:fs';
const p=compile(episode);
function reject(changes:object){
  const broken:Episode=structuredClone(episode);
  Object.assign(broken.shots[0],changes);
  assert.throws(()=>compile(broken),JSON.stringify(changes));
}
for(const change of [{actor:'ghost'}, {prop:'missing'}, {actor:'ember'}, {camera:'bad'},
  {mood:'bad'}, {frames:0}, {hits:[2,3]}, {hits:[-1]}, {light:'bright'},
  {switchAt:100,frames:90},{hits:[10],reactAt:1},{prop:'empty',hits:[10]}])reject(change);
const variant=compile({...episode,shots:[{...episode.shots[0],actor:'midnight',prop:'ember'}]});
assert.equal(variant.shots[0].jar.core,'moth');
assert.equal(variant.shots[0].actor.hair,actors.broker.hair);
assert.notEqual(variant.shots[0].actor.vest,actors.broker.vest);
assert.throws(()=>pose(p,p.frames));
const samples=Buffer.from(sound(p).split(',')[1],'base64');
assert.equal(samples.length,44+2*Math.round(p.frames*22050/30));
let prior:ReturnType<typeof pose>|undefined;
for(let i=0;i<p.frames;i++){
  const s=pose(p,i), tag='frame '+i;
  assert(s.light>=0&&s.light<=1&&s.zoom>=1&&s.zoom<2,tag);
  assert.equal(s.knock===1,s.shot.hits.includes(s.f),tag);
  if(s.knock===1){
    const start=44+2*i*735;
    let peak=0;
    for(let j=0;j<735;j++)peak=Math.max(peak,Math.abs(samples.readInt16LE(start+2*j)));
    assert(peak>3500,tag+' missing impact');
  }
  const [x,y]=s.origin;
  const [tx,ty]=s.shot.camera==='jar'?[322,580]:[165,338];
  const px=x+(tx-x)*s.zoom,py=y+(ty-y)*s.zoom;
  assert(px>36&&px<414&&py>50&&py<750,tag+' focus out of bounds');
  const reach=Math.hypot(s.grip.x-26-s.elbow.x,s.grip.y-12-s.elbow.y);
  assert(reach>=116&&reach<=148,tag+' grip reach');
  if(prior&&s.f){
    assert(Math.abs(s.zoom-prior.zoom)<.03,tag+' camera jump');
    assert(Math.hypot(s.elbow.x-prior.elbow.x,s.elbow.y-prior.elbow.y)<2,tag+' arm jump');
  }
  prior=s;
}
verifyDrawing(p);
verifyDrawing(variant);
const matrix=Object.keys(actors).flatMap((actor,i)=>moods.map((mood,j)=>({
  line:'Test',frames:30,actor,prop:Object.keys(jars)[(i+j)%4],mood,
  light:j%2?'warm':'cold',camera:'counter',hits:[],switchAt:12,reactAt:18
})));
verifyDrawing(compile({id:'matrix',fps:30,shots:matrix}));
console.log('PASS all drawing calls, '+matrix.length+' actor/expression combinations');
const catalog={actors:Object.keys(actors),props:Object.keys(jars),modifiers,moods,
  cameras:Object.keys(cameras),room:'shop',fixtures:['pendant','clock','keys','books','counter','ticket'],
  effects:['rain','dust','glow','glass hit','power switch','chime']};
writeFileSync('out/library.json',JSON.stringify(catalog,null,2));
console.log('PASS',p.frames,'poses, PCM, presets and 12 failure cases');
