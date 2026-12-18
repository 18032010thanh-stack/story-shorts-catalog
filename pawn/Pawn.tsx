import React,{useLayoutEffect,useRef} from 'react';
import {AbsoluteFill,Composition,registerRoot,useCurrentFrame,Audio} from 'remotion';
import * as T from 'three';

const smooth=(a:number,b:number,x:number)=>{
  const u=Math.min(1,Math.max(0,(x-a)/(b-a)));
  return u*u*(3-2*u);
};
function shop(canvas: HTMLCanvasElement){
  const renderer=new T.WebGLRenderer({canvas,antialias:true});
  renderer.setSize(1080,1920,false);
  const scene=new T.Scene();
  const camera=new T.PerspectiveCamera(2*Math.atan(400/860)*180/Math.PI,9/16,1,2200);
  const box=(x:number,y:number,z:number,w:number,h:number,d:number,color:number)=>{
    const mesh=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshStandardMaterial({color}));
    mesh.position.set(x,-y,z);
    scene.add(mesh);
    return mesh;
  };
  box(225,390,-290,900,1250,35,0x532f3f);
  const pane=box(0,336,-248,168,670,15,0x143658);
  pane.material.emissive.setHex(0x183055);
  for(const x of [-72,22,90]) box(x,336,-220,12,684,28,0x261a28);
  for(const y of [82,198,363,502]) box(0,y,-222,190,10,22,0x22192a);
  for(const x of [110,470]) box(x,333,-202,18,927,116,0x49232a);
  for(let row=0;row<5;row++){
    const y=20+row*155;
    box(305,y,-197,403,17,146,0x723d33);
    box(305,y-6,-122,403,3,5,0xbe7944);
    if(row===2)continue;
    for(let i=0;i<13;i++){
      const x=134+26*i,h=64+(i*27+row*41)%65;
      const c=[0x62323b,0x334252,0x834840,0x855438,0x493345][(row+i)%5];
      box(x,y-9-h/2,-187,23,h,90,c);
      for(const k of [14,h-13])box(x,y-9-k,-141,21,3,3,0xd39c55);
    }
  }
  for(const x of [347,395,443]){
    const ring=new T.Mesh(new T.TorusGeometry(11,3,8,28),new T.MeshStandardMaterial({color:0xd49248}));
    const y=x===395?208:222;
    ring.position.set(x,-y,-170);
    scene.add(ring);
    box(x,y+34,-170,6,45,6,0xb8844d);
    box(x+5,y+50,-170,12,6,6,0xb8844d);
    box(x+5,y+41,-170,12,4,6,0xb8844d);
  }
  const warm=new T.PointLight(0xffb357,1,1000,2);
  warm.position.set(351,-142,35);
  const cyan=new T.PointLight(0x48ffdf,1,920,2);
  cyan.position.set(322,-562,90);
  scene.add(warm,cyan,new T.AmbientLight(0xbacbff,0.63));
  return {
    paint(frame:number,light:number){
      camera.position.set(225+12*Math.sin(frame/52),-400,860-35*smooth(0,176,frame));
      warm.intensity=156000*(1-light);
      cyan.intensity=36000*light;
      renderer.render(scene,camera);
    },
    dispose(){
      scene.traverse(obj=>{if(obj instanceof T.Mesh){obj.geometry.dispose();obj.material.dispose()}});
      renderer.dispose();
    }
  }
}

