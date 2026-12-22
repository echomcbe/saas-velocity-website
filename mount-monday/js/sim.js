// The rules of climbing: solid shapes, moving things, the player, and past selves. No drawing in here, so robots can test it.
const { min, max, abs, sin, cos, sqrt, hypot, floor, PI, exp, sign, atan2 } = Math;
export const FEEL = {
  run: 6.3, ground: 62, stop: 54, air: 24, jump: 8.9, up: 21, cut: 46, down: 27, fall: 40, coyote: .13, buffer: .15, reach: 1.3, radius: .32, step: .42,
  boing: 11.6, boingLow: 9.6, bigFall: 6.5, ghostFall: 9, ghosts: 7, tape: 11, void: -26,
};
export const STEP = 1 / 120;

// ---- shapes. kind 0 box, 1 cylinder (standing on its local Y), 2 ball ----
export function shape(kind, x, y, z, a, b, c, o = {}) { return { kind, l: [x, y, z], h: [a, b, c], r: o.r || null, c: [0, 0, 0], X: [1, 0, 0], Y: [0, 1, 0], Z: [0, 0, 1], R: hypot(a, kind === 0 ? b : kind === 1 ? b : 0, kind === 0 ? c : 0), ...o.tag }; }
export const box = (x, y, z, hx, hy, hz, o) => shape(0, x, y, z, hx, hy, hz, o), can = (x, y, z, r, hh, o) => shape(1, x, y, z, r, hh, r, o), ball = (x, y, z, r, o) => shape(2, x, y, z, r, r, r, o);
// rotation (yaw, pitch about local Z, roll about local X) to three axes
export function axes(yaw, pitch = 0, roll = 0) { const a = cos(yaw), b = sin(yaw), c = cos(pitch), d = sin(pitch), e = cos(roll), f = sin(roll); const X = [a * c, d, -b * c], Y0 = [-a * d, c, b * d], Z0 = [b, 0, a]; const Y = [0, 1, 2].map(i => Y0[i] * e + Z0[i] * f), Z = [0, 1, 2].map(i => Z0[i] * e - Y0[i] * f); return [X, Y, Z]; }
const mul = (A, v, o) => { const [X, Y, Z] = A, x = v[0], y = v[1], z = v[2]; o[0] = X[0] * x + Y[0] * y + Z[0] * z; o[1] = X[1] * x + Y[1] * y + Z[1] * z; o[2] = X[2] * x + Y[2] * y + Z[2] * z; return o; };
export function pose(s, p, A) {      // puts one shape where its piece is
  mul(A, s.l, s.c); s.c[0] += p[0]; s.c[1] += p[1]; s.c[2] += p[2]; if (s.r) { const q = axes(...s.r); mul(A, q[0], s.X); mul(A, q[1], s.Y); mul(A, q[2], s.Z); } else { for (let i = 0; i < 3; i++) { s.X[i] = A[0][i]; s.Y[i] = A[1][i]; s.Z[i] = A[2][i]; } }
}
const N = [0, 0, 0]; let HY = 0;
// Height of the first surface straight below (x, top, z), or -Infinity. The normal is left in N.
export function drop(s, x, top, z) {
  const ox = x - s.c[0], oy = top - s.c[1], oz = z - s.c[2]; if (abs(ox) > s.R + .01 || abs(oz) > s.R + .01) return -Infinity; const { X, Y, Z, h } = s;
  if (s.kind === 2) { const q = h[0] * h[0] - ox * ox - oz * oz; if (q < 0) return -Infinity; const y = s.c[1] + sqrt(q); if (y > top) return -Infinity; N[0] = ox / h[0]; N[1] = sqrt(q) / h[0]; N[2] = oz / h[0]; return y; }
  const lx = ox * X[0] + oy * X[1] + oz * X[2], ly = ox * Y[0] + oy * Y[1] + oz * Y[2], lz = ox * Z[0] + oy * Z[1] + oz * Z[2], dx = -X[1], dy = -Y[1], dz = -Z[1]; let t0 = 0, t1 = 1e9, ax = -1, sg = 1;
  const slab = (o, d, H, i) => { if (abs(d) < 1e-7) return abs(o) <= H; let a = (-H - o) / d, b = (H - o) / d, q = -1; if (a > b) { const w = a; a = b; b = w; q = 1; } if (a > t0) { t0 = a; ax = i; sg = q; } if (b < t1) t1 = b; return t0 <= t1; };
  if (!slab(ly, dy, h[1], 1)) return -Infinity;
  if (s.kind === 0) { if (!slab(lx, dx, h[0], 0) || !slab(lz, dz, h[2], 2)) return -Infinity; }
  else { const A = dx * dx + dz * dz, B = lx * dx + lz * dz, C = lx * lx + lz * lz - h[0] * h[0]; if (A < 1e-9) { if (C > 0) return -Infinity; } else { const D = B * B - A * C; if (D < 0) return -Infinity; const q = sqrt(D), a = (-B - q) / A, b = (-B + q) / A; if (a > t0) { t0 = a; ax = 3; } if (b < t1) t1 = b; if (t0 > t1) return -Infinity; } }
  if (ax < 0) return -Infinity; if (ax === 3) { const px = (lx + dx * t0) / h[0], pz = (lz + dz * t0) / h[0]; for (let i = 0; i < 3; i++) N[i] = X[i] * px + Z[i] * pz; } else { const V = ax === 0 ? X : ax === 1 ? Y : Z; for (let i = 0; i < 3; i++) N[i] = V[i] * sg; } return top - t0;
}
// Distance from a point to a shape (negative inside). The direction away from it is left in N.
export function away(s, x, y, z) {
  const ox = x - s.c[0], oy = y - s.c[1], oz = z - s.c[2], { X, Y, Z, h } = s; if (s.kind === 2) { const d = hypot(ox, oy, oz) || 1e-6; N[0] = ox / d; N[1] = oy / d; N[2] = oz / d; return d - h[0]; }
  const lx = ox * X[0] + oy * X[1] + oz * X[2], ly = ox * Y[0] + oy * Y[1] + oz * Y[2], lz = ox * Z[0] + oy * Z[1] + oz * Z[2]; let nx = 0, ny = 0, nz = 0, d;
  if (s.kind === 0) { const ex = abs(lx) - h[0], ey = abs(ly) - h[1], ez = abs(lz) - h[2]; if (ex <= 0 && ey <= 0 && ez <= 0) { if (ex > ey && ex > ez) { d = ex; nx = sign(lx) || 1; } else if (ey > ez) { d = ey; ny = sign(ly) || 1; } else { d = ez; nz = sign(lz) || 1; } } else { nx = max(ex, 0) * sign(lx); ny = max(ey, 0) * sign(ly); nz = max(ez, 0) * sign(lz); d = hypot(nx, ny, nz); nx /= d; ny /= d; nz /= d; } }
  else { const q = hypot(lx, lz) || 1e-6, er = q - h[0], ey = abs(ly) - h[1]; if (er <= 0 && ey <= 0) { if (er > ey) { d = er; nx = lx / q; nz = lz / q; } else { d = ey; ny = sign(ly) || 1; } } else { const a = max(er, 0), b = max(ey, 0); d = hypot(a, b); nx = lx / q * a / d; nz = lz / q * a / d; ny = b * sign(ly) / d; } }
  for (let i = 0; i < 3; i++) N[i] = X[i] * nx + Y[i] * ny + Z[i] * nz; return d;
}

