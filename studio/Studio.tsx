import React,{useLayoutEffect,useRef} from 'react';
import {AbsoluteFill,Audio,Composition,registerRoot,useCurrentFrame,useVideoConfig} from 'remotion';
import episode from './episode.json';
import {compile,pose} from './library';
import {shop} from './room';
import {paint} from './paint';
import {sound} from './audio';

const plan=compile(episode);
export function CounterScene(){
  const f=useCurrentFrame();
  const {width,height}=useVideoConfig();
  const state=pose(plan,f);
  const bg=useRef<HTMLCanvasElement>(null),fg=useRef<HTMLCanvasElement>(null);
  const world=useRef<ReturnType<typeof shop>|null>(null);
  const audio=React.useMemo(()=>sound(plan),[]);
  useLayoutEffect(()=>{
    world.current=shop(bg.current!);
    return ()=>world.current?.dispose();
  },[width,height]);
  useLayoutEffect(()=>{
    world.current!.paint(state);
    paint(fg.current!.getContext('2d')!,state);
  },[f,width,height]);
  const style:React.CSSProperties={position:'absolute',width:'100%',height:'100%'};
  const [x,y]=state.origin;
  return <AbsoluteFill style={{background:'#121125',overflow:'hidden'}}>
    <AbsoluteFill style={{transform:'scale('+state.zoom+')',transformOrigin:(100*x/450)+'% '+(100*y/800)+'%'}}>
      <canvas width={width} height={height} ref={bg} style={style}/>
      <canvas width={width} height={height} ref={fg} style={style}/>
    </AbsoluteFill>
    <Audio src={audio}/>
  </AbsoluteFill>;
}
registerRoot(()=> <>
  <Composition id="Preview" component={CounterScene} width={540} height={960} fps={30} durationInFrames={plan.frames}/>
  <Composition id="Video" component={CounterScene} width={1080} height={1920} fps={30} durationInFrames={plan.frames}/>
</>);