function illustrate(ctx:CanvasRenderingContext2D,f:number,light:number){
  ctx.setTransform(2.4,0,0,2.4,0,0);
  ctx.clearRect(0,0,450,800);
  ctx.lineCap='round';
  const E=(x:number,y:number,w:number,h:number,c:string)=>{
    ctx.fillStyle='#'+c;ctx.beginPath();ctx.ellipse(x,y,w,h,0,0,2*Math.PI);ctx.fill();
  };
  const R=(x:number,y:number,w:number,h:number,c:string)=>{
    ctx.fillStyle='#'+c;ctx.fillRect(x,y,w,h);
  };
  const L=(x:number,y:number,x2:number,y2:number,width:number,c:string)=>{
    ctx.strokeStyle='#'+c;ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x2,y2);ctx.stroke();
  };
  const P=(c:string,...points:number[][])=>{
    ctx.fillStyle='#'+c;ctx.beginPath();ctx.moveTo(points[0][0],points[0][1]);
    for(const [x,y,u,v] of points.slice(1)){
      if(u===undefined)ctx.lineTo(x,y);else ctx.quadraticCurveTo(x,y,u,v);
    }
    ctx.closePath();ctx.fill();
  };
  const G=(x:number,y:number,w:number,h:number,c:string,a:number)=>{
    ctx.save();ctx.translate(x,y);ctx.scale(w,h);
    ctx.globalAlpha*=a;
    const g=ctx.createRadialGradient(0,0,0,0,0,1);
    g.addColorStop(0,'#'+c);g.addColorStop(1,'#'+c+'00');
    ctx.fillStyle=g;ctx.fillRect(-1,-1,2,2);ctx.restore();
  };
  const night=light>.5;
  const tint=(a:string,b:string)=>{
    const left=parseInt(a,16),right=parseInt(b,16);
    return [16,8,0].map(s=>Math.round((left>>s&255)*(1-light)+(right>>s&255)*light).toString(16).padStart(2,'0')).join('');
  };
  ctx.save();ctx.globalAlpha=.45;
  for(let j=0;j<43;j++){
    const x=(j*29)%99,y=(j*53+f*7)%690;
    L(x,y,x-4,y+17,.9,'84b9dc');
  }
  ctx.restore();
const ink='170F20',gold=tint('E5AB51','C99956'),brass=tint('9B5133','675260'),skin=tint('FFE2BA','86DDD4'),shade=tint('D89474','56607F'),hair='211625',paper=tint('F0CC9F','7C90A2'),vest=tint('912E3C','462438'),wood=tint('5C3031','282138')
if(night)G(335,265,392,403,'0A0824',.83)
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
P(ink,[38,671],[49,518,102,477],[189,452],[238,516],[267,679])
P(vest,[62,663],[77,501],[159,457],[219,502],[253,668])
P('4A1D34',[48,670],[91,495],[121,610],[227,650],[238,674])
P(paper,[109,474],[175,543],[193,464])
L(176,543,199,657,3,ink)
for(let y of [555,588,621]){E(182+(y-555)*.2,y,7,7,ink);
E(183+(y-555)*.2,y-1,5,5,gold)}
P(ink,[175,491],[139,477],[135,514],[176,501],[204,513],[204,475]);
E(174,495,11,10,'381729')
for(let [x,y,u,v,w] of [[87,521,61,593,52],[61,593,76,650,38],[210,516,231,551,45],[233,551,296,439,31]]){L(x,y,u,v,w+8,ink);
L(x,y,u,v,w,y===521||y===516?paper:skin)}
L(38,579,89,589,26,ink);
L(38,579,89,589,19,paper)
L(207,566,246,577,23,ink);
L(207,566,246,577,16,paper)
// The head pivots at the collar. Hands stay locked on the counter and lid.
ctx.save();

ctx.translate(162,470+2*Math.sin(f/17));

ctx.rotate(.037*smooth(16,48,f)-.058*smooth(94,137,f));

ctx.translate(-162,-470);