const ease = x => x * x * (3 - 2 * x), cyc = (t, p) => ((t % p) + p) % p;
// Where a moving piece is at time t. Returns [dx, dy, dz, yaw, pitch, roll] in the piece's own directions.
export function motion(m, t, piece) {
  const o = [0, 0, 0, 0, 0, 0]; if (!m) return o; const k = m.t === undefined ? 0 : m.t;
  if (m.k === 'spin') o[3] = (t + k) * m.v; else if (m.k === 'swing') { const a = m.a * sin((t + k) / m.p * PI * 2); o[4] = a; o[0] = sin(a) * m.l; o[1] = (1 - cos(a)) * m.l; }
  else if (m.k === 'slide') { const q = cyc(t + k, m.p) / m.p, w = m.w || .12, u = q < w ? 0 : q < .5 ? ease((q - w) / (.5 - w)) : q < .5 + w ? 1 : 1 - ease((q - .5 - w) / (.5 - w)); o[0] = m.d[0] * u; o[1] = m.d[1] * u; o[2] = m.d[2] * u; }
  else if (m.k === 'pop') { const q = cyc(t + k, m.p), up = m.h; if (q < .16) o[1] = up * (q / .16); else if (q < .5) o[1] = up; else if (q < 1.1) o[1] = up * (1 - ease((q - .5) / .6)); }
  else if (m.k === 'light') { const q = cyc(t + k, m.p), g = m.g; const u = q < g ? 0 : q < g + .35 ? ease((q - g) / .35) : q < m.p - .35 ? 1 : 1 - ease((q - m.p + .35) / .35); o[2] = -m.d * u; }
  else if (m.k === 'wobble') { o[5] = m.a * sin((t + k) / m.p * PI * 2); o[4] = m.a * .6 * sin((t + k) / m.p * PI * 2 * .73 + 1); }
  else if (m.k === 'sink') o[1] = -piece.sunk;
  return o;
}

