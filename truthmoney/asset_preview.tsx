import React,{useLayoutEffect} from 'react';
import {registerRoot,Composition,AbsoluteFill,useCurrentFrame,useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {Character} from '../../engine/chars/rig';
import type {Who,PropK} from '../../engine/chars/charparts';
import {BankVaultInsert} from './bank';
const items:[Who,PropK][]=[['shopper','coinOne'],['baker','coinThree'],['shopper','breadBag'],['baker','breadWhole'],['baker','breadBitten'],['paperboy','newspaper'],['cop','walletFull'],['cop','walletEmpty'],['banker','pouchFull'],['banker','pouchEmpty']];
function Cam({p,t}:{p:[number,number,number];t:[number,number,number]}){const {camera}=useThree();useLayoutEffect(()=>{camera.position.set(...p);camera.lookAt(...t);camera.layers.enableAll();camera.updateMatrixWorld(true);},[camera,p,t]);return null;}
function Catalog(){const f=useCurrentFrame(),{width,height}=useVideoConfig(),vault=f>=items.length,ledger=f===11,item=items[f],p:[number,number,number]=vault?(ledger?[60.3,2.2,6.4]:[60.5,1.8,8.2]):[0,.85,4.1],t:[number,number,number]=vault?(ledger?[60.3,.9,5.7]:[61.2,.9,5.0]):[0,.85,0];
return <AbsoluteFill><ThreeCanvas width={width} height={height} camera={{fov:vault?(ledger?26:45):34,near:.04,far:200}}><color attach="background" args={['#e9e3d7']}/><Cam p={p} t={t}/><ambientLight intensity={1.3}/><directionalLight position={[60,5,10]} intensity={1.8}/><directionalLight position={[2,5,4]} intensity={1.1}/>{vault?<BankVaultInsert/>:<Character c={{who:item[0],p:[0,0,0],act:'holdOut',expr:'neutral',prop:item[1],view:'front',blinks:'none'}} f={18} cam={new THREE.Vector3(...p)}/>}</ThreeCanvas><div style={{position:'absolute',top:14,left:14,right:14,background:'#18212c',color:'white',padding:10,textAlign:'center',font:'bold 25px Arial'}}>{vault?(ledger?'withdrawalLedger':'BankVaultInsert / safeOpen'):item.join(' / ')}</div></AbsoluteFill>}
registerRoot(()=> <Composition id="TruthmoneyAssets" component={Catalog} durationInFrames={12} fps={30} width={720} height={720}/>);
