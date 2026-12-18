import {brushes} from './brushes';
import {torso,face,gripLid,restingHand} from './actors';
import {counter,jar,ticket} from './objects';
import {rainAndLamp,glowAndDust} from './lighting';

import type {Pose} from './library';

export function paint(ctx:CanvasRenderingContext2D,state:Pose){
  const brush=brushes(ctx,state);
  rainAndLamp(brush);
  torso(brush);
  face(brush);
  counter(brush);
  restingHand(brush);
  jar(brush);
  gripLid(brush);
  ticket(brush);
  glowAndDust(brush);
}