export class World {
  constructor(level) {
    this.level = level; this.t = 0; this.still = []; this.movers = []; this.grid = new Map(); this.stamp = 0;
    for (const q of level.pieces) { q.A = axes(q.yaw, q.pitch || 0, q.roll || 0); q.P = [...q.at]; q.sunk = 0; for (const s of q.shapes) { s.piece = q; pose(s, q.P, q.A); s.seen = 0; } if (q.move) { this.movers.push(q); q.P0 = [...q.P]; q.A0 = q.A.map(v => [...v]); q.near = true; } else for (const s of q.shapes) this.put(s); }
    this.advance(0);
  }
  put(s) { const C = 4, k = [0, 1, 2].map(i => abs(s.X[i]) * s.h[0] + abs(s.Y[i]) * (s.kind === 2 ? s.h[0] : s.h[1]) + abs(s.Z[i]) * (s.kind === 0 ? s.h[2] : s.h[0])); for (let x = floor((s.c[0] - k[0] - .5) / C); x <= floor((s.c[0] + k[0] + .5) / C); x++) for (let y = floor((s.c[1] - k[1] - .5) / C); y <= floor((s.c[1] + k[1] + .5) / C); y++) for (let z = floor((s.c[2] - k[2] - .5) / C); z <= floor((s.c[2] + k[2] + .5) / C); z++) { const key = (x + 64) * 65536 + (z + 64) * 512 + y + 64; let l = this.grid.get(key); if (!l) this.grid.set(key, l = []); l.push(s); } }
  // every shape that could touch this small column
  near(x, y0, y1, z, out) { out.length = 0; const C = 4, st = ++this.stamp, r = .7; for (let i = floor((x - r) / C); i <= floor((x + r) / C); i++) for (let k = floor((z - r) / C); k <= floor((z + r) / C); k++) for (let j = floor(y0 / C); j <= floor(y1 / C); j++) { const l = this.grid.get((i + 64) * 65536 + (k + 64) * 512 + j + 64); if (l) for (const s of l) if (s.seen !== st) { s.seen = st; out.push(s); } } for (const q of this.movers) for (const s of q.shapes) if (abs(s.c[0] - x) < s.R + r && abs(s.c[2] - z) < s.R + r && s.c[1] - s.R < y1 && s.c[1] + s.R > y0) out.push(s); return out; }
  advance(dt) { this.t += dt; for (const q of this.movers) { for (let i = 0; i < 3; i++) { q.P0[i] = q.P[i]; for (let j = 0; j < 3; j++) q.A0[i][j] = q.A[i][j]; } if (q.move.k === 'sink') { q.sunk += ((q.on ? q.move.d : 0) - q.sunk) * min(1, dt * (q.on ? q.move.v : 1.1)); q.on = false; } const m = motion(q.move, this.t, q); const b = axes(q.yaw); q.P[0] = q.at[0] + b[0][0] * m[0] + b[2][0] * m[2]; q.P[1] = q.at[1] + m[1]; q.P[2] = q.at[2] + b[0][2] * m[0] + b[2][2] * m[2]; q.A = axes(q.yaw + m[3], (q.pitch || 0) + m[4], (q.roll || 0) + m[5]); for (const s of q.shapes) pose(s, q.P, q.A); } }
  // First ground under a point, for cameras and falls
  floor(x, y, z, far = 60) { let best = -Infinity; const l = []; for (let y1 = y; y1 > y - far; y1 -= 8) { this.near(x, y1 - 8, y1, z, l); for (const s of l) { const h = drop(s, x, y, z); if (h > best) best = h; } if (best > y1 - 8) return best; } return best; }
}

