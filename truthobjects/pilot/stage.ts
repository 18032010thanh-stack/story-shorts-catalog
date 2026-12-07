import {TOTAL,shotAt,type V3} from '../../engine/core/clock';
import {seq,type PersonP} from '../../engine/chars/rig';
import type {CarP,MeterP,Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
import {WORDS_REAL as W,EV} from './timeline';
export {TOTAL,shotAt};
export type Stage={people:PersonP[];carts:CartP[];extra:string[];cars:CarP[];meters:MeterP[];things:Things;clock:number;nStoryCars:number};
export const P={elder:[.45,0,-10] as V3,observer:[-.65,0,-9.75] as V3,listener:[1.55,0,-10.55] as V3};
const L=Math.round(W[EV.lie][1]*30),D=EV.vanish;
export function stage(f:number):Stage {
 const people:PersonP[]=[
 {who:'bellringer',p:P.elder,...seq(f,[[0,'holdOut','smug'],[Math.max(1,L-15),'holdUp','proud'],[D+11,'handOut','dumbstruck'],[D+22,'recoil','shock'],[D+36,'tremble','worried']]),prop:'cup',propUntil:D,propHand:'R',seed:1.7,say:W.slice(EV.lie,EV.lieEnd+1),faces:[[0,'smug'],[Math.max(1,L-15),'proud'],[D+2,'dumbstruck'],[D+13,'shock'],[D+36,'worried']],gaze:f<D?[P.observer[0],1.4,P.observer[2]]:[P.elder[0]-.35,1.3,P.elder[2]+.1],beats:[[D+2,'gasp'],[D+9,'flinch']]},
 {who:'inventor',p:P.observer,...seq(f,[[0,'idle','neutral'],[Math.max(1,L-7),'lookSide','suspicious'],[D+5,'jawDrop','surprised'],[D+29,'point','grin']]),seed:4.3,faces:[[0,'neutral'],[Math.max(1,L-7),'suspicious'],[D+5,'gasp'],[D+29,'grin']],gaze:[P.elder[0],1.4,P.elder[2]],beats:[[D+5,'gasp'],[D+15,'lean']]},
 {who:'townB',p:P.listener,...seq(f,[[0,'cross','smug'],[D+10,'jawDrop','surprised'],[D+32,'pointLaugh','laugh']]),seed:8.2,laughStyle:1,faces:[[0,'smug'],[D+10,'surprised'],[D+32,'laugh']],gaze:[P.elder[0],1.4,P.elder[2]],beats:[[D+10,'flinch']]}
 ];
 return {people,carts:[],extra:[],cars:[],meters:[],things:{},clock:9,nStoryCars:0};
}
