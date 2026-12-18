import {Brush} from './brushes';
import {smooth} from './library';
export function rainAndLamp(b:Brush){
  const {ctx,f,E,R,L,P,G,night,tint,ink,gold,brass}=b;
  ctx.save();ctx.globalAlpha=.45;
    for(let j=0;j<43;j++){
      const x=(j*29)%99,y=(j*53+f*7)%690;
      L(x,y,x-4,y+17,.9,'84b9dc');
    }
    ctx.restore();if(night)G(335,265,392,403,'0A0824',.83)
  else {G(352,270,178,301,'FFA43D',.27);
  G(355,164,239,420,'F6853B',.23)}
  L(351,0,351,64,6,ink);
  R(338,42,26,32,brass);
  R(345,43,5,28,gold)
  P(ink,[263,122],[276,57,351,57],[426,57,439,122]);
  P(tint('AD5B31','323046'),[268,118],[291,56,357,62],[421,64,434,118]);
  P(tint('E89C47','494360'),[284,112],[307,65,339,67],[319,81,315,112])
  E(351,121,89,14,ink);
  E(351,121,83,10,tint('FFAE4D','554050'));
  E(351,126,19,21,tint('FFF9D5','473A4B'))
  if(!night){G(351,139,178,164,'FFB441',.62);
  G(351,130,65,48,'FFED95',.83)}
}
export function glowAndDust(b:Brush){
  const {p,f,G,night}=b;
  if(night){G(320,578,188,198,p.shot.jar.glow,.32+.06*Math.sin(f/5));
  G(314,682,137,30,p.shot.jar.glow,.38);
  G(289,414,108,153,'70EADB',.32);
  G(76,656,91,85,'62BCB6',.25)}else G(311,593,90,96,'71F7D4',.12)
    for(let i=0;i<35;i++){
      const x=(i*101+6*Math.sin(f/21+i))%450,y=(800+i*79-f*.28)%800;
      G(x,y,2,2,night?'97FFFE':'FFE7B2',.46);
    }
}
