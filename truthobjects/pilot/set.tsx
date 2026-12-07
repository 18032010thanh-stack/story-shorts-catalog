import React from 'react';
import {StormTown,Barn,Atmos} from '../../engine/kits/stormtown';
export const AUDIO:{voice:string|null;bed:string|null}={voice:'truthobjects/voice.wav',bed:null};
export const useSetData=()=>null;
export const SetBefore:React.FC<any>=({f})=><><Atmos look="golden" t={f/30} shadowAt={[.45,0,-10]} shadowR={15}/><StormTown/><Barn/></>;
export const SetAfter:React.FC<any>=()=>null;
