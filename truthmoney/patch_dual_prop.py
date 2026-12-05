from pathlib import Path
import sys
base=Path(sys.argv[1]); p=base/'src/engine/chars/rig.tsx'
s=p.read_text()
s=s.replace("prop?: PropK; propHand?", "prop2?: PropK; prop?: PropK; propHand?",1)
old="const hasProp = propOn && ((c.propHand ?? 'R') === 'R') === isR;"
new="const heldProp = propOn && ((c.propHand ?? 'R') === 'R') === isR ? c.prop : ((c.propHand ?? 'R') === 'R') !== isR ? c.prop2 : undefined;\n    const hasProp = !!heldProp;"
assert old in s
s=s.replace(old,new,1).replace("PROP_UPRIGHT[c.prop!]","PROP_UPRIGHT[heldProp!]").replace("propTex(c.prop!)","propTex(heldProp!)")
p.write_text(s)

# Story-specific poses using the author's arm IK and deterministic frame clock.
needle="| 'tremble' | 'lookUp' |"
assert needle in s
s=s.replace(needle,"| 'eatBread' | 'showWallet' | 'hugPouch' | 'tremble' | 'lookUp' |",1)
needle="  holdOut: (c) =>"
assert needle in s
s=s.replace(needle,'''  eatBread: (c) => {
    const p=idle(c), k=sm(Math.min(1,c.lf/7));
    const a=armIK(0.025,HEAD_Y-0.12,1,c.view);
    p.aR=blendArm([1.25,0.45,0],a,k); p.hR='fist'; p.af=1;
    p.aL=BELLY; p.hd=-0.10*k; p.hy=-0.022*k; p.look=0.15; p.lookY=-0.026;
    p.hd+=k*0.035*Math.sin(c.lf*0.8); p.hsq=1+0.025*k*Math.sin(c.lf*0.8);
    return p;
  },
  showWallet: (c) => {
    const p=idle(c), a=armIK(0.26,0.30,1);
    p.aR=[a[0],a[1],0]; p.hR='fist'; p.af=1; p.aL=BELLY;
    p.look=0.45; p.lookY=-0.025; p.hd=-0.03; return p;
  },
  hugPouch: (c) => {
    const p=idle(c); p.aR=armIK(0.10,0.30,1);p.aL=armIK(0.08,0.19,1);
    p.hR='fist';p.hL='open';p.af=3;p.lookY=-0.018;p.hd=-0.03;return p;
  },
'''+needle,1)
p.write_text(s,encoding="utf-8")
# Shift custom artwork so the grip meets the visible object, not transparent padding.
q=base/'src/engine/chars/charparts.ts'
c=q.read_text(encoding='utf-8')
needle="0.23, 0.16, 1100, g => {"
assert needle in c
c=c.replace(needle,needle+"""
      if(k==='coinOne'||k==='coinThree')g.translate(0,0.035);
      if(k==='breadWhole'||k==='breadBitten')g.translate(0,0.045);
      if(k==='walletFull'||k==='walletEmpty')g.translate(0,0.035);
""",1)
q.write_text(c,encoding="utf-8")
# Keep Vietnamese vowel information when mapping words to the author's approximate visemes.
q=base/'src/engine/chars/lipsync.ts'
c=q.read_text(encoding='utf-8')
needle="w.toLowerCase().replace("
assert needle in c
c=c.replace(needle,"w.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase().replace(",1)
q.write_text(c,encoding='utf-8')
