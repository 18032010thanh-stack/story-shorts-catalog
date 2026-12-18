import {smooth,Plan} from './library';
// Deterministic mono PCM. The impact starts on the visible contact frame.
export function sound(plan:Plan){
  const rate=22050,seconds=plan.frames/30,n=Math.round(rate*seconds);
  const hits=plan.shots.flatMap(s=>s.hits.map(h=>h+s.start));
  const changes=plan.shots.flatMap(s=>s.switchAt===undefined?[]:[s.start+s.switchAt]);
  const reactions=plan.shots.flatMap(s=>s.reactAt===undefined?[]:[s.start+s.reactAt]);
  const cue=(frames:number[],frequency:number,decay:number,level:number)=>{
    for(const f of frames){
      const start=Math.round(f*rate/30);
      for(let i=start;i<Math.min(n,start+rate);i++){
        const t=(i-start)/rate;
        effects[i]+=level*Math.exp(-decay*t)*Math.sin(2*Math.PI*frequency*t);
      }
    }
  };
  const effects=new Float32Array(n);
  cue(hits,981,9,.35);cue(hits,1653,9,.14);
  cue(changes,63,3,.27);cue(reactions,1468,5,.09);
  const bytes=new Uint8Array(44+n*2);
  const data=new DataView(bytes.buffer);
  const tag=(at:number,value:string)=>[...value].forEach((c,i)=>bytes[at+i]=c.charCodeAt(0));
  const int=(at:number,x:number)=>data.setUint32(at,x,true);
  tag(0,'RIFF');int(4,36+n*2);tag(8,'WAVEfmt ');int(16,16);
  int(20,65537);int(24,rate);int(28,2*rate);int(32,16*65536+2);tag(36,'data');int(40,n*2);
  const sine=(x:number)=>Math.sin(2*Math.PI*x);
  let seed=73;
  for(let i=0;i<n;i++){
    const t=i/rate;
    seed=(seed*16807)%2147483647;
    const noise=seed/1073741824-1;
    let value=.013*noise+.05*sine(73.42*t)+.029*sine(110*t);
    value+=effects[i];
    data.setInt16(44+i*2,Math.round(31000*value*smooth(0,.15,t)*(1-smooth(seconds-.35,seconds,t))),true);
  }
  let raw='';
  for(let j=0;j<bytes.length;j+=8192)raw+=String.fromCharCode(...bytes.subarray(j,j+8192));
  return 'data:audio/wav;base64,'+btoa(raw);
}