E(22,364,24,33,ink);
E(23,363,19,26,shade)
E(303,357,24,32,ink);
E(303,357,18,26,shade)
P(ink,[20,303],[25,206,162,201],[309,198,312,320],[328,435,255,461],[223,476,143,475],[31,478,20,387])
P(shade,[25,303],[30,212,162,207],[303,203,307,320],[321,431,252,456],[218,470,143,469],[37,471,25,387])
if(!night)P(skin,[57,268],[102,192,229,219],[304,239,307,321],[321,426,255,451],[185,469,110,447],[60,407,57,268])
else P(skin,[52,418],[170,417,286,314],[299,349,310,350],[313,445,242,458],[125,488,52,418])
P(hair,[15,391],[14,338],[1,287],[38,219,98,207],[34,186,63,145],[76,170,110,150],[232,72,235,204],[287,201,332,250],[308,332],[281,266,247,251],[227,234,214,262],[126,213,54,280],[42,324,63,399])
P(tint('E8CDBD','72738B'),[86,180],[200,75,210,243],[174,132,86,180])
P('493248',[17,290],[49,226,111,232],[52,244,17,290])
for(let [x,y] of [[118,337],[241,329]]){ctx.save();

const blink=Math.max(0,1-Math.abs(f-31)/3,1-Math.abs(f-90)/3,1-Math.abs(f-161)/3);

ctx.translate(0,y);
ctx.scale(1,1-.96*blink);
ctx.translate(0,-y);

E(x,y,47,46,ink);
E(x,y,44,43,tint('FFF5DF','B4EBDF'));
P(shade,[x-44,y-3],[x-43,y-65,x+20,y-48],[x+51,y-37,x+44,y-3]);
L(x-44,y-3,x+44,y-3,4,ink);
const glance=smooth(12,21,f)-smooth(114,120,f);

const px=x+3+glance*12,py=y+5+glance*9;

E(px,py,7,9,ink);
E(px+2,py-3,2,2,'FFFDDC');
ctx.restore()}
P(ink,[65,288],[157,300],[161,314],[63,309]);
P(ink,[191,293],[272,265],[280,286],[197,309])
if(f>=123){P(ink,[131,400],[173,420,213,389],[182,447,131,400]);
P('D0FAE8',[146,406],[180,416,201,398],[177,425,146,406])}else P(ink,[137,404],[174,422,206,397],[184,434,137,404])
for(let i=0;
i<10;
i++){let x=283+i*.5,y=361+i*10;
E(x,y,3.6,6,gold);
E(x,y,1.7,3.5,ink)}
for(let r of [48,46,42,40]){let color=r===48||r===42?ink:gold;
for(let i=0;
i<250;
i++)E(238+Math.cos(i*.026)*r,339+Math.sin(i*.026)*r,1.8,1.8,color)}
ctx.save();
ctx.globalAlpha=.25+.75*Math.exp(-((f-126)**2)/35);
L(205,294,205,315,2.4,'FFF3A9');
L(196,305,215,305,2.4,'FFF3A9');
ctx.restore()
ctx.restore();

R(0,651,450,149,ink);
R(0,656,450,84,wood);
R(0,740,450,4,brass);
R(0,748,450,52,tint('3D2231','1E182A'))
for(let i=0;
i<22;
i++){let x=(i*101)%432,y=662+i*3;
L(x,y,x+10+i%7*10,y,1,tint('965343','393147'))}
E(95,672,83,9,ink);
E(323,669,108,12,ink)
E(80,649,43,29,ink);
E(80,649,39,24,skin)
for(let x of [51,70,89,108]){L(x-6,646,x+4,665,24,ink);
L(x-6,646,x+4,665,18,skin)}
P(ink,[234,559],[241,508,277,491],[371,491],[436,538,389,647],[373,665],[258,665],[230,638,234,559])
E(322,581,87,94,ink);
E(322,581,82,89,tint('36505A','36938E'));
E(318,577,74,81,tint('223441','1E5A65'))
G(323,596,85,84,tint('76B3A8','73FFDF'),1)
// The captive leans into the glass and knocks twice.
ctx.save();

const knock=Math.max(0,1-Math.abs(f-51)/6,1-Math.abs(f-77)/6);

ctx.translate(309,650);
ctx.rotate(.062*Math.sin(f/11)+.16*knock);

ctx.translate(-309,-650);

P('14152A',[280,653],[297,603],[275,575],[277,550],[297,533],[317,536],[324,551],[319,557],[323,572],[312,577],[310,588],[339,569],[350,541],[361,541],[352,582],[318,605],[336,651])
E(355,539,11,13,'14152A');
for(let i=0;
i<4;
i++)L(349+i*4,538,341+i*8,525-Math.sin(i)*6,4,'14152A')
L(294,609,264,586,11,'14152A');
L(264,586,269,571,8,'14152A')
ctx.restore();

if(knock>0)G(377,545,37,41,'D1FFF6',knock*.8);