// ---- a past self: a tape of where you were, played for ever ----
export class Ghost {
  constructor(tape, fallen, id) { this.tape = tape; this.id = id; this.fallen = fallen; this.T = (tape.length - 1) / 20; this.t = 0; this.x = this.y = this.z = 0; this.vx = this.vy = this.vz = 0; this.on = false; this.squash = 0; this.wait = 0; this.age = 0; this.at(0); }
  at(t) { const f = max(0, min(this.tape.length - 1.001, t * 20)), i = floor(f), k = f - i, a = this.tape[i], b = this.tape[i + 1] || a; this.x = a[0] + (b[0] - a[0]) * k; this.y = a[1] + (b[1] - a[1]) * k; this.z = a[2] + (b[2] - a[2]) * k; let d = b[3] - a[3]; d = atan2(sin(d), cos(d)); this.yaw = a[3] + d * k; this.mode = a[4]; this.speed = a[5] + (b[5] - a[5]) * k; this.phase = a[6] + (b[6] - a[6] < -.5 ? b[6] - a[6] + 1 : b[6] - a[6]) * k; }
  step(dt) { this.squash = max(0, this.squash - dt * 4); this.age += dt; if (this.wait > 0) { this.wait -= dt; this.on = false; return; } const x = this.x, y = this.y, z = this.z; this.t += dt; if (this.t >= this.T) { this.t = 0; this.wait = .9; this.at(0); this.vx = this.vy = this.vz = 0; return; } this.at(this.t); this.vx = (this.x - x) / dt; this.vy = (this.y - y) / dt; this.vz = (this.z - z) / dt; this.on = this.t > .12 && this.t < this.T - .25; if (abs(this.vx) + abs(this.vy) + abs(this.vz) > 90) this.vx = this.vy = this.vz = 0; }
}

const near = [], FEET = [[0, 0], [.21, 0], [-.21, 0], [0, .21], [0, -.21]];
export class Player {
  constructor(world) { this.w = world; this.p = [0, 0, 0]; this.v = [0, 0, 0]; this.yaw = 0; this.events = []; this.ghosts = []; this.gid = 0; this.falls = 0; this.time = 0; this.beans = new Set(); this.bells = new Set(); this.best = 0; this.spawn(); }
  say(k, o) { this.events.push({ k, ...o }); }
  spawn(at = this.w.level.start) { this.p = [at[0], at[1], at[2]]; this.v = [0, 0, 0]; this.yaw = at[3] || 0; this.ground = null; this.gn = [0, 1, 0]; this.air = 0; this.late = 0; this.want = 0; this.mode = 'free'; this.modeT = 0; this.top = at[1]; this.phase = 0; this.slide = 0; this.tape = []; this.tapeT = 0; this.warn = false; this.safe = [...this.p, this.yaw]; this.jumped = false; this.pv = [0, 0, 0]; this.leftAt = 0; this.squash = 0; this.home = this.home || [...this.p]; }
  get speed() { return hypot(this.v[0], this.v[2]); }

