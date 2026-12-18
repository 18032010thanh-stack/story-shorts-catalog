import {pose,Plan} from './library';
import {paint} from './paint';
import assert from 'node:assert/strict';

// Execute the very same foreground renderer in Node. Catch invalid geometry and
// canvas state leaks before starting Chromium. No bitmaps are allocated.
export function verifyDrawing(plan:Plan) {
  let depth=0, frame=0, marks=0;
  const point=(...args:number[])=>{
    if(!args.every(Number.isFinite))throw Error('Non-finite geometry at '+frame);
  };
  const noop=()=>{};
  const gradient={addColorStop(pos:number,c:string){
    assert(pos>=0&&pos<=1&&/^#[0-9a-f]{6,8}$/i.test(c),'gradient at '+frame);
  }};
  const ctx={
    canvas:{width:540,height:960},globalAlpha:1,
    save(){depth++},
    restore(){assert(--depth>=0,'restore without save at '+frame);this.globalAlpha=1},
    moveTo:point,lineTo:point,quadraticCurveTo:point,translate:point,scale:point,
    arc:point,rotate:point,setTransform:point,clearRect:point,
    ellipse(...v:number[]){point(...v);assert(v[2]>0&&v[3]>0,'bad ellipse at '+frame)},
    fillRect(...v:number[]){point(...v);marks++},
    beginPath:noop,closePath:noop,clip:noop,fill(){marks++},stroke(){marks++},
    createRadialGradient(...v:number[]){point(...v);return gradient},
  };
  const instrumented=new Proxy(ctx,{
    set(target,key,value){
      if((key==='fillStyle'||key==='strokeStyle')&&value!==gradient)
        assert(/^#[0-9a-f]{6}$/i.test(value),'bad color at '+frame);
      if(key==='globalAlpha')assert(value>=0&&value<=1,'bad alpha at '+frame);
      return Reflect.set(target,key,value);
    }
  }) as unknown as CanvasRenderingContext2D;
  for(frame=0;frame<plan.frames;frame++){
    marks=0;
    paint(instrumented,pose(plan,frame));
    assert(depth===0&&marks>0,'empty drawing or stack leak at '+frame);
  }
}
