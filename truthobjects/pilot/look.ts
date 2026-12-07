import type {Tod} from '../../engine/look/look';
import {rgb,type MoodKey,type FxEvent} from '../../engine/look/moods';
export const TOD:[number,Tod][]=[[0,'golden']];
export const INTERIOR={shots:[] as string[],centre:[0,0] as [number,number],pool:[0,0,0] as [number,number,number],lamp:[0,2.3,0] as [number,number,number],lampPt:[0,2.25,0] as [number,number,number],cool:[0,2.2,0] as [number,number,number],warm:[0,2.7,0] as [number,number,number]};
export const MOOD=(_f:number)=>0;
export const MOODS:MoodKey[]=[{at:0,mood:'golden',o:{fogCol:rgb('#c9c08c'),fogD:.0024,fogH:.05},scene:{sunAzWorld:-61}}];
export const FX:FxEvent[]=[];
export const TRANSITIONS=[{at:'evidence',kind:'cut' as const},{at:'reaction',kind:'cut' as const}];
export const CAPTIONS=[{from:0,to:10,y:.17}];