  step(dt, inp) {
    const F = FEEL, { p, v, w } = this; this.time += dt; this.modeT += dt; this.squash = max(0, this.squash - dt * 3.5);
    // ride whatever we are standing on
    const G = this.ground; if (G && G.piece.move) { const q = G.piece, r = [p[0] - q.P0[0], p[1] - q.P0[1], p[2] - q.P0[2]], l = [0, 1, 2].map(i => r[0] * q.A0[i][0] + r[1] * q.A0[i][1] + r[2] * q.A0[i][2]), n = mul(q.A, l, [0, 0, 0]); const d = [q.P[0] + n[0] - p[0], q.P[1] + n[1] - p[1], q.P[2] + n[2] - p[2]]; for (let i = 0; i < 3; i++) { p[i] += d[i]; this.pv[i] = d[i] / dt; } if (q.move.k === 'spin') { const a = q.move.v * dt; this.yaw += a; const c = cos(a), s = sin(a), x = v[0]; v[0] = x * c + v[2] * s; v[2] = -x * s + v[2] * c; } if (q.move.k === 'sink') q.on = true; } else if (G) this.pv[0] = this.pv[1] = this.pv[2] = 0;
    if (G && G.belt) { const a = G.piece.A[0], b = G.belt; this.pv[0] += a[0] * b; this.pv[2] += a[2] * b; p[0] += a[0] * b * dt; p[2] += a[2] * b * dt; }
    if (inp.jump) this.want = F.buffer; else this.want = max(0, this.want - dt);
    if (this.mode === 'climb') { this.climb(dt); this.record(dt); return; }
    const stuck = this.mode === 'down'; if (stuck && this.modeT > this.lie) { this.mode = 'free'; this.modeT = 0; }
    let mx = stuck ? 0 : inp.x || 0, mz = stuck ? 0 : inp.z || 0; const ml = hypot(mx, mz); if (ml > 1) { mx /= ml; mz /= ml; }
    const grip = G ? (G.slip ? G.slip : 1) : 1;
    // push toward the wanted speed
    { const tx = mx * F.run, tz = mz * F.run, dx = tx - v[0], dz = tz - v[2], d = hypot(dx, dz), a = (G ? (ml > .05 ? F.ground : F.stop) * grip : ml > .05 ? F.air : 3) * dt; if (d > 1e-5) { const k = min(1, a / d); v[0] += dx * k; v[2] += dz * k; } }
    if (ml > .08) { let d = atan2(mx, mz) - this.yaw; d = atan2(sin(d), cos(d)); this.yaw += d * (1 - exp(-dt * (G ? 16 : 9))); }
    // slopes and slippery things
    if (G) { const n = this.gn, steep = n[1] < .8, sl = (G.slip && G.slip < .3) || steep; if (sl) { const g = 20 * (steep ? 1 : .8); v[0] += n[0] * n[1] * g * dt; v[2] += n[2] * n[1] * g * dt; } }
    // jump
    this.late = G ? F.coyote : max(0, this.late - dt);
    if (this.want > 0 && this.late > 0 && !stuck) { v[1] = F.jump + max(0, min(6, this.pv[1])); v[0] += this.pv[0]; v[2] += this.pv[2]; this.lift(); this.jumped = true; this.want = this.late = 0; this.say('jump'); }
    if (!this.ground) { const rise = v[1] > 0; v[1] -= (rise ? (this.jumped && !inp.hold && v[1] > 2.5 && !this.boinged ? F.cut : F.up) : F.down) * dt; if (v[1] < -F.fall) v[1] = -F.fall; for (const u of w.level.winds) { const dx = p[0] - u.x, dz = p[2] - u.z; if (p[1] > u.y && p[1] < u.y + u.h && dx * dx + dz * dz < u.r * u.r) { v[1] += (u.v - v[1]) * min(1, dt * 5); this.top = p[1]; this.boinged = true; } } } else v[1] = 0;
    p[0] += v[0] * dt; p[1] += v[1] * dt; p[2] += v[2] * dt; this.touch(dt, inp, mx, mz, ml); this.meet(); this.core();
    // pace of the feet
    this.slide = grip < .5 && this.ground ? 1 : 0; const sp = this.speed; if (this.ground) this.phase = (this.phase + sp * dt / 2.35) % 1; if (this.ground && sp > 1 && floor(this.phase * 2) !== this.foot) { this.foot = floor(this.phase * 2); this.say('step', { on: this.ground.mat }); }
    if (!this.ground) { this.air += dt; if (p[1] > this.top) this.top = p[1]; if (!this.warn && v[1] < -13 && this.top - p[1] > 3.4) { const f = w.floor(p[0], p[1], p[2], 90); if (this.top - f > F.bigFall) { this.warn = true; this.say('falling', { to: f, drop: this.top - f }); } } }
    if (p[1] < F.void && this.mode !== 'gone') { this.mode = 'gone'; this.fell(this.top - this.home[1], true); }
    if (this.p[1] > this.best && this.ground) this.best = this.p[1];
    this.gather(); this.record(dt);
  }
  lift() { this.ground = null; this.air = 0; this.top = this.p[1]; this.warn = false; this.jumped = false; this.boinged = false; this.leftAt = this.time; }
  touch(dt, inp, mx, mz, ml) {
    const F = FEEL, { p, v, w } = this, was = this.ground, fast = -v[1] * dt; w.near(p[0], p[1] - .6 - fast, p[1] + 2.3, p[2], near);
    // feet
    if (v[1] <= .01) { const up = was ? F.step : .14 + fast, dn = was ? .2 : 0; let best = -Infinity, bs = null, bn = null, any = -Infinity; for (let i = 0; i < 5; i++) { const x = p[0] + FEET[i][0], z = p[2] + FEET[i][1]; for (const s of near) { if (s.ghostly) continue; const h = drop(s, x, p[1] + up, z); if (h < p[1] - dn || N[1] < .5) continue; const y = i ? h - (was ? 0 : .02) : h + .001; if (y > best) { best = y; any = h; bs = s; bn = [N[0], N[1], N[2]]; } } }
      if (bs) { const hit = -v[1]; p[1] = any; this.gn = bn; this.ground = bs; if (!was) { if (bs.piece.move) { const b = bs.piece; this.pv[0] = b.P[0] - b.P0[0]; this.pv[2] = b.P[2] - b.P0[2]; v[0] -= this.pv[0] / dt; v[2] -= this.pv[2] / dt; } this.land(hit, bs, inp); } }
      else if (was) { v[0] += this.pv[0]; v[2] += this.pv[2]; this.lift(); this.top = p[1]; } }
    // body
    const hs = this.ground ? [.8, 1.28] : [.36, .82, 1.28]; for (let it = 0; it < 2; it++) for (const y of hs) for (const s of near) { if (s === this.ground || s.ghostly) continue; const d = away(s, p[0], p[1] + y, p[2]); if (d >= F.radius) continue; const o = F.radius - d, a = N[0], b = N[1], c = N[2]; if (this.ground && b > .3) continue; p[0] += a * o; p[2] += c * o; if (!this.ground || b < 0) p[1] += this.ground ? 0 : b * o; const q = s.piece.move ? this.moverV(s.piece, dt) : null, vn = (v[0] - (q ? q[0] : 0)) * a + (v[1] - (q ? q[1] : 0)) * b + (v[2] - (q ? q[2] : 0)) * c; if (vn < 0) { v[0] -= a * vn; if (!this.ground) v[1] -= b * vn; v[2] -= c * vn; if (s.shove) { v[0] += a * s.shove; v[2] += c * s.shove; if (this.ground) { v[1] = 3.2; this.lift(); } this.say('shove'); } } }
    // hands: pull up onto a ledge
    if (!this.ground && v[1] < 3 && v[1] > -17 && this.mode === 'free' && this.air > .1) { let dx, dz; if (ml > .3) { dx = mx / ml; dz = mz / ml; } else return; if (dx * v[0] + dz * v[2] < -1.5) return; const x = p[0] + dx * .56, z = p[2] + dz * .56; let top = -Infinity, ts = null; for (const s of near) { if (s.ghostly || s.nograb) continue; const h = drop(s, x, p[1] + F.reach + .1, z); if (h > top && N[1] > .8) { top = h; ts = s; } } if (ts && top > p[1] + .38 && top < p[1] + F.reach + .08) { let clear = true; for (const s of near) { if (s === ts) continue; if (away(s, x, top + .75, z) < .26 || away(s, x, top + 1.2, z) < .26) { clear = false; break; } } if (clear) { const q = ts.piece, r = [x - q.P[0], top - q.P[1], z - q.P[2]]; this.mode = 'climb'; this.modeT = 0; this.cl = { s: ts, l: [0, 1, 2].map(i => r[0] * q.A[i][0] + r[1] * q.A[i][1] + r[2] * q.A[i][2]), from: [...p], T: .2 + .17 * (top - p[1]), h: top - p[1] }; this.yaw = atan2(dx, dz); v[0] = v[1] = v[2] = 0; this.want = 0; this.say('grab'); } } }
  }
  moverV(q, dt) { return [(q.P[0] - q.P0[0]) / dt, (q.P[1] - q.P0[1]) / dt, (q.P[2] - q.P0[2]) / dt]; }
  climb() { const c = this.cl, q = c.s.piece, t = mul(q.A, c.l, [0, 0, 0]), k = min(1, this.modeT / c.T), u = ease(min(1, k * 1.5)), f = ease(max(0, k * 1.7 - .7)); for (let i = 0; i < 3; i++) t[i] += q.P[i]; this.p[0] = c.from[0] + (t[0] - c.from[0]) * f; this.p[2] = c.from[2] + (t[2] - c.from[2]) * f; this.p[1] = c.from[1] + (t[1] + .01 - c.from[1]) * u; if (k >= 1) { const drop = this.top - this.p[1]; this.mode = 'free'; this.modeT = 0; this.ground = c.s; this.gn = [0, 1, 0]; this.v = [sin(this.yaw) * 2, 0, cos(this.yaw) * 2]; this.warn = false; this.settle(c.s, 0, drop > FEEL.bigFall ? 0 : drop); } }
  land(hit, s, inp) { const d = this.top - this.p[1]; if (s.bounce && hit > 1.5 && d < 14) { this.v[1] = s.bounce + (inp.hold ? 0 : -2.4); this.lift(); this.boinged = true; this.say('spring', { mat: s.mat, piece: s.piece }); return; } this.settle(s, hit, d); }
  settle(s, hit, d) { this.squash = min(1, hit / 16); this.say('land', { hit, on: s.mat, drop: d }); if (d > FEEL.bigFall) { this.mode = 'down'; this.modeT = 0; this.lie = .75 + min(.7, d * .02); this.v[0] *= .3; this.v[2] *= .3; this.fell(d, false); } else if (!s.piece.move && !s.slip && this.gn[1] > .95) this.safe = [...this.p, this.yaw]; this.warn = false; this.top = this.p[1]; }
  fell(d, all) { this.falls++; let g = null; if (d > FEEL.ghostFall && this.tape.length > 50) { const cut = this.tape.filter(r => r[7] <= this.leftAt + 1.15); if (cut.length > 50) { g = new Ghost(cut.slice(-FEEL.tape * 20), d, ++this.gid); this.ghosts.push(g); if (this.ghosts.length > FEEL.ghosts) this.ghosts.shift(); } } this.lastSafe = this.safe; this.tape = []; this.say('fell', { drop: d, all, ghost: g, from: this.top, safe: [...this.safe] }); }
  // bumping into past selves
  meet() { const { p, v } = this; for (const g of this.ghosts) { if (!g.on) continue; const dx = p[0] - g.x, dz = p[2] - g.z, d = hypot(dx, dz), dy = p[1] - g.y; if (d > .66 || dy > 1.75 || dy < -1.6) continue; if (dy > 1.02 && v[1] - g.vy < .5 && this.top - p[1] < 16) { v[1] = this.held ? FEEL.boing : FEEL.boingLow; p[1] = g.y + 1.76; this.lift(); this.boinged = true; g.squash = 1; this.say('boing', { g }); continue; } const o = .66 - d, a = d > .01 ? dx / d : 1, b = d > .01 ? dz / d : 0; p[0] += a * o; p[2] += b * o; const q = (v[0] - g.vx) * a + (v[2] - g.vz) * b; if (q < 0) { v[0] -= a * q; v[2] -= b * q; } if (!g.bumped || this.time - g.bumped > .8) { g.bumped = this.time; this.say('bumped', { g }); } } }
  core() { const { p, v } = this, R = this.w.level.core(p[1] + .8) + .3, d = hypot(p[0], p[2]); if (d < R && d > .01) { const a = p[0] / d, b = p[2] / d; p[0] = a * R; p[2] = b * R; const q = v[0] * a + v[2] * b; if (q < 0) { v[0] -= a * q; v[2] -= b * q; } } }
  gather() { const { p } = this, L = this.w.level; for (let i = 0; i < L.beans.length; i++) { if (this.beans.has(i)) continue; const b = L.beans[i], dy = b[1] - p[1] - .8; if (abs(dy) > 1.3) continue; const dx = b[0] - p[0], dz = b[2] - p[2]; if (dx * dx + dz * dz < .85) { this.beans.add(i); this.say('bean', { i, at: b }); } } for (const b of L.bells) if (!this.bells.has(b.id) && this.ground && this.ground.piece.id === b.on) { this.bells.add(b.id); this.say('bell', { b }); } }
  record(dt) { this.tapeT += dt; if (this.tapeT < .05) return; this.tapeT -= .05; const m = this.mode === 'climb' ? 2 : this.ground ? 0 : 1; this.tape.push([this.p[0], this.p[1], this.p[2], this.yaw, m, this.speed, this.phase, this.time]); if (this.tape.length > 420) this.tape.splice(0, 80); }
}
// Runs everything one step
export function tick(world, player, inp) { player.held = inp.hold; world.advance(STEP); for (const g of player.ghosts) g.step(STEP); player.step(STEP, inp); inp.jump = false; }
