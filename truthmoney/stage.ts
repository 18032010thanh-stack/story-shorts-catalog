import {TOTAL, shotAt, type V3} from '../../engine/core/clock';
import {autoGaze,pathAt} from '../../engine/core/staging';
import {seq,type PersonP,type ActName} from '../../engine/chars/rig';
import type {Expr,Who,PropK} from '../../engine/chars/charparts';
import type {CarP,MeterP,Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
import {WORDS_REAL,SHOT_START} from './timeline';
export {TOTAL,shotAt};
export type Stage={people:PersonP[];carts:CartP[];extra:string[];cars:CarP[];meters:MeterP[];things:Things;clock:number;nStoryCars:number};
type Cue=[number,ActName,Expr?];
type Actor=PersonP & {prop2?:PropK};
const end=(i:number)=>Math.ceil(WORDS_REAL[i][2]*30);
const start=(i:number)=>Math.round(WORDS_REAL[i][1]*30);
const dialogue=(a:number,b:number)=>WORDS_REAL.slice(a,b+1);
export function stage(f:number):Stage{
 const s=shotAt(f),lf=s.lf,P:Actor[]=[],K:CarP[]=[],Mt:MeterP[]=[];
 const rel=(abs:number)=>Math.max(0,abs-SHOT_START[s.name]);
 const at=(who:Who,p:V3,cues:Cue[],extra:Partial<Actor>={})=>P.push({who,p,...seq(lf,cues),...extra});
 const travel=(x:number,z:number,X:number,Z:number,a:number,b:number):V3=>{const [u,v]=pathAt([[a,x,z],[b,X,Z]],lf);return [u,0,v];};
 const kid=(p:V3,cues:Cue[],extra:Partial<Actor>={})=>at('paperboy',p,cues,{prop:'newspaper',propHand:'L',...extra});
 switch(s.name){
 case 'hookTown':
  at('shopper',[.2,0,6.2],[[0,'holdOut','neutral'],[rel(start(10)),'holdOut','fake'],[rel(end(13)),'holdOut','shock'],[rel(end(13))+7,'recoil','surprised']],{prop:f<end(13)?'coinOne':undefined,prop2:'breadBag',say:dialogue(10,13)});
  kid(travel(-1.5,6.9,-.95,6.9,0,24),[[0,'walk','neutral'],[24,'lookSide','suspicious'],[rel(end(13))+3,'jawDrop','surprised']]);
  break;
 case 'ruleReveal':
  at('shopper',[.2,0,6.2],[[0,'holdOut','worried'],[50,'shrug','sad']],{prop2:'breadBag'});
  kid(travel(-.95,6.9,-3.3,6.9,68,s.len-5),[[0,'point','surprised'],[40,'think','suspicious'],[68,'walk','neutral']]);
  break;
 case 'bakerLie':
  at('baker',[-6.7,0,6],[[0,'holdOut','happy'],[rel(start(35))-9,'eatBread','happy'],[rel(start(35))+1,'eatBread','shock'],[rel(end(37))+6,'holdOut','sheepish'],[rel(start(40)),'holdOut','fake'],[rel(end(44)),'holdOut','shock']],{view:'front',prop:f<end(37)?'breadWhole':'breadBitten',prop2:f<end(44)?'coinThree':undefined,say:dialogue(40,44)});
  kid([-5.3,0,6.9],[[0,'lookSide','neutral'],[rel(end(37))+5,'point','suspicious'],[rel(end(44))+3,'jawDrop','surprised']]);
  break;
 case 'bakerGone':
  at('baker',[-6.7,0,6],[[0,'holdOut','shock'],[28,'recoil','surprised'],[63,'holdOut','worried'],[105,'slump','sheepish']],{prop:'breadBitten'});
  kid(travel(-5.3,6.9,-4.6,6.9,115,s.len-5),[[0,'lookSide','surprised'],[75,'laugh','grin'],[115,'walk','happy']]);
  break;
 case 'copLie':
  at('cop',[9.5,0,6.1],[[0,'slump','closed'],[rel(start(70)),'recoil','startled'],[rel(start(70))+12,'showWallet','fake'],[rel(end(75)),'showWallet','shock']],{prop:lf>=rel(start(70))+12?(f<end(75)?'walletFull':'walletEmpty'):undefined,say:dialogue(72,75),blinks:[]});
  kid(travel(8,6.9,8.4,6.9,0,25),[[0,'walk','neutral'],[25,'wave','happy'],[rel(start(70))+4,'recoil','surprised']]);
  break;
 case 'copGone':
  at('cop',[9.5,0,6.1],[[0,'showWallet','shock'],[32,'showWallet','worried'],[75,'tremble','surprised'],[108,'showWallet','sheepish']],{prop:'walletEmpty',tilt:lf>75?.16:0});
  kid([8.4,0,6.9],[[0,'lookSide','surprised'],[60,'laugh','grin'],[110,'think','neutral']]);
  break;
 case 'townPanic':
  kid(travel(10.9,8.25,15,8.25,0,s.len-1),[[0,'walk','worried']],{pace:1.2});
  at('grandma',[11,0,5.8],[[0,'lookSide','worried'],[30,'facepalm','scared'],[90,'cower','worried']]);
  at('teacher',[12.6,0,5.8],[[0,'idle','neutral'],[65,'headShake','worried'],[95,'wave','nervousGrin']]);
  at('oldman',travel(14,5.8,14.3,5.8,100,130),[[0,'lookSide','suspicious'],[100,'walk','worried'],[130,'cower','worried']]);
  at('shopper2',[15.8,0,5.8],[[0,'lookSide','neutral'],[115,'recoil','worried']]);
  break;
 case 'bankerIntro':
  at('banker',travel(22,6,22,6.2,45,65),[[0,'hugPouch','nervousGrin'],[48,'tremble','worried'],[90,'hugPouch','suspicious']],{prop:'pouchFull',sweat:true});
  kid(travel(19.8,6.8,21,6.8,0,70),[[0,'walk','neutral'],[70,'think','suspicious']]);
  break;
 case 'windowCheck':
  at('banker',[22,0,6.2],[[0,'hugPouch','worried']],{prop:'pouchFull'});
  const u=Math.max(0,Math.min(1,(lf-15)/Math.max(1,s.len-25))), sm=u*u*u*(10+u*(-15+6*u));
  kid([21+2.4*sm,0,6.8+.35*sm],[[0,'think','suspicious'],[15,'walk','suspicious'],[s.len-10,'lookSide','surprised']],{pace:1.5,gaze:[23.4,1.25,4.12]});
  break;
 case 'revealSafe':break;
 case 'bankerLie':
  at('banker',[22,0,6.2],[[0,'hugPouch','worried'],[rel(start(148)),'holdUp','fake'],[rel(end(160)),'hugPouch','shock']],{prop:f<end(160)?'pouchFull':'pouchEmpty',say:dialogue(153,160)});
  kid(travel(23.4,7.15,23.3,6.9,0,45),[[0,'walk','suspicious'],[45,'point','stern'],[rel(end(160))+3,'jawDrop','surprised']]);
  break;
 case 'bankerExposed':
  at('banker',travel(22,6.2,23.3,6.2,rel(start(173)),Math.min(s.len-20,rel(start(173))+80)),[[0,'hugPouch','shock'],[rel(start(165)),'slump','sheepish'],[rel(start(173)),'walk','sad']],{prop:'pouchEmpty'});
  at('cop',travel(23.35,6.2,24.65,6.2,rel(start(173)),Math.min(s.len-20,rel(start(173))+80)),[[0,'hips','stern'],[rel(start(173)),'walk','stern']]);
  kid(travel(23.3,6.9,21.2,7.15,0,65),[[0,'walk','neutral'],[65,'point','stern'],[rel(start(173))-5,'lookSide','calm'],[rel(start(178)),'wave','happy']]);
  at('grandma',[19.7,0,6.05],[[0,'cower','worried'],[rel(start(173))+10,'cheer','happy']]);
  at('teacher',[20.1,0,7.35],[[0,'lookSide','worried'],[rel(start(173))+10,'nod','happy']]);
  break;
 }
 autoGaze(P,Mt);
 return {people:P,carts:[],extra:[],cars:K,meters:Mt,things:{},clock:9+f/30/120,nStoryCars:K.length};
}
