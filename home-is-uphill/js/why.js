// Why you are on this island, in one or two plain sentences. It changes as you find out more, and it stands under the map.
import { ISLE } from './isle.js';
const KETTLE = t => t.step > 4 ? 'Mum and Mina have gone to Cinder Island to look for me. Someone is lighting our lamp at home.' : t.step ? 'You can only see the way home through the rocks from the top of this mountain. And Dad’s float washed up here, so somebody may have seen him.' : 'Dad’s float washed up on this island. Ask about him. Then climb to the top, to see the way home through the rocks.';
export const why = J => (ISLE.why || KETTLE)(J.trip, J);
