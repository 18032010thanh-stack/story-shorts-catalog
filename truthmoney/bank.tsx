import React,{useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../../engine/look/look';
import {drawTiles,drawWood,drawSign} from '../../engine/look/draw';
type V=[number,number,number];
export const SAFE_CENTER:V=[61.5,0.88,5.0];
export const LEDGER_CENTER:V=[60.3,0.92,5.7];
export const BankVaultInsert=()=>{
 const m=useMemo(()=>({wall:lookToon({color:'#f0dfc3'}),floor:lookToon({map:drawTiles()}),wood:lookToon({map:drawWood('#a86f3e')}),steel:lookToon({color:'#65717a'}),dark:lookToon({color:'#28313d'}),trim:lookToon({color:'#b9bdba'}),paper:lookToon({color:'#f0e6ca'}),ledger:new THREE.MeshBasicMaterial({map:drawSign(['BANKER','ALL FUNDS','WITHDRAWN'],{bg:'#f0e6ca',fg:'#8f322b'})})}),[]);
 const B=({p,s,mat}:{p:V;s:V;mat:THREE.Material})=><mesh position={p} material={mat}><boxGeometry args={s}/></mesh>;
 return <>
  <B p={[61,-.08,5.25]} s={[3.5,.16,3.3]} mat={m.floor}/>
  <B p={[61,1.5,3.64]} s={[3.5,3,.12]} mat={m.wall}/>
  <B p={[62.75,1.5,5.25]} s={[.12,3,3.3]} mat={m.wall}/>
  <B p={[61.5,.85,4.73]} s={[1.06,1.5,.16]} mat={m.dark}/>
  <B p={[61.0,.85,5.0]} s={[.12,1.5,.65]} mat={m.steel}/>
  <B p={[62.0,.85,5.0]} s={[.12,1.5,.65]} mat={m.steel}/>
  <B p={[61.5,1.56,5.0]} s={[1.06,.12,.65]} mat={m.steel}/>
  <B p={[61.5,.16,5.0]} s={[1.06,.12,.65]} mat={m.steel}/>
  <B p={[61.5,.69,5.02]} s={[.88,.07,.49]} mat={m.trim}/>
  <group position={[62.06,.85,5.34]} rotation={[0,-1.75,0]}><B p={[-.51,0,0]} s={[1.02,1.45,.13]} mat={m.steel}/><B p={[-.52,0,.09]} s={[.23,.065,.08]} mat={m.trim}/><B p={[-.1,.52,.04]} s={[.13,.16,.13]} mat={m.trim}/><B p={[-.1,-.52,.04]} s={[.13,.16,.13]} mat={m.trim}/></group>
  <B p={[60.3,.8,5.7]} s={[.82,.12,.62]} mat={m.wood}/>
  {[-.32,.32].flatMap(x=>[-.23,.23].map(z=><B key={x+','+z} p={[60.3+x,.36,5.7+z]} s={[.09,.72,.09]} mat={m.wood}/>))}
  <B p={[60.3,.88,5.7]} s={[.44,.035,.32]} mat={m.paper}/>
  <mesh position={[60.3,.901,5.7]} rotation={[-Math.PI/2,0,0]} material={m.ledger}><planeGeometry args={[.42,.30]}/></mesh>
 </>;
};
