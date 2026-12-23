// One door to every sound the game can draw, by name. Used by the worker, and by the page when workers are blocked.
//   i:harp:60  one note of an instrument    s:<name>  an effect    v:<creature>:<call>  a creature's voice    a:<name>  a stretch of surroundings
import { INST } from './instruments.js';
import { effect } from './sfx.js';
import { cry } from './voice.js';
import { scenery } from './ambience.js';
import { roomEcho } from './rooms.js';
export function make(key) {
  const [k, a, b] = key.split(':'); if (k === 'i') return INST[a].make(+b); if (k === 's') return effect(key.slice(2)); if (k === 'v') return cry(a, b); if (k === 'a') return scenery(key.slice(2)); if (k === 'r') return roomEcho(a, +b); return null;
}
