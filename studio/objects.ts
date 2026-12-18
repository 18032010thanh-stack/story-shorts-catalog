import {Brush} from './brushes';
export function counter(b:Brush){
  const {E,R,L,tint,ink,brass,wood}=b;
  R(0,651,450,149,ink);
  R(0,656,450,84,wood);
  R(0,740,450,4,brass);
  R(0,748,450,52,tint('3D2231','1E182A'))
  for(let i=0;i<22;i++){let x=(i*101)%432,y=662+i*3;
  L(x,y,x+10+i%7*10,y,1,tint('965343','393147'))}
  E(95,672,83,9,ink);
  E(323,669,108,12,ink)
}
export function jar(b:Brush){
  const {ctx,p,f,E,R,L,P,G,tint,ink,gold,brass,paper}=b;
  P(ink,[234,559],[241,508,277,491],[371,491],[436,538,389,647],[373,665],[258,665],[230,638,234,559])
  E(322,581,87,94,ink);
  E(322,581,82,89,tint('36505A','36938E'));
  E(318,577,74,81,tint('223441','1E5A65'))
  G(323,596,85,84,tint('76B3A8',p.shot.jar.glow),1)
  // The captive leans into the glass and knocks twice.
  ctx.save();
  const {knock}=p;
  ctx.beginPath();ctx.ellipse(322,581,79,87,0,0,2*Math.PI);ctx.clip();if(p.shot.jar.core==='shadow'){
  
  ctx.translate(309,650);
  ctx.rotate(.062*Math.sin(f/11)+.16*knock);
  ctx.translate(-309,-650);
  P('14152A',[280,653],[297,603],[275,575],[277,550],[297,533],[317,536],[324,551],[319,557],[323,572],[312,577],[310,588],[339,569],[350,541],[361,541],[352,582],[318,605],[336,651])
  E(355,539,11,13,'14152A');
  for(let i=0;i<4;i++)L(349+i*4,538,341+i*8,525-Math.sin(i)*6,4,'14152A')
  L(294,609,264,586,11,'14152A');
  L(264,586,269,571,8,'14152A')
  }else if(p.shot.jar.core==='clock'){
    E(322,578,51,51,ink);
    E(322,578,47,47,gold);
    E(322,578,42,42,paper);
    for(let i=0;i<12;i++)E(322+36*Math.sin(i*Math.PI/6),578-36*Math.cos(i*Math.PI/6),2,2,ink);
    L(322,578,307,560,5,ink);
    L(322,578,322+31*Math.sin(f/9),578-31*Math.cos(f/9),3,ink);
    E(322,578,4,4,brass);
  }else if(p.shot.jar.core==='moth'){
    ctx.translate(322,577+Math.sin(f/6)*8);
    for(const side of [-1,1]){
      ctx.save();ctx.scale(side*(.72+.26*Math.sin(f/3)),1);
      P(ink,[0,0],[69,-76,60,-23],[60,3,26,8],[58,41,17,31],[1,22,0,0]);
      P(gold,[4,0],[59,-56,54,-21],[49,3,4,0]);
      E(38,-16,6,6,ink);E(17,20,5,5,p.shot.jar.glow);
      L(0,-9,11,-27,2,ink);
      ctx.restore();
    }
    E(0,3,5,21,ink);
  }
  ctx.restore();if(knock>0)G(377,545,37,41,'D1FFF6',knock*.8);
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
}
export function ticket(b:Brush){
  const {E,L,P,ink,brass,paper}=b;
  P(paper,[71,714],[172,685],[212,700],[126,731]);
  E(183,698,5,3,ink);
  L(183,698,203,683,3,'B33C3C');
  L(203,683,236,688,3,'B33C3C')
  L(86,713,147,695,1.5,brass);
  L(98,716,141,704,1.5,brass);
  L(122,720,165,708,1.5,brass);
}
