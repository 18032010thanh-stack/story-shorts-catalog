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
