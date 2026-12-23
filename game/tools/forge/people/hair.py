"""Hair: thick tapered locks that grow from the scalp, fall with gravity and lie on the head and shoulders, over a close cap.
All locks share one small picture of strands, so hair colour is only the material tint. K.hair('bob', node='hair_1')."""
from folk import *
DOWN = V(0, -1, 0)
def strands(S=512, seed=3, streak=None):
    """The picture: 4 bands from light top locks to dark under-locks, each running root (top) to tip."""
    r = np.random.default_rng(seed); B = S // 4; x = np.arange(S) / S; f = lambda a, b, p: sum(np.sin(2 * np.pi * (k * x + r.random())) * r.normal() / k ** p for k in range(a, b)); lo, mid, hi = f(3, 14, .3), f(14, 60, .3), f(60, 170, .4); lo, mid, hi = lo / lo.std(), mid / mid.std(), hi / hi.std(); C, H_ = np.zeros((S, S, 3)), np.zeros((S, S))
    for b, lum in enumerate((.92, .74, .56, .40)):
        v = (np.arange(B) / (B - 1))[:, None]; wob = np.stack([np.roll(lo, int(q)) for q in np.sin(np.linspace(0, 3, B)) * 9]); g = 1 + .13 * wob + .10 * mid[None] + .05 * hi[None]; sheen = np.exp(-((v - .34 - .02 * wob) / .13) ** 2); L = lum * g * lerp(.50, 1., smooth(0., .34, v)) * lerp(1., 1.12, smooth(.6, 1., v)) * (1 + .34 * sheen); hue = V(1., .985, .97) + (v[..., None] - .5) * V(.03, .0, -.05); C[b * B:(b + 1) * B] = np.clip(L, .02, 1.)[..., None] * hue; H_[b * B:(b + 1) * B] = wob * .6 + mid[None] * .8 + hi[None] * .35
    gx = (np.roll(H_, -1, 1) - np.roll(H_, 1, 1)) * .55; n = np.stack([-gx, gx * 0, np.ones_like(gx)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True); im = lambda q: Image.fromarray(((q).clip(0, 1) * 255 + .5).astype(np.uint8)); return dict(color=im(srgb(C)), normal=im(n * .5 + .5))
SEC = np.array([(-1., 0.), (-.55, .62), (0., .92), (.55, .62), (1., 0.), (0., -.45)])
class Hair(Folk):
    def hairline(s, ph):
        """Lowest height of the hair for an angle round the head, 0 front, pi back, in head units."""
        o = s.__dict__.get('hl', {}); return np.interp(np.abs(ph), np.radians([0, 30, 52, 70, 84, 97, 120, 150, 180]), [.315 + o.get('front', 0), .290 + o.get('temple', 0), .17 + o.get('temple', 0), .02 + o.get('burn', 0), .00 + o.get('burn', 0), .085, -.12 + o.get('nape', 0), -.29 + o.get('nape', 0), -.33 + o.get('nape', 0)])
    def scalp(s, ph, el):
        """Point on the head for an angle round (0 front, + towards +x) and a height angle in degrees, with its normal."""
        ph, el = np.radians(np.atleast_1d(ph) * 1.), np.radians(np.atleast_1d(el) * 1.); ph, el = np.broadcast_arrays(ph, el); o = s.h(0, .13, -.05); d = np.stack([np.cos(el) * np.sin(ph), np.sin(el), np.cos(el) * np.cos(ph)], 1); t = np.full(len(d), .6 * s.H)
        for _ in range(14): t -= s.hs(o + d * t[:, None]) * .9
        p = o + d * t[:, None]; return p, grad(s.hs, p)
    def cap(s, node, th=.030, tris=1500, shade=.62, low=None):
        """Close layer that covers the scalp and fades out at the hairline."""
        s.hs.arr(); yl = low or s.hairline
        def f(P): q = (P - s.hc) / s.H; return s.hs(P) - (th * smooth(-.005, .085, q[:, 1] - yl(np.arctan2(q[:, 0], q[:, 2]))) - .006) * s.H
        q = s.solid('hair', f, s.h(-.42, -.44, -.52), s.h(.42, .62, .42), .0042, tris, 'head', None, node=node, ao=False); p = (q['v'] - s.hc) / s.H; ph = np.arctan2(p[:, 0], p[:, 2]); q['uv'] = np.c_[ph * .55, np.interp(shade, [.40, .56, .74, .92], [.875, .625, .375, .125]) + (.06 - .10 * np.clip(p[:, 1] - yl(ph), 0, .6)) * 1.]; keep = ((p[:, 1] > yl(ph) - .035))[q['f']].all(1); q['f'] = q['f'][keep & (np.ptp(ph[q['f']], axis=1) < 3)]; return q
    def grow(s, P0, D0, L, n=9, grav=.35, clear=.030, stick=0., bias=None, tipc=None, body=None, start=-.012):
        """Follow every lock from its root: gravity bends it, the head (and shoulders) push it out. Lengths in head units."""
        P0, D0 = np.atleast_2d(P0), np.atleast_2d(D0); L = np.broadcast_to(np.asarray(L, float), (len(P0),)) * s.H; st = (L / (n - 1))[:, None]; f = body or s.hs; N = grad(s.hs, P0); p = P0 + N * start * s.H; d = unitn(D0); out = [p]; cl = np.broadcast_to(np.asarray(clear, float), (len(P0),)) * s.H; tc = cl if tipc is None else np.broadcast_to(np.asarray(tipc, float), (len(P0),)) * s.H
        for i in range(1, n):
            t = i / (n - 1); b = bias(t, p) if bias else 0; d = unitn(d + (DOWN * grav + b) * (3.2 / (n - 1))); q = p + d * st
            for _ in range(2): g = grad(f, q); e = f(q); c = lerp(cl, tc, t) * min(1, t * 3.5); q = q + g * (np.maximum(c - e, 0) - stick * np.maximum(e - c, 0))[:, None]
            v = q - p; q = p + unitn(v) * st; d = unitn(lerp(d, unitn(q - p), .8)); out.append(q); p = q
        return np.stack(out, 1)
    def lock(s, C, w, th=.45, band=0, node='hair_0', bone='head', prof=(.62, 1., 1., .84, .52, .0), up=None, twist=0., off=None, n=None, sec=SEC):
        """C: centre line. w: half width in head units. Lies flat on the head."""
        C = np.asarray(C, float); C = catmull(C, n or len(C)); n = len(C); t = np.linspace(0, 1, n); T = unitn(np.gradient(C, axis=0)); U = grad(s.hs, C) if up is None else np.broadcast_to(up, C.shape); A = unitn(np.cross(T, U)); B = np.cross(A, T)
        if twist: a = (twist * t)[:, None]; A, B = A * np.cos(a) + B * np.sin(a), B * np.cos(a) - A * np.sin(a)
        W = np.interp(t, np.linspace(0, 1, len(prof)), prof) * w * s.H; m = len(sec); v = C[:, None] + A[:, None] * (sec[:, :1] * W[:, None, None]) + B[:, None] * (sec[:, 1:] * th * np.maximum(W, w * s.H * .06 * (t < .98))[:, None, None]); v = v.reshape(-1, 3); f = []
        for i in range(n - 1):
            for j in range(m): k = (j + 1) % m; a, b, c, e = i * m + j, i * m + k, (i + 1) * m + j, (i + 1) * m + k; f += [[a, b, c], [b, e, c]]
        c_ = len(v); v = np.vstack([v, C[:1]]); f += [[c_, (j + 1) % m, j] for j in range(m)]; f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        if (nn[m] @ (v[f[m]].mean(0) - C[0])) < 0: f = f[:, ::-1]
        o = s.r.random() if off is None else off; uu = np.r_[np.tile(o + sec[:, 0] * min(.15, 1.35 * w), n), o]; tt = np.r_[np.repeat(t, m), 0.]; uv = np.c_[uu, (np.clip(band, 0, 3) + .05 + .90 * tt) / 4]; W_ = bone(v) if callable(bone) else bone; nr = normals(v, f); nr = nr * (1 if (nr[:m] * (v[:m] - C[0])).sum() > 0 else -1)
        return s.add('hair', v, f, W_, None, node=node, n=nr, uv=uv)
    def locks(s, P, w, band=0, **k):
        for i, C in enumerate(P): s.lock(C, w[i] if np.ndim(w) else w, band=band[i] if np.ndim(band) else band, **k)
    def comb(s, P, N, whorl, bias=(0, 0, 0), lift=.0): d = P - s.h(*whorl) + np.array(bias, float) * s.H; d = d - N * (d * N).sum(1)[:, None]; return unitn(unitn(d) + N * lift)
    def tint_hair(s, c): s.mats['hair'] = dict(tint=hexc(c) if isinstance(c, str) else c, rough=.52, pic=s.mats.get('hair', {}).get('pic') or strands())
    # -------------------------------------------------------- styles
    def hair(s, style, node='hair_0', **k): s.node = node; s.r = np.random.default_rng(7); getattr(s, 'st_' + style)(node, **k); s.say('hair', style, sum(len(p['f']) for p in s.parts if p['mat'] == 'hair' and p['node'] == node))
    def st_bald(s, node): pass
    def st_tousled(s, node, L=1., w=.052, up=.55, sweep=1., side=1.):
        """Short and windblown: a whorl at the crown, layers that lift and fall, a fringe swept to one side."""
        s.cap(node, .040); r = s.r; J = lambda n, a: r.uniform(-a, a, n); wh = (-.07 * sweep, .50, -.20)
        for el, m, l, cl, b, li, a0, a1 in ((-14, 7, .20, .024, 3, .10, 118, 242), (4, 11, .22, .030, 2, .12, 98, 262), (24, 15, .26, .045, 1, .26, 66, 294), (46, 13, .30, .062, 0, .42, 50, 310), (68, 9, .30, .078, 0, .55, 0, 360)):
            ph = np.linspace(a0, a1, m, endpoint=a1 - a0 < 359) + J(m, 6); P, N = s.scalp(ph, el + J(m, 5)); D = s.comb(P, N, wh, (sweep * .05, 0, 0), li * up); C = s.grow(P, D, l * L * r.uniform(.85, 1.2, m), 8, .30, cl, bias=lambda t, p: r.normal(size=p.shape) * .10); s.locks(C, w * r.uniform(.85, 1.2, m), b, node=node, th=.42)
        for x, l, cl, b, e in ((-52, .30, .030, 1, 46), (-38, .33, .040, 1, 54), (-22, .36, .052, 0, 60), (-4, .38, .060, 0, 62), (14, .36, .060, 0, 60), (32, .33, .050, 0, 56), (50, .30, .040, 1, 48)):  # fringe
            P, N = s.scalp(x * 1.05 - 6 * sweep, e + J(1, 3)[0]); D = unitn(N * .45 * up + V(.55 * sweep + x * .008, .10, .75)); C = s.grow(P, D, l * L * 1.08, 9, .62, cl, tipc=cl * .75, bias=lambda t, p: V(.30 * sweep, 0, -.15 * t)); s.lock(C[0], w * 1.12, band=b, node=node, th=.40)
    def st_short(s, node, L=1., w=.046, part=-.5, recede=0., vol=1.):
        """Neat short cut with a side parting."""
        s.hl = dict(front=.05 * recede, temple=.10 * recede); s.cap(node, .026 * vol); r = s.r; J = lambda n, a: r.uniform(-a, a, n)
        for el, m, l, cl, b, a0, a1 in ((-16, 8, .14, .012, 3, 125, 235), (2, 13, .16, .014, 2, 100, 260), (20, 17, .18, .018, 2, 78, 282), (38, 15, .22, .026, 1, 62, 298), (56, 13, .25, .034, 0, 40, 320)):
            ph = np.linspace(a0, a1, m) + J(m, 3); P, N = s.scalp(ph, el + J(m, 3)); D = s.comb(P, N, (part * .22, .46, .06), (0, -.05, -.10), .06 * vol); s.locks(s.grow(P, D, l * L, 7, .25, cl * vol), w * r.uniform(.9, 1.15, m), b, node=node, th=.32)
        sg = -np.sign(part)
        for i, e in enumerate((52, 60, 68, 76, 84)):  # top, combed across from the parting
            for x in (-8, 10, 28) if i < 4 else (0,): P, N = s.scalp(part * 48 * (1 - i * .10) + x * .4, e - 4 + J(1, 2)[0]); D = unitn(V(sg * .9, .20, .62 - i * .34 - x * .012) + N * .22 * vol); s.lock(s.grow(P, D, (.44 - .02 * i) * L, 9, .30, .040 * vol, tipc=.020)[0], w * 1.15, band=0 if (i + (x > 0)) % 3 else 1, node=node, th=.36)
    def st_bob(s, node, L=1., w=.056, part=-.35, fringe=True, curl=.5, band=0):
        """Chin-length, parted on one side, tips turning in."""
        s.cap(node, .040); r = s.r; J = lambda n, a: r.uniform(-a, a, n); X = part * .30
        for el, m, l, cl, b, a0, a1 in ((0, 11, .40, .032, 3, 84, 276), (16, 14, .52, .050, 2, 70, 290), (34, 15, .62, .066, 1, 56, 304), (54, 13, .74, .080, 0, 50, 310)):
            ph = np.linspace(a0, a1, m) + J(m, 2.5); P, N = s.scalp(ph, el + J(m, 2)); D = s.comb(P, N, (X * .7, .60, -.02), (0, -.10, 0), .12); inn = lambda t, p: (s.h(0, -.30, -.10) - p) * V(1, 0, 1) / s.H * curl * max(0, t - .55) * 2.2 + V(0, -.25, 0); s.locks(s.grow(P, D, l * L * r.uniform(.96, 1.05, m), 9, .55, cl, tipc=cl + .015, bias=inn), w * r.uniform(.92, 1.15, m), np.minimum(3, b + (np.arange(m) % 3 == 0)), node=node, th=.36)
        for i in range(8):  # both sides of the parting, from forehead to crown
            z = lerp(.24, -.26, i / 7); y = .13 + .36 * np.sqrt(max(.02, 1 - ((z + .05) / .40) ** 2)); 
            for sg in (1, -1):
                p = ray(s.hs, s.h(X, y - .10, z), (0, 1, 0), .3 * s.H); N = grad(s.hs, p[None]); D = unitn(N * .30 + V(sg * .95, .02, .10 if i < 2 else -.12)); l = (.80 if sg * X < 0 else .70) * L; C = s.grow(p, D, l * (1 if i > 1 else .92), 10, .50, .078, tipc=.055, bias=lambda t, p_: (s.h(0, -.30, -.10) - p_) * V(1, 0, 1) / s.H * curl * max(0, t - .60) * 2.2 + (V(0, -.2, .10) if i < 2 else 0)); s.lock(C[0], w * 1.25, band=i % 2 if i % 3 else 0, node=node, th=.36)
        if fringe: s.fringe(node, X, L=.34, w=w)
    def fringe(s, node, X=-.1, L=.34, w=.05, sweep=1., gap=0., n=6, band=0):
        for i in range(n):
            a = lerp(-46, 46, i / (n - 1)); sg = 1 if a > X * 110 else -1
            if gap and abs(a - X * 110) < gap: continue
            P, N = s.scalp(X * 60 + (a - X * 60) * .55, 57 - abs(a) * .12); D = unitn(N * .35 + V(np.sin(np.radians(a)) * .9 + .12 * sg * sweep, .05, .85)); C = s.grow(P, D, L * (1 + .35 * abs(a) / 46), 9, .75, .050, tipc=.034, bias=lambda t, p: V(sg * .22 * sweep, 0, -.10)); s.lock(C[0], w * 1.05, band=(band + i % 2) if i % 3 else band, node=node, th=.36)
    def swept(s, node, tie, w=.050, el0=-18, front=True, clear=.030, lift=.10, band0=2):
        """All hair combed back to a tie point on the head."""
        r = s.r; J = lambda n, a: r.uniform(-a, a, n); T = s.h(*tie); s.cap(node, .030)
        for ph, el in [(p, e) for e, ps in ((-20, np.linspace(140, 220, 5)), (0, np.linspace(104, 256, 9)), (14, np.linspace(76, 284, 14)), (34, np.linspace(-66, 66, 9)), (52, np.linspace(-44, 44, 7))) for p in ps]:
            P, N = s.scalp(ph + J(1, 2)[0], el + J(1, 2)[0]); d = np.linalg.norm(T - P[0]) / s.H; P1 = lerp(P[0], T, .5); D = T - P[0]; D = D - N[0] * (D @ N[0]); C = s.grow(P, unitn(D[None]) + N * lift, d * 1.12 + .03, 9, .0, clear, bias=lambda t, p: unitn(T - p) * 1.3); C = C[0]; C[-3:] = lerp(C[-3:], T, np.array([.15, .5, .9])[:, None]); s.lock(C, w * r.uniform(.9, 1.15), band=0 if el > 30 else 1 if el > 5 else 2, node=node, th=.30, prof=(.40, .95, 1.05, 1.0, .8, .45))
    def st_ponytail(s, node, tie=(0, .36, -.44), L=1., w=.05, fringe=True, bones=None, ring='#d8a23f', n=9, wave=.05):
        s.swept(node, tie, w); T = s.h(*tie); bn = s.tailbones(node, tie, L) if bones is None else bones; r = s.r; ax = unit(V(0, .45, -1.)); X = V(1, 0, 0); Y = np.cross(ax, X)
        for i in range(n):
            a = i / n * 2 * np.pi; o = X * np.cos(a) + Y * np.sin(a); rr = .055 if i < n - 1 else 0.; D = unit(ax + o * .42); C = s.grow(T + o * rr * s.H * .7, D, L * r.uniform(.86, 1.05), 11, .72, .05, body=lambda P: s.dist(P), bias=lambda t, p: V(np.sin(t * 7 + a) * .12, 0, np.cos(t * 6 + a) * .16)); s.lock(C[0], .070, band=(0, 1, 0, 2, 1, 0, 1, 0, 2)[i % 9], node=node, bone=bn, th=.46, up=o + V(0, .3, -.4), prof=(.45, .9, 1.1, 1.1, .9, .6, .0))
        s.tie(node, T + ax * .035 * s.H, ax, .070, ring); fringe and s.fringe(node, -.10, .36, w)
    def tie(s, node, c, ax, R, col, r=.018): m = torus(c, ax, R * s.H, r * s.H, 18, 7); s.swept_ = 1; Person.swept(s, 'cloth', m, 'head', lambda P, N, a: (np.tile(hexc(col), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .38), None, np.full(len(P), .5)), node=node)
    def tailbones(s, node, tie, L, n=3):
        """Swinging bones for a tail of hair; shared by every style that has one."""
        if 'hair0' not in s.bi:
            p = s.h(*tie); q = [p + V(0, .02, -.10) * s.H, p + V(0, -.32, -.20) * s.H, p + V(0, -.68, -.17) * s.H]
            for i in range(n): s.bone(f'hair{i}', 'head' if i == 0 else f'hair{i - 1}', q[i])
        return lambda v: s.chainw(v, ['head', 'hair0', 'hair1', 'hair2'], [0, .015, .035, .035])
    def st_braid(s, node, tie=(0, -.02, -.46), L=1.35, w=.05, fringe=True, ring='#d8a23f', front=0., size=1.):
        """Combed back into one thick plait. front pulls it forward over a shoulder (+1 to +x)."""
        s.swept(node, tie, w); T = s.h(*tie); C = s.grow(T, unit(V(front * .6, -.25, -.7)), L, 15, .9, .075, body=lambda P: s.dist(P), bias=lambda t, p: V(front * .9, 0, front and 1.0 * smooth(.12, .5, t)))[0]; bn = s.tailbones(node, tie, L) if not front else 'head'; s.plait(node, C, .088 * size, bn); s.tie(node, C[-1] + V(0, .01, 0), unit(C[-1] - C[-2]), .042, ring); fringe and s.fringe(node, .10, .36, w)
        for i in range(4): a = i * 1.6; s.lock([C[-1] + V(0, .01, 0), C[-1] + V(np.cos(a) * .014, -.022, np.sin(a) * .014), C[-1] + V(np.cos(a) * .010, -.062, np.sin(a) * .010)], .030, band=i % 2, node=node, bone=bn, th=.6, n=6)
    def plait(s, node, C, R, bone, pitch=.62):
        """Three-strand plait along a line: plump leaves that cross left over right."""
        C = np.asarray(C); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; at = lambda q: np.array([np.interp(q, L, C[:, i]) for i in range(3)]); st = R * s.H * pitch; k = int(L[-1] / st)
        for i in range(k):
            q = (i + .2) * st; g = 1 - .50 * (q / L[-1]) ** 1.6; p, p2 = at(q), at(min(q + st * 1.9, L[-1])); d = unit(at(min(q + .01, L[-1])) - at(max(q - .01, 0))); nrm = unit(grad(s.dist, p[None])[0] * V(1, 0, 1) + V(0, 0, -.6)); sd = np.cross(d, nrm); sg = 1 if i % 2 else -1; r = R * s.H * g
            for face in (1, -1): A = p + sd * sg * r * .95 + nrm * r * .10 * face; B = lerp(p, p2, .45) + sd * sg * r * .55 + nrm * r * .62 * face; D = p2 - sd * sg * r * .10 + nrm * r * .45 * face; E = p2 + d * r * .5 - sd * sg * r * .55 + nrm * r * .05 * face; s.lock([A, B, D, E], R * g * .56, band=(i % 2) if face > 0 else 2, node=node, bone=bone, th=.72, up=nrm * face + sd * sg * .35, n=6, prof=(.35, 1., 1.05, .8, .2))
    def st_bun(s, node, tie=(0, .30, -.45), R=.150, w=.05, fringe=True, ring='#d8a23f', low=False):
        s.swept(node, tie, w); T = s.h(*tie); ax = unit(V(0, .35, -1.)); c = T + ax * R * .55 * s.H; X = V(1, 0, 0); Y = np.cross(ax, X)
        for i in range(9):  # locks wound round into a knot
            a0 = i / 9 * 2 * np.pi; k = np.linspace(0, 1, 7); a = a0 + k * 2.4; rr = R * s.H * (.98 - .62 * k); C = c + (X * np.cos(a)[:, None] + Y * np.sin(a)[:, None]) * rr[:, None] + ax * (R * s.H * (-.30 + .85 * np.sin(k * 1.6)))[:, None]; s.lock(C, R * .46, band=i % 3 % 2, node=node, th=.60, up=(C - c), prof=(.5, 1., 1.1, .9, .4), n=7)
        s.tie(node, T + ax * .02 * s.H, ax, R * .72, ring, .020); fringe and s.fringe(node, -.10, .34, w)
    def st_long(s, node, L=1.25, w=.058, part=0., fringe=False):
        """Falls past the shoulders and lies on them."""
        s.cap(node, .040); r = s.r; J = lambda n, a: r.uniform(-a, a, n); X = part * .30; body = lambda P: s.dist(P)
        for el, m, l, cl, b, a0, a1 in ((4, 11, .80, .030, 3, 100, 260), (24, 13, .95, .050, 2, 84, 276), (46, 13, 1.10, .066, 1, 66, 294)): ph = np.linspace(a0, a1, m) + J(m, 2.5); P, N = s.scalp(ph, el + J(m, 2)); D = s.comb(P, N, (X * .7, .60, -.02), (0, -.10, 0), .12); s.locks(s.grow(P, D, l * L * r.uniform(.9, 1.08, m), 12, .75, cl, tipc=.030, body=body, bias=lambda t, p: V(0, 0, -.10) + r.normal(size=p.shape) * .05), w * r.uniform(.92, 1.15, m), np.minimum(3, b + (np.arange(m) % 3 == 0)), node=node, th=.34)
        for i in range(8):
            z = lerp(.24, -.26, i / 7); y = .13 + .36 * np.sqrt(max(.02, 1 - ((z + .05) / .40) ** 2))
            for sg in (1, -1): p = ray(s.hs, s.h(X, y - .10, z), (0, 1, 0), .3 * s.H); N = grad(s.hs, p[None]); D = unitn(N * .30 + V(sg * .95, .02, .16 if i < 2 else -.12)); C = s.grow(p, D, (1.0 + .04 * i) * L, 13, .72, .076, tipc=.034, body=body, bias=lambda t, p_: V(sg * .10 * (t < .4), 0, .0)); s.lock(C[0], w * 1.25, band=i % 2 if i % 3 else 0, node=node, th=.34)
        if fringe: s.fringe(node, X, .34, w)
    def st_curly(s, node, R=.085, L=1., n=150, tris=4200, low=-.10):
        """A soft cloud of springy curls, every clump its own coil."""
        r = np.random.default_rng(11); m = n * 5; i = np.arange(m) + .5; y = 1 - 2 * i / m; a = i * 2.399963; d = np.stack([np.sqrt(1 - y * y) * np.cos(a), y, np.sqrt(1 - y * y) * np.sin(a)], 1); ph, el = np.degrees(np.arctan2(d[:, 0], d[:, 2])), np.degrees(np.arcsin(y)); P, N = s.scalp(ph, el); q = (P - s.hc) / s.H; ok = q[:, 1] > s.hairline(np.radians(ph)) + .035; P, N, q = P[ok], N[ok], q[ok]; k = r.permutation(len(P)); keep = _thin(P[k], np.full(len(k), R * s.H * 1.5), R * s.H * 1.5)[0]; B = s.curlf = Sdf(g='head', mir=False, k=.004); st = []
        for p in keep:
            nn = grad(s.hs, p[None])[0]; h_ = (p - s.hc) / s.H; g = L * (.62 + .55 * smooth(-.1, .45, h_[1])) * r.uniform(.85, 1.15); rr = R * s.H * r.uniform(.85, 1.12); c = p + nn * rr * .55 * g; ax = unit(nn + r.normal(size=3) * .55); X = unit(np.cross(ax, V(.3, 1, .2))); Y = np.cross(ax, X); B.ell(c, [rr * .92] * 3, .006)
            for t0 in (0, 1): t = np.linspace(0, 1, 7); an = t * 4.6 + t0 * 3.1 + r.random(); C = c + (X * np.cos(an)[:, None] + Y * np.sin(an)[:, None]) * (rr * (1.02 - .55 * t))[:, None] + ax * (rr * (-.15 + 1.05 * t))[:, None]; B.chain(C, np.linspace(.36, .24, 7) * rr, .0035)
            st.append((c, ax))
        s.cap(node, .05, 900, .40); q = s.solid('hair', B, s.h(-.75, -.60, -.85), s.h(.75, .95, .75), .0034, tris, 'head', None, node=node, ao=False, agg=4); v = q['v']; cc = np.array([c for c, _ in st]); aa = np.array([a for _, a in st]); j = cKDTree(cc).query(v)[1]; e = v - cc[j]; X = unitn(np.cross(aa[j], V(.3, 1, .2))); Y = np.cross(aa[j], X); up_ = (e * aa[j]).sum(1) / (R * s.H); u = np.arctan2((e * Y).sum(1), (e * X).sum(1)) / (2 * np.pi); hd = (B.groups(v)[:, 0]); dist = np.linalg.norm(e, axis=1) / (R * s.H); q['uv'] = np.c_[up_ * .35 + j * .37, (np.clip(1.7 - 1.15 * smooth(.55, 1.35, dist) - .9 * smooth(-.4, .8, up_), 0, 2.9) // 1 + .30 + .5 * np.clip(dist - .6, 0, .9)) / 4]
from forge import _thin
