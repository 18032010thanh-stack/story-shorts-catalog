// All timestamps are local, zero-based frames. Only this module schedules action.
export const actors = {
  broker: {hair:'211625', vest:'912E3C', style:'swoop', glasses:'monocle'},
  clerk: {hair:'733F32', vest:'376356', style:'fringe', glasses:'round'},
  collector: {hair:'544A68', vest:'584072', style:'silver', glasses:'none'},
};
export const jars = {
  shadow: {core:'shadow', glow:'73FFDF'},
  memory: {core:'moth', glow:'FEB7C3'},
  time: {core:'clock', glow:'FFE48A'},
  empty: {core:'none', glow:'96B6DA'},
};
export const modifiers = {
  midnight: {base:'broker', vest:'284377'},
  ember: {base:'memory', glow:'FF924D'},
};
export const moods=['calm','worried','smirk','shock','stern','grin'];
export const lighting=['warm','cold'];
export const cameras={
  counter:{x:210,y:412,scale:1,move:.045},
  portrait:{x:162,y:343,scale:1.23,move:.08},
  jar:{x:321,y:585,scale:1.38,move:.14},
};
export type Shot = {
  frames:number; line:string; actor:string; prop:string; mood:string;
  camera:string; light:string; hits:number[]; switchAt?:number; reactAt?:number;
};
export type Episode={id:string;fps:number;shots:Shot[]};
export function check(ok:unknown,msg:string):asserts ok {
  if(!ok) throw new Error(msg);
}
function has(o:object,k:string){return Object.prototype.hasOwnProperty.call(o,k)}
function resolve<T extends object>(items:Record<string,T>,key:string):T {
  if(has(items,key))return items[key];
  const variant=has(modifiers,key)?modifiers[key as keyof typeof modifiers]:undefined;
  check(variant && has(items,variant.base),'Missing asset: '+key+' — search inventory before drawing');
  return {...items[variant.base],...variant};
}
export const smooth=(a:number,b:number,x:number)=>{
  const u=Math.min(1,Math.max(0,(x-a)/(b-a)));
  return u*u*(3-2*u);
};
export function compile(ep:Episode){
  check(ep.fps===30 && /^[a-z0-9-]+$/.test(ep.id) && ep.shots.length,'Invalid episode');
  let frames=0;
  const shots=ep.shots.map((s,i)=>{
    const label='shot '+(i+1)+' ';
    const valid=(v:number)=>Number.isInteger(v)&&v>=0&&v<s.frames;
    check(s.line.trim() && Number.isInteger(s.frames)&&s.frames>=15,label+'script / duration');
    check(moods.includes(s.mood)&&lighting.includes(s.light)&&has(cameras,s.camera),label+'unknown preset');
    check(Array.isArray(s.hits)&&s.hits.every((f,k)=>valid(f)&&(!k||f-s.hits[k-1]>=8)),label+'invalid hit times');
    check(s.switchAt===undefined||valid(s.switchAt)&&s.switchAt>=2&&s.switchAt+2<s.frames,label+'light cue');
    check(s.reactAt===undefined||valid(s.reactAt)&&s.reactAt>=(s.hits[0]??s.switchAt??0)&&s.reactAt+4<s.frames,label+'reaction cue');
    const actor=resolve(actors,s.actor),jar=resolve(jars,s.prop);
    check(jar.core!=='none'||!s.hits.length,label+'empty jar cannot knock');
    const start=frames;
    frames+=s.frames;
    return {...s,actor,jar,start,end:frames,view:cameras[s.camera as keyof typeof cameras]};
  });
  check(frames<=3600,'Maximum 120 seconds per composition');
  return {shots,frames};
}
export type Plan=ReturnType<typeof compile>;
export function pose(plan:Plan,frame:number){
  const shot=plan.shots.find(s=>frame>=s.start && frame<s.end);
  check(shot && Number.isInteger(frame),'Frame out of range '+frame);
  const f=frame-shot.start, t=f/(shot.frames-1), {view}=shot;
  const transition=shot.switchAt===undefined?0:smooth(shot.switchAt-2,shot.switchAt+2,f);
  const light=shot.light==='cold'?1-transition:transition;
  const knock=Math.max(0,...shot.hits.map(h=>1-Math.abs(f-h)/6));
  const reaction=shot.reactAt===undefined?0:smooth(shot.reactAt,shot.reactAt+5,f);
  const blink=Math.max(0,1-Math.abs((f+54)%81-69)/3);
  const zoom=view.scale+view.move*smooth(0,1,t);
  // An elbow and a fixed grip, so the fingers never slide off the lid.
  const grip={x:322,y:448};
  const elbow={x:223+4*Math.sin(frame/17)-3*reaction,y:550-3*knock};
  return {shot,frame,f,light,knock,reaction,blink,zoom,elbow,grip,
    glance:smooth(2,11,f)*(1-reaction),origin:[view.x,view.y]};
}
export type Pose=ReturnType<typeof pose>;
