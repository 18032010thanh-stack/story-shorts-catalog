import {key,K,type Setup,type Take,type Props,type Kick,type Whip,type Flash} from '../../engine/camera/takes_api';
import type {V3} from '../../engine/core/clock';
import {SHOT_REAL as R,WORDS_REAL as W,EV} from './timeline';
const pv=(at:number,from:V3,look:V3,fov:number,o:Partial<Setup>={})=>key(at,'pos:'+look.join(',')+',0.2','MS',{shot:'pov',from:'pos:'+from.join(','),fov,creep:2,...o});
export const PROPS:Props={};
export const TAKES:Take[]=[
 {name:'hook',why:'establish villagers and show the held cup before the denial; source Lightning plaza camera geometry',keys:[pv(R.hook,[-2.6,1.35,-5.9],[.45,1.15,-9.9],50)]},
 {name:'evidence',why:'hold the same view of the raised cup and empty hand throughout the disappearance; no cut or zoom at the event',keys:[K(R.evidence,'arms:bellringer','MCU',4,3,43,{key:'arms:bellringer',creep:0,zoom:.9})]},
 {name:'reaction',why:'reveal delayed reaction from witnesses after the disappearance is legible',keys:[K(R.reaction,['bellringer','inventor','townB'],'FS',-12,4,48,{creep:2,zoom:.85})]}
];
export const KICKS:Kick[]=[];export const WHIPS:Whip[]=[];export const FLASHES:Flash[]=[];
