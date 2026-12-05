import {K,type Take,type Props,type Kick,type Whip,type Flash} from '../../engine/camera/takes_api';
import {SHOT_REAL as R,WORDS_REAL as W} from './timeline';
const t=(i:number)=>W[i][1]; const e=(i:number)=>W[i][2];
export const PROPS:Props={safe:[[81.5,.86,5.03],[.57,.78,.36]],ledger:[[80.3,.91,5.7],[.23,.03,.16]]};
export const TAKES:Take[]=[
{name:'hookTown',why:'show coin and shopping evidence then the empty hand',keys:[K(R.hookTown,['arms:shopper','paperboy'],'FS',5,4,47,{key:'arms:shopper',zoom:.8}),K(2.25,'arms:shopper','MCU',5,5,43,{move:'push',key:'arms:shopper'}),K(e(13)+.35,'arms:shopper','MCU',8,5,43,{move:'arc',key:'arms:shopper'})]},
{name:'ruleReveal',keys:[K(R.ruleReveal,['shopper','paperboy'],'FS',8,4,49),K(6.8,'paperboy','MS',5,4,45,{shot:'follow',follow:'track',track:8,move:'arc',zoom:.8})]},
{name:'bakerLie',keys:[K(R.bakerLie,['arms:baker','paperboy'],'FS',8,3,50),K(t(35)-.22,'arms:baker','MCU',2,5,44,{move:'push',key:'arms:baker',zoom:.85}),K(e(44)-.15,'arms:baker','MCU',6,5,43,{move:'arc',key:'arms:baker'})]},
{name:'bakerGone',keys:[K(R.bakerGone,'arms:baker','MS',6,4,46,{key:'arms:baker'}),K(16.5,['baker','paperboy'],'FS',8,4,49,{move:'pull'})]},
{name:'copLie',keys:[K(R.copLie,['cop','paperboy'],'FS',-6,4,48,{zoom:.8}),K(t(70),'cop','MS',-5,4,46,{move:'push'}),K(e(75)-.2,'arms:cop','MS',-6,4,43,{move:'push',key:'arms:cop',zoom:.7})]},
{name:'copGone',keys:[K(R.copGone,'arms:cop','MS',-5,5,45,{key:'arms:cop',zoom:.7}),K(25.8,['cop','paperboy'],'FS',-4,4,48,{move:'pull'})]},
{name:'townPanic',keys:[K(R.townPanic,'paperboy','WS',-10,5,53,{shot:'follow',follow:'track',track:8,zoom:.85}),K(30.1,'grandma','MS',-10,5,45,{move:'glide',zoom:.85,dur:1.2}),K(31.7,'teacher','MS',-10,5,45,{move:'glide',zoom:.85}),K(33.2,'paperboy','FS',-10,4,48,{shot:'follow',follow:'track',track:8,move:'glide',zoom:.8})]},
{name:'bankerIntro',keys:[K(R.bankerIntro,['banker','paperboy'],'FS',6,3,49,{zoom:.78}),K(t(116),'arms:banker','MCU',8,4,44,{move:'push',key:'arms:banker'})]},
{name:'windowCheck',keys:[K(R.windowCheck,['banker','paperboy'],'WS',8,5,48,{zoom:.72,shot:'follow',follow:'tilt',track:30,lead2:0}),K(R.revealSafe-.35,'paperboy','FS',8,5,43,{shot:'follow',follow:'tilt',track:25,lead2:0,move:'push',zoom:.85})]},
{name:'revealSafe',enter:{kind:'cut'},keys:[K(R.revealSafe,'prop:safe','FS',-10,8,49,{key:'prop:safe'}),K(43.65,'prop:ledger','CU',0,60,45,{move:'glide',key:'prop:ledger'})]},
{name:'bankerLie',enter:{kind:'cut'},keys:[K(R.bankerLie,['banker','paperboy'],'FS',5,4,51,{zoom:.78}),K(48.4,'arms:banker','MCU',6,4,43,{move:'push',key:'arms:banker'}),K(e(160)+.28,'arms:banker','MCU',7,4,43,{move:'arc',key:'arms:banker'})]},
{name:'bankerExposed',keys:[K(R.bankerExposed,'arms:banker','MS',-14,7,46,{zoom:.85}),K(55.9,['banker','cop'],'FS',-12,8,49,{move:'pull',zoom:.82}),K(58.0,['paperboy','grandma','teacher'],'FS',5,5,48,{move:'glide',zoom:.78})]}
];
export const KICKS:Kick[]=[];export const WHIPS:Whip[]=[];export const FLASHES:Flash[]=[];