E(259,547,6,14,'B2EEE4');
E(266,526,3,5,'E9FFFF');
L(385,599,374,624,4,'AAF2DB')
for(let [y,w] of [[488,60],[656,73]]){R(322-w,y-12,w*2,29,ink);
R(325-w,y-8,w*2-6,18,brass);
R(327-w,y-7,w*2-10,3,gold);
R(335-w,y-6,12,15,gold);
R(325-w,y+11,w*2-6,2,gold)}
P(ink,[257,479],[321,402,388,479]);
P(brass,[264,476],[321,417,379,476]);
E(322,448,13,13,ink);
E(322,448,9,9,gold)
L(227,550,296,436,33,ink);
L(227,550,296,436,25,skin);
L(234,547,283,467,4,shade);
P(ink,[280,458],[284,413,310,409],[329,404,363,426],[367,446,346,450],[323,434],[308,447],[298,463])
P(skin,[285,454],[289,415,310,413],[329,409,360,428],[360,443,346,445],[322,430],[303,447],[297,457])
for(let i=0;
i<3;
i++){L(314+i*14,425,309+i*13,444,18,ink);
L(314+i*14,425,309+i*13,444,12,skin)}
P(paper,[71,714],[172,685],[212,700],[126,731]);
E(183,698,5,3,ink);
L(183,698,203,683,3,'B33C3C');
L(203,683,236,688,3,'B33C3C')
if(night){G(320,578,188,198,'34F5C9',.32+.06*Math.sin(f/5));
G(314,682,137,30,'66F1DD',.38);
G(289,414,108,153,'70EADB',.32);
G(76,656,91,85,'62BCB6',.25)}else G(311,593,90,96,'71F7D4',.12)
L(86,713,147,695,1.5,brass);
L(98,716,141,704,1.5,brass);
L(122,720,165,708,1.5,brass);

  for(let i=0;i<35;i++){
    const x=(i*101+6*Math.sin(f/21+i))%450,y=(800+i*79-f*.28)%800;
    G(x,y,2,2,night?'97FFFE':'FFE7B2',.46);
  }
}

// Deterministic mono PCM. The impact starts on the visible contact frame.
function sound(){
  const rate=22050,n=rate*6;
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
    for(const f of [51,77]){
      const u=t-f/30;
      if(u>=0)value+=.38*Math.exp(-9*u)*(sine(981*u)+.4*sine(1653*u))+.18*Math.exp(-65*u)*noise;
    }
    const v=t-88/30;
    if(v>0)value+=.27*Math.exp(-3*v)*sine(55*v+2*(1-Math.exp(-20*v)))+.18*noise*Math.exp(-75*v)+.04*sine(221*t);
    if(t>4.1)value+=.08*Math.exp(-4*(t-4.1))*sine(1468*t);
    data.setInt16(44+i*2,Math.round(31000*value*smooth(0,.15,t)*(1-smooth(5.55,6,t))),true);
  }
  let raw='';
  for(let j=0;j<bytes.length;j+=8192)raw+=String.fromCharCode(...bytes.subarray(j,j+8192));
  return 'data:audio/wav;base64,'+btoa(raw);
}
function Scene(){
  const f=useCurrentFrame();
  const bg=useRef<HTMLCanvasElement>(null),fg=useRef<HTMLCanvasElement>(null);
  const world=useRef<ReturnType<typeof shop>|null>(null);
  const audio=React.useMemo(sound,[]);
  useLayoutEffect(()=>{
    world.current=shop(bg.current!);
    return ()=>world.current?.dispose();
  },[]);
  useLayoutEffect(()=>{
    const light=.23*(smooth(77,80,f)-smooth(80,83,f))+smooth(87,90,f);
    world.current!.paint(f,light);
    illustrate(fg.current!.getContext('2d')!,f,light);
  },[f]);
  const style:React.CSSProperties={position:'absolute',width:'100%',height:'100%'};
  const zoom=1+.045*smooth(0,165,f);
  return <AbsoluteFill style={{background:'#121125',overflow:'hidden'}}>
    <AbsoluteFill style={{transform:'scale('+zoom+')',transformOrigin:'38% 54%'}}>
      <canvas width={1080} height={1920} ref={bg} style={style}/>
      <canvas width={1080} height={1920} ref={fg} style={style}/>
    </AbsoluteFill>
    <Audio src={audio} />
  </AbsoluteFill>;
}
registerRoot(()=> <Composition id="Pawn" component={Scene} width={1080} height={1920} fps={30} durationInFrames={180}/>);
