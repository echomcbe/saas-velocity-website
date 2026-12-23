export class SkiEnd { constructor(g) { this.g = g; } ready() {} off() {} play() {} update(dt) { const g = this.g; g.look.pose(dt); g.cam.update(dt, g.x.eye, g.x.W, g.x.H, g.x.calm); } }
