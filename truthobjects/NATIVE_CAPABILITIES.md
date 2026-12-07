# Native capability inventory — original author ZIP
Source: skool 7 free trial story-shorts-studio(3).zip, story-shorts-studio/code/src/engine/chars/rig.tsx and charparts.ts; stormtown kit exports and both example stage.ts files. 61 ActName entries, 40 Who entries, 9 PropK entries. Availability in source is not proof of visual quality in a new shot.

## Action catalogue (all 61)
- movement/posture: idle, walk, tiredWalk, march, tired, slump, bounce, crouch, kneel, flat
- speech/gesture: talk, point, cross, flex, shrug, wink, lookSide, think, present, proud, eureka, wave, armsUp, fistShake, hips, yell, nod, headShake, scratch, lookUp, bow, pointUp, handOut, chinUp, spread
- reaction: cheer, recoil, cower, laugh, kneeSlap, bellyLaugh, wheeze, pointLaugh, facepalm, jawDrop, tremble
- object interaction: push, pull, holdOut, hammer, aim, snatch, ringRope, clap, carryKeg, gripRope, holdUp, reach, kneelHammer, holdCross, raiseCross
Native prop IDs: drop, hammer, pistol, rod, glass, bucket, crucifix, cup, keg.
No native bread, wallet, coins, money pouch in PropK. Those were Truthmoney custom extensions, not part of source.

## Chosen stock technique set (example-grounded)
- cup + seated pose + shrug: Lightning storm2; a drinking/sipping motion is not asserted merely from cup ownership.
- bucket + walk: Lightning storm2, pace 1.6. Test holdOut with bucket before production; not a verified reference combination.
- carryKeg + propUntil: Lightning powder; stock walking carriers put down keg at end.
- propFrom / propUntil: absolute frame visibility; Glassdrop uses propUntil on hammer/drop, propFrom on hammer; frame-visible state cut, no mesh disappearance effect promised.
- distinct crowd laugh reactions: Lightning laugh2, Glassdrop court/anvil. stagger offsets, laughStyle 0–3 and seed, direct gaze.
- independent faces: absolute frames, beats = wince/blink/lean/nod/gasp/pop/flinch/shake/squint/ticks.
- reaction: native jawDrop, recoil, cower, sheepish, paleShock, nervousGrin; verify combinations in pilot.
- Stock locations: StormTown, Barn, Yard, church/tower/fountain within town kit. Use exact stock placement coordinates from author set/takes before choosing camera.
- Character cast: inventor, priest, bellringer, townA–F; use original designs and clothing. No Downtown/royal court mix.
- No rig patches, no custom props, no custom shaders for pilot. Native FX optional only after visual proof. Use authored look and existing transition API per scene.

## Selection logic
Keep the supernatural lie rule, replace money with stock held objects. This is a new concept variant (TRUTH OBJECTS), not a claim that Truthmoney is repaired. Preserve prior version. If a native combination fails visual QA, adjust the choreography or story instead of immediately extending the rig. Story timing is provisional until new voice is generated.
