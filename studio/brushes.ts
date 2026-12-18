import {Pose} from './library';
export function brushes(ctx:CanvasRenderingContext2D,p:Pose){
  const {frame:f,light,shot}=p;
  ctx.setTransform(ctx.canvas.width/450,0,0,ctx.canvas.height/800,0,0);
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
const ink='170F20',gold=tint('E5AB51','C99956'),brass=tint('9B5133','675260'),skin=tint('FFE2BA','86DDD4'),shade=tint('D89474','56607F'),hair=shot.actor.hair,paper=tint('F0CC9F','7C90A2'),vest=tint(shot.actor.vest,'35203C'),wood=tint('5C3031','282138')

  return {ctx,p,f,light,E,R,L,P,G,night,tint,ink,gold,brass,skin,shade,hair,paper,vest,wood};
}
export type Brush=ReturnType<typeof brushes>;
