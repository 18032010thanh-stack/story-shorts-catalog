from pathlib import Path
import sys
base=Path(sys.argv[1])
p=base/"src/engine/chars/charparts.ts"
s=p.read_text(encoding="utf-8")
names=["coinOne","coinThree","breadBag","breadWhole","breadBitten","newspaper","walletFull","walletEmpty","pouchFull","pouchEmpty"]
needle="export type PropK = 'drop' | 'hammer' | 'pistol' | 'rod' | 'glass' | 'bucket' | 'crucifix' | 'cup' | 'keg';"
assert s.count(needle)==1
s=s.replace(needle,needle[:-1]+" | "+" | ".join(repr(n) for n in names)+";")
needle="cup: true, keg: true};"
assert s.count(needle)==1
s=s.replace(needle,"cup: true, keg: true, "+", ".join(n+": true" for n in names)+"};")
needle="export function propTex(k: PropK): PartTex {"
assert s.count(needle)==1
s=s.replace(needle,needle+r'''
  if (['coinOne','coinThree','breadBag','breadWhole','breadBitten','newspaper','walletFull','walletEmpty','pouchFull','pouchEmpty'].includes(k)) {
    return mk('prop:'+k, 0.46, 0.5, 0.23, 0.16, 1100, g => {
      const gold = (x:number,y:number,r:number) => {
        g.beginPath(); g.arc(x,y,r,0,Math.PI*2); fillInk(g,'#f2c23a',0.005);
        g.beginPath(); g.arc(x,y,r*0.72,0,Math.PI*2); g.strokeStyle='#b8821c'; g.lineWidth=0.003; g.stroke();
        g.font='900 '+r*1.45+'px sans-serif'; g.textAlign='center'; g.textBaseline='middle'; g.fillStyle='#9a6415'; g.fillText('$',x,y);
      };
      if(k==='coinOne'||k==='coinThree'){
        if(k==='coinThree'){gold(-0.046,-0.055,0.038);gold(0.046,-0.055,0.038);}
        gold(0,-0.065,0.041);
      } else if(k==='breadBag'){
        g.beginPath();g.moveTo(-0.095,0.005);g.lineTo(0.095,0.005);g.lineTo(0.08,0.20);g.lineTo(-0.08,0.20);g.closePath();fillInk(g,'#d6b98a',0.007);
        g.beginPath();g.ellipse(0,-0.025,0.065,0.095,-0.25,0,Math.PI*2);fillInk(g,'#d9a04a',0.006);
      } else if(k==='breadWhole'||k==='breadBitten'){
        g.beginPath();g.ellipse(0,-0.055,0.115,0.066,-0.2,0,Math.PI*2);fillInk(g,'#d9a04a',0.007);
        g.strokeStyle='#f5dfac';g.lineWidth=0.011;for(let j=-1;j<=1;j++){g.beginPath();g.moveTo(j*0.047-0.012,-0.078);g.lineTo(j*0.047+0.008,-0.037);g.stroke();}
        if(k==='breadBitten'){g.globalCompositeOperation='destination-out';g.beginPath();g.arc(0.10,-0.08,0.040,0,Math.PI*2);g.fill();g.globalCompositeOperation='source-over';g.beginPath();g.arc(0.10,-0.08,0.039,1.8,4.5);g.strokeStyle='#f3e3b9';g.lineWidth=0.009;g.stroke();}
      } else if(k==='newspaper'){
        g.beginPath();g.rect(-0.095,-0.21,0.19,0.24);fillInk(g,'#efe6d0',0.006);g.fillStyle='#241726';g.font='900 0.025px sans-serif';g.textAlign='center';g.fillText('DAILY NEWS',0,-0.177);
        for(let i=0;i<6;i++)for(const x of [-0.078,0.008]){g.fillStyle='#9a917c';g.fillRect(x,-0.15+i*0.025,0.07,0.008);}
      } else if(k==='walletFull'||k==='walletEmpty'){
        g.beginPath();g.moveTo(-0.09,-0.02);g.lineTo(-0.09,-0.112);g.lineTo(0,-0.093);g.lineTo(0.09,-0.112);g.lineTo(0.09,-0.02);g.lineTo(0,0.01);g.closePath();fillInk(g,'#6b5240',0.007);
        g.fillStyle='#392923';g.fillRect(-0.073,-0.091,0.146,0.036);if(k==='walletFull'){gold(-0.04,-0.085,0.028);gold(0.018,-0.079,0.029);}
        g.beginPath();g.moveTo(0,-0.09);g.lineTo(0,0.006);g.lineWidth=0.005;g.strokeStyle='#241726';g.stroke();
      } else {
        const full=k==='pouchFull';
        g.beginPath();g.moveTo(-0.046,-0.012);g.quadraticCurveTo(full?-0.17:-0.10,0.10,full?-0.12:-0.08,full?0.23:0.11);g.quadraticCurveTo(0,full?0.27:0.13,full?0.12:0.08,full?0.23:0.11);g.quadraticCurveTo(full?0.17:0.10,0.10,0.046,-0.012);g.closePath();fillInk(g,'#c8914a',0.008);
        g.beginPath();g.moveTo(-0.05,-0.012);g.lineTo(0.05,-0.012);g.strokeStyle='#6b5240';g.lineWidth=0.012;g.stroke();
        if(full){gold(-0.026,-0.037,0.028);gold(0.026,-0.034,0.027);}
        g.fillStyle='#825925';g.font='900 0.072px sans-serif';g.textAlign='center';g.fillText('$',0,full?0.15:0.075);
      }
    });
  }
''')
p.write_text(s,encoding="utf-8")
# Keep the original catalog unchanged; patches exist only in extracted CI tree.
