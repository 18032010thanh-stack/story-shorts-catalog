import {Brush} from './brushes';
import {smooth} from './library';
export function torso(b:Brush){
  const {p,E,L,P,tint,ink,gold,skin,paper,vest}=b;
  P(ink,[38,671],[49,518,102,477],[189,452],[238,516],[267,679])
  P(vest,[62,663],[77,501],[159,457],[219,502],[253,668])
  P(tint(vest,'1A0E2A'),[48,670],[91,495],[121,610],[227,650],[238,674])
  P(paper,[109,474],[175,543],[193,464])
  L(176,543,199,657,3,ink)
  for(let y of [555,588,621]){E(182+(y-555)*.2,y,7,7,ink);
  E(183+(y-555)*.2,y-1,5,5,gold)}
  P(ink,[175,491],[139,477],[135,514],[176,501],[204,513],[204,475]);
  E(174,495,11,10,'381729')
  
  // The left sleeve terminates at a cuff. The right sleeve follows the elbow.
  const {x,y}=p.elbow;
  for(const [a,b,c,d,width,color] of [
    [87,521,61,593,52,paper],[61,593,76,650,38,skin],
    [210,516,x,y,43,paper]
  ] as const){
    L(a,b,c,d,width+8,ink);
    L(a,b,c,d,width,color);
  }
  L(38,579,89,589,26,ink);L(38,579,89,589,19,paper);
  L(x-19,y+2,x+14,y+14,23,ink);L(x-19,y+2,x+14,y+14,16,paper);
}
export function face(b:Brush){
  const {ctx,p,f,E,L,P,night,tint,ink,gold,skin,shade,hair}=b;
  // The head pivots at the collar. Hands stay locked on the counter and lid.
  ctx.save();
  ctx.translate(162,470+2*Math.sin(f/17));
  ctx.rotate(.034*p.glance-.033*p.reaction);
  ctx.translate(-162,-470);
  E(22,364,24,33,ink);
  E(23,363,19,26,shade)
  E(303,357,24,32,ink);
  E(303,357,18,26,shade)
  P(ink,[20,303],[25,206,162,201],[309,198,312,320],[328,435,255,461],[223,476,143,475],[31,478,20,387])
  P(shade,[25,303],[30,212,162,207],[303,203,307,320],[321,431,252,456],[218,470,143,469],[37,471,25,387])
  if(!night)P(skin,[57,268],[102,192,229,219],[304,239,307,321],[321,426,255,451],[185,469,110,447],[60,407,57,268])
  else P(skin,[52,418],[170,417,286,314],[299,349,310,350],[313,445,242,458],[125,488,52,418])
  if(p.shot.actor.style==='fringe'){
    P(hair,[14,388],[1,260],[73,134,261,198],[323,205,319,359],[277,247],[141,283],[171,240],[74,287],[52,385]);
    P('BD7759',[43,244],[108,164,203,211],[123,186,43,244]);
  }else if(p.shot.actor.style==='silver'){
    P(hair,[16,386],[0,250],[53,179,149,200],[303,157,318,300],[282,268],[195,218,143,270],[75,217,52,383]);
    P('D3C7CD',[53,224],[107,201,148,260],[93,226,53,347]);
  }else {
  P(hair,[15,391],[14,338],[1,287],[38,219,98,207],[34,186,63,145],[76,170,110,150],[232,72,235,204],[287,201,332,250],[308,332],[281,266,247,251],[227,234,214,262],[126,213,54,280],[42,324,63,399])
  P(tint('E8CDBD','72738B'),[86,180],[200,75,210,243],[174,132,86,180])
  P('493248',[17,290],[49,226,111,232],[52,244,17,290])
  }
  for(let [x,y] of [[118,337],[241,329]]){ctx.save();
  const {blink}=p;
  ctx.translate(0,y);
  ctx.scale(1,1-.96*blink);
  ctx.translate(0,-y);
  E(x,y,47,46,ink);
  E(x,y,44,43,tint('FFF5DF','B4EBDF'));
  P(shade,[x-44,y-3],[x-43,y-65,x+20,y-48],[x+51,y-37,x+44,y-3]);
  L(x-44,y-3,x+44,y-3,4,ink);
  const {glance}=p;
  const px=x+3+glance*12,py=y+5+glance*9;
  E(px,py,7,9,ink);
  E(px+2,py-3,2,2,'FFFDDC');
  ctx.restore()}
  const mood=p.shot.mood;if(mood==='worried'||mood==='shock'){
    L(75,306,149,278,12,ink);L(206,273,272,295,12,ink);
  }else {
  P(ink,[65,288],[157,300],[161,314],[63,309]);
  P(ink,[191,293],[272,265],[280,286],[197,309])
  } 
  if(mood==='shock'){
    E(172,408,15,8+12*p.reaction,ink);
  }else if(mood==='worried'||mood==='stern'){
    P(ink,[140,418],[170,382,211,415],[177,403,140,418]);
  }else if(mood==='calm'&&p.reaction<.5){
    L(150,407,191,407,4,ink);
  }else if(mood==='grin'||p.reaction>.5){P(ink,[131,400],[173,420,213,389],[182,447,131,400]);
  P('D0FAE8',[146,406],[180,416,201,398],[177,425,146,406])}else P(ink,[137,404],[174,422,206,397],[184,434,137,404])
  if(p.shot.actor.glasses==='round'){
    for(const x of [115,240]){
      ctx.strokeStyle='#'+ink;ctx.lineWidth=5;ctx.beginPath();ctx.arc(x,336,52,0,Math.PI*2);ctx.stroke();
    }
    L(167,336,188,336,5,ink);
  }
  if(p.shot.actor.glasses==='monocle'){
  for(let i=0;i<10;i++){let x=283+i*.5,y=361+i*10;
  E(x,y,3.6,6,gold);
  E(x,y,1.7,3.5,ink)}
  for(const r of [48,46,42,40]){
    ctx.strokeStyle='#'+(r===48||r===42?ink:gold);
    ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(238,339,r,0,Math.PI*2);ctx.stroke();
  }
  ctx.save();
  ctx.globalAlpha=.25+.75*Math.exp(-((p.f-(p.shot.reactAt??0)-6)**2)/35);
  L(205,294,205,315,2.4,'FFF3A9');
  L(196,305,215,305,2.4,'FFF3A9');
  ctx.restore()
  }
  ctx.restore();
}
export function restingHand(b:Brush){
  const {E,L,ink,skin}=b;
  E(80,649,43,29,ink);
  E(80,649,39,24,skin)
  for(let x of [51,70,89,108]){L(x-6,646,x+4,665,24,ink);
  L(x-6,646,x+4,665,18,skin)}
}
export function gripLid(b:Brush){
  const {p,L,P,ink,skin,shade}=b;
  L(p.elbow.x,p.elbow.y,p.grip.x-26,p.grip.y-12,33,ink);
  L(p.elbow.x,p.elbow.y,p.grip.x-26,p.grip.y-12,25,skin);
  L(p.elbow.x+7,p.elbow.y-3,283,467,4,shade);
  P(ink,[280,458],[284,413,310,409],[329,404,363,426],[367,446,346,450],[323,434],[308,447],[298,463])
  P(skin,[285,454],[289,415,310,413],[329,409,360,428],[360,443,346,445],[322,430],[303,447],[297,457])
  for(let i=0;i<3;i++){L(314+i*14,425,309+i*13,444,18,ink);
  L(314+i*14,425,309+i*13,444,12,skin)}
}
