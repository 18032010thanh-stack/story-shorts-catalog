import {stormSolids} from '../../engine/kits/stormtown/layout';
export const SOLIDS=stormSolids();
export const LOGIC_SOLIDS=SOLIDS.filter(b=>b[2]<1);
export const GATE_WAIVERS:{key:string;kind:string;why:string}[]=[];
