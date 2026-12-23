"""Folk: the anatomy every person in the game shares. Skeleton, face, eyes, brows, ears, neck and hands, all with sliders, so
twenty people can look like twenty people. Clothes are in wear.py, hair in hair.py.

Head units: h(x, y, z) counts from the middle of the head at eye height, 1 unit = chin to crown.
"""
from people import *

FACE = dict(  # sliders, 1 is the neutral young adult
    jaw=1., jawy=0., chin=1., chinz=0., cheek=1., cheeky=0., long=.955, brow=1., nose=1., nosew=1., nosez=1., nosey=.008, bridge=1., hook=0., lip=1., lipw=1., smile=.015, fat=0., old=0., neck=1.,
    eye=1., au=26., al=25., tilt=5., crease=7.5, eyex=.134, bw=60., lash=1., socket=1., ear=1., browy=0., browt=1., brow_a=0., browl=1., mouthy=0., adam=0.)

WIDE = .12  # the game holds the lids this much (radians) above their bind pose when the eyes are open, and turns them 1.12 down to shut them

class Folk(Person):
    def __init__(s, name, H=.262, face=None, sh=.165, hip=.090, legw=.112, armz=0., seed=None, **k):
        super().__init__(name, seed); s.H = H; s.F = {**FACE, **(face or {})}; s.sh, s.hipw, s.legw = sh, hip, legw; F = s.F
        s.hc = V(0, 1.428 + .47 * H, .012); B = s.bone; h = s.h
        B('root', None, [0, 0, 0]); B('hips', 'root', [0, .935, -.005]); B('spine', 'hips', [0, 1.03, -.004]); B('chest', 'spine', [0, 1.175, -.012]); B('neck', 'chest', [0, 1.385, -.028]); B('head', 'neck', [0, 1.462, -.010]); B('jaw', 'head', h(0, -.17, -.02))
        s.S = V(sh, 1.338, -.022); s.E = s.S + .258 * unit(V(.40, -.90, -.02)); s.W = s.E + .232 * unit(V(.30, -.93, .17)); s.Hj = V(hip, .905, -.004); s.K = V(lerp(hip, legw, .55), .492, .012); s.A = V(legw, .092, -.022)
        s.pair('fa', 'chest', s.S); s.pair('fb', 'fa', s.E); s.pair('fc', 'fb', s.W); s.hand_frame(); s.bone('gripA', 'fcL', s.hq(.080, .0, -.010) * V(-1, 1, 1)); s.bone('gripB', 'fcR', s.hq(.080, .0, -.010)); s.pair('ba', 'hips', s.Hj); s.pair('bb', 'ba', s.K); s.pair('bc', 'bb', s.A)
        s.eR = .101 * F['eye']; s.ec = s.h(F['eyex'], 0, .307 - .101 * F['eye']); s.pair('eye', 'head', s.ec); s.bone('lids', 'head', s.ec * V(0, 1, 1)); s.pose['lids'] = (-WIDE, 0, 0); s.pair('brow', 'head', h(.135, .16, .27)); s.info.update(H=.34, hc=[float(q) * SCALE for q in s.h(0, .03, -.03)])
        yaw = np.radians(9.); s.Re = np.stack([V(np.cos(yaw), 0, -np.sin(yaw)), V(0, 1, 0), V(np.sin(yaw), 0, np.cos(yaw))])  # rows: outward, up, forward
    def h(s, *a): return s.hc + s.H * np.array(a, float)
    def hp(s, P): q = (P - s.hc) / s.H; return np.c_[np.abs(q[:, 0]), q[:, 1:]]
    # -------------------------------------------------------- hands: the palm looks at the leg, fingers half curled, made to close round a shaft that runs front to back
    def hand_frame(s): d = unit(s.W - s.E); f = unit(V(0, 0, 1) - d * d[2]); s.hf = np.stack([d, f, unit(np.cross(d, f)) * (-1 if np.cross(d, f)[0] > 0 else 1)]); s.hsz = s.__dict__.get('hsz', 1.)
    def hq(s, a, b, c): return s.W + np.array([a, b, c], float) * s.hsz @ s.hf
    def hands(s, paint=None, bare=0., tris=2400, glove=0., mat='skin', slim=1.):
        """bare: how far up the forearm the skin shows (0 wrist, 1 elbow). glove: extra thickness."""
        B = Sdf(g='fc', k=.008); q, h_, g = s.hq, s.hsz, glove; r = lambda x: (x * slim) * h_ + g; n = s.hf[2]
        if bare: B.cap(lerp(s.W, s.E, bare), lerp(s.W, s.E, .55 * bare), .041 * slim + g, .036 * slim + g, .01, g='arm'); B.cap(lerp(s.W, s.E, .55 * bare), q(-.004, 0, -.002), .036 * slim + g, .0245 * slim + g, .01, g='arm')
        else: B.cap(lerp(s.W, s.E, .16), q(-.004, 0, -.002), .027 * slim + g, .0245 * slim + g, .01, g='arm')
        B.slab(q(-.006, 0, -.002), q(.030, .002, -.010), r(.026), r(.034), n, .70, .014); B.slab(q(.030, .002, -.010), q(.074, .001, -.013), r(.036), r(.041), n, .40, .014); B.ell(q(.034, .026, .000), np.array([.030, .019, .017]) * h_ * slim + g, .014, s.hf.T)
        for b, l, w, an in ((.0305, .073, .0112, (14, 38, 58)), (.0105, .080, .0116, (18, 44, 62)), (-.0100, .074, .0110, (22, 50, 66)), (-.0285, .058, .0098, (26, 54, 70))):
            p = np.array([.076 - abs(b - .008) * .12, b, -.012]); C = [p]
            for f_, a_ in zip((.44, .31, .25), an): a_ = np.radians(a_); p = p + np.array([np.cos(a_), (b * .5 - .004) * 1.2 * (f_ > .4), np.sin(a_)]) * l * f_; C.append(p)
            C = [q(*c) for c in C]; k = .0035; B.cap(C[0], C[1], r(w * 1.06), r(w), k, 'fing'); B.cap(C[1], C[2], r(w), r(w * .93), k, 'fing'); B.cap(C[2], C[3], r(w * .93), r(w * .80), k, 'fing'); B.ell(C[1], [r(w * 1.10)] * 3, k, g='fing'); B.ell(C[0] - s.hf[2] * .002, [r(w * 1.10)] * 3, .006)
        T = [q(.012, .022, .004), q(.036, .040, .011), q(.060, .046, .020), q(.079, .042, .027)]; B.cap(T[0], T[1], r(.0165), r(.0140), .012); B.cap(T[1], T[2], r(.0135), r(.0122), .004); B.cap(T[2], T[3], r(.0122), r(.0098), .004); s.nails = [(q(*np.array(c)), ) for c in ()]
        def wt(P):
            G = B.groups(P); gi = {g_: i for i, g_ in enumerate(B.gn)}; W = np.zeros((len(P), len(s.bones)), np.float32); x = P[:, 0] > 0; W += s.group(P, 'arm') if 'arm' in gi else 0; t = ((P * V(1, 1, 1) * np.where(x, 1, -1)[:, None] * V(1, 0, 0) + P * V(0, 1, 1)) - s.W) @ s.hf[0] / h_; df = G[:, gi['fing']] - np.minimum(G[:, gi['fc']], 9); f_ = smooth(.066, .088, t) * smooth(.004, -.004, df)
            for c, g_, m in (('R', 'gripB', x), ('L', 'gripA', ~x)): W[m] *= (1 - f_[m])[:, None]; W[m, s.bi[g_]] += f_[m]
            return W
        s.handf = B; E_ = lerp(s.W, s.E, max(bare, .16)); lo = np.minimum(q(.16, -.07, -.05), np.minimum(E_, s.W)) - .055; hi = np.max([q(.0, .07, .07), q(.10, .05, .03), E_, s.W], 0) + .055 + V(.03, 0, .01); f = lambda P: B(P); f.sdf = B
        for sg in (1, -1): a, b = lo * V(sg, 1, 1), hi * V(sg, 1, 1); hc_ = q(.075, .0, -.02) * V(sg, 1, 1); s.solid(mat, f, np.minimum(a, b), np.maximum(a, b), .0021, int(tris * (1 + .35 * bare)) // 2, wt, paint or s.hand_paint, tex=1.15, focus=(lambda v, c=hc_: c + (v - c) * (1 + 1.1 * np.exp(-(np.linalg.norm(v - c, axis=1) / .085) ** 2))[:, None]) if bare else None)
    def hand_paint(s, P, N, a):
        c, h_, r, *_ = s.face_paint(P, N, a, rims=False); q = (P * np.where(P[:, :1] > 0, V(1, 1, 1), V(-1, 1, 1)) - s.W) @ s.hf.T / s.hsz; k = s.handf.groups(np.c_[np.abs(P[:, 0]), P[:, 1:]]); fi = s.handf.gn.index('fing'); tip = smooth(.085, .125, q[:, 0]) * .30; c = mix(c, V(.96, .64, .58), tip + .22 * np.exp(-((q[:, 0] - .080) / .012) ** 2) * smooth(.0, -.012, q[:, 2])); return c, h_, r
    # -------------------------------------------------------- eyelid curves, angles on the eyeball in radians
    def lids(s, t):
        F = s.F; c = np.clip(np.abs(t), 0, 1); ti = np.radians(F['tilt']) * t; up = np.radians(F['au']) * (1 - c ** 2.3) ** .85 * (1 - .10 * t) + ti; lo = -np.radians(F['al']) * (1 - c ** 2.6) ** .85 * (1 + .16 * t) + ti; cr = up + np.radians(F['crease']) * (1 - .55 * c ** 2) * np.sqrt(np.clip(1 - c ** 8, 0, 1)); return up, lo, cr
    def eyeq(s, P):
        q = (np.c_[np.abs(P[:, 0]), P[:, 1:]] - s.ec) @ s.Re.T; r = np.linalg.norm(q, axis=1) + 1e-9; return q, r, np.arctan2(q[:, 1], q[:, 2]), np.degrees(np.arcsin(np.clip(q[:, 0] / r, -1, 1))) / s.F['bw']
    def eyept(s, t, a, r):
        """A point on the eyeball sphere: t across (-1 inner corner, 1 outer corner), a lid angle, r radius in head units."""
        b = np.radians(np.asarray(t) * s.F['bw']); q = np.stack([np.sin(b), np.cos(b) * np.sin(a), np.cos(b) * np.cos(a)], -1) * np.reshape(np.asarray(r, float) * s.H, (-1, 1) if np.ndim(r) else ()); return q @ s.Re + s.ec
    # -------------------------------------------------------- the head as one function
    def head(s, tris=9000, res=.0017, tex=2.3, paint=None):
        F, H, h = s.F, s.H, s.h; B = s.hs = Sdf(g='head'); e = lambda c, r, k, R=None, op=1: B.ell(h(*c), np.array(r) * H, k * H, R, op=op); c = lambda a, b, ra, rb, k: B.cap(h(*a), h(*b), ra * H, rb * H, k * H); lg = F['long']; J = F['jaw']; my = F['mouthy']; ft = F['fat']
        e((0, .175, -.055), (.298, .335, .378), .02); e((0, .02, .065), (.270 + .02 * ft, .30, .268), .10); e((0, -.13 * lg, .050), (.262 + .035 * ft, .250, .246), .12); e((0, -.22 * lg, .110), (.190 + .03 * ft, .200, .222), .10)
        c((.196 * J, -.170 + F['jawy'], .010), (.048, -.396 * lg, .205), .062, .044, .10); e((0, -.402 * lg, .236 + F['chinz']), (.058 * F['chin'], .054, .058), .075); e((.158, -.128 + F['cheeky'], .186), (.098, .082 + .02 * ft, .100), .10); e((.100, -.262 * lg, .165), (.100, .110, .115), .09)
        if F['cheek'] != 1: e((.165, -.105 + F['cheeky'], .198), (.088 * F['cheek'], .070, .098 * F['cheek']), .08)
        if ft > 0: e((0, -.40, .10), (.15 + .04 * ft, .075, .13), .10)
        c((.040, .092, .300 + .012 * (F['brow'] - 1)), (.200, .106, .214), .028 * F['brow'], .022 * F['brow'], .07); e((.142, .006, .352), np.array((.100, .064, .050)) * V(1, 1, F['socket']), .070, None, -1)
        # nose: bridge, tip, wings, nostrils
        nz, nw, ny, hk = F['nosez'], F['nosew'], F['nosey'], F['hook']; tip = V(0, -.128 + ny - .014 * hk, .326 + .058 * nz * F['nose'] - .006 * hk); br = V(0, .055, .302 + .012 * F['bridge']); mid = lerp(br, tip, .55) + V(0, 0, .008 * (F['bridge'] - 1) + .018 * hk)
        e((0, -.118 + ny, .296), np.array((.062 * nw, .046, .054)), .050); c(br, mid, .024 * nw ** .5, .027 * nw ** .5, .055); c(mid, tip + V(0, .004, -.010), .027 * nw ** .5, .031 * nw, .030); e(tip, np.array((.036 * nw, .030, .032)) * F['nose'] ** .4, .022); e((.0385 * nw, tip[1] - .014, tip[2] - .026), (.0210 * nw, .0210, .029), .016); e((.0190 * nw, tip[1] - .032, tip[2] - .012), (.0105 * nw, .0075, .0140), .009, rot(10, -22, 0), -1)
        # mouth: a soft muzzle, two lips with a cupid's bow, small dents at the corners
        lw, lp = .102 * F['lipw'], F['lip']; m0 = -.258 * lg + my; s.lw, s.m0 = lw, m0; zl = .344 + F['chinz'] * .5; e((0, m0 - .002, .262 + F['chinz'] * .5), (.132 * F['lipw'], .086, .074), .08); sm = F['smile']
        e((0, m0 - .062, zl + .010), (.060, .015, .018), .030, None, -1)
        if F['old']: o = F['old']; e((.130, -.085, .283), (.052, .020, .020), .03)
        # ear
        a = F['ear']; R = rot(-12, -24, -5); E = V(.288, -.030, -.050); o = lambda x, y, z: E + (R @ V(x, y, z)) * a
        e(o(.012, .012, .0), np.array((.020, .098, .058)) * a, .018, R); e(o(.010, -.070, .010), np.array((.017, .038, .030)) * a, .018, R); e(o(.034, .022, .002), np.array((.016, .070, .036)) * a, .010, R, -1); e(o(.030, -.018, .014), np.array((.022, .032, .022)) * a, .010, R, -1); B.chain([h(*o(.022, .062, -.006)), h(*o(.026, .025, -.020)), h(*o(.022, -.025, -.016))], np.array([.008, .010, .007]) * a * H, .008 * H); e(o(.026, -.022, .034), np.array((.011, .018, .010)) * a, .010, R)
        # neck, with the two long muscles that meet at the collar bones
        n = F['neck']; B.chain([h(0, -.12, -.10), h(0, -.40, -.105), h(0, -.62, -.150)], np.array([.170, .158, .176]) * n * H, .09 * H, g='torso'); B.cap(h(.17, -.14, -.12), h(.045, -.63, .015), .034 * n * H, .030 * n * H, .05 * H, g='torso'); B.cap(h(0, -.62, -.16), h(.42, -.80, -.17), .14 * H, .09 * H, .12 * H, g='torso')
        if F['adam']: e((0, -.52, .055), (.026, .040, .030), .035)
        R_, th, gp = s.eR, .0115, .0050
        def shell(P):  # the face with the lids closed over the eyeball: what the eye patches lie on
            Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = B(Q); near = np.nonzero(np.linalg.norm(Q - s.ec, axis=1) < (R_ + .075) * H)[0]
            if len(near): q, r, a, t = s.eyeq(Q[near]); d[near] = smin(d[near], np.maximum(r - (R_ + th) * H, -q[:, 2] - .02 * H), .042 * H)
            return d
        rw, U_ = s.socket(shell, np.linspace(0, 1.15, 16)); tree = cKDTree(np.vstack(rw)); U_ = np.repeat(U_, len(rw[0]))
        def face(P):
            Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = shell(P); near = np.nonzero(np.linalg.norm(Q - s.ec, axis=1) < (R_ + .075) * H)[0]
            if len(near): q, r, a, t = s.eyeq(Q[near]); g_, j_ = tree.query(Q[near]); up, lo, cr = s.lids(t); ins = (a < cr) & (a > lo) & (np.abs(t) < 1); op = np.where(ins, -.02 * H, (U_[j_] * .055 - .030 + .008 * smooth(-.6, -1., t)) * H + g_ * 1.2); cut = np.maximum(np.maximum(op, -(q[:, 2] - .25 * R_ * H)), r - np.where(ins, R_ + .018, R_ + .06) * H); d[near] = np.maximum(d[near], -cut)
            x, y, z = Q[:, 0] / H, (Q[:, 1] - s.hc[1]) / H, (Q[:, 2] - s.hc[2]) / H; m = (z > .12) & (np.abs(y - m0) < .09) & (x < lw + .03)
            if m.any(): xm, ym, zm = x[m], y[m] - s.lipline(x[m]), z[m]; slot = np.maximum(np.maximum(np.abs(ym) - .013 * np.sqrt(np.clip(1 - (xm / lw) ** 2, 0, 1)), xm - lw * .93), .235 - zm); bag = (np.sqrt((xm / .098) ** 2 + ((ym + .004) / .052) ** 2 + ((zm - .240) / .062) ** 2) - 1) * .05; d[m] = np.maximum(d[m], -np.minimum(slot, bag) * H)
            return d
        s.shell = shell
        face.sdf = B; s.face = face
        def wt(P):
            G = B.groups(P); W = s.weigh(P, G, B.gn, .02); p = s.hp(P); hd, j, nk = s.bi['head'], s.bi['jaw'], s.bi['neck']  # lower lip, chin and jaw line follow the jaw bone
            yl = s.lipline(p[:, 0]); low = smooth(.004, -.004, p[:, 1] - yl); fr = smooth(.10, .24, p[:, 2]) * smooth(lw * 1.9, lw * .9, p[:, 0]); far_ = smooth(-.17, -.33, p[:, 1] - .28 * np.clip(.2 - p[:, 2], 0, .3)) * smooth(-.08, .14, p[:, 2]) * smooth(-.62, -.44, p[:, 1]); k = np.maximum(low * fr, far_ * lerp(1., low, smooth(lw * 1.5, lw * 1., p[:, 0]))); k = k * lerp(.30, 1., smooth(.0, .080, np.hypot(p[:, 0] - lw, p[:, 1] - s.lipline(np.array([lw]))[0]))); t = W[:, hd].copy(); W[:, hd] = t * (1 - k); W[:, j] += t * k; return W
        s.wt = wt; P_ = s.solid('skin', face, h(-.42, -.74, -.52), h(.42, .56, .48), res, tris, wt, paint or s.face_paint, tex=lambda v: 1 + (tex - 1) * smooth(.02, .16, s.hp(v)[:, 2]) * smooth(-.50, -.40, s.hp(v)[:, 1]), focus=lambda v: (lambda c, d: c + (v - c) * (1 + 1.6 * np.exp(-(np.linalg.norm(v - c, axis=1) / (.23 * H)) ** 2))[:, None])(h(0, -.11, .36), 0)); q = np.abs(s.shell(P_['v'])) < .0016; P_['n'][q] = grad(s.shell, P_['v'][q]); s.eyes(); return P_
    def socket(s, f, us, full=0, M=22):
        """Rings on the face around the eye opening: u = 0 at the fold and the lower lid, 1 at the outer edge."""
        t = np.r_[np.linspace(1, -1, M), np.linspace(-1, 1, M)[1:-1]]; t = np.sign(t) * np.sin(np.abs(t) * np.pi / 2); top = np.r_[np.ones(M), np.zeros(M - 2)]; an = np.where(top > 0, s.lids(t)[2], s.lids(t)[1]); C0 = s.eyept(t, an, s.eR + .0115); T = unitn(np.roll(C0, -1, 0) - np.roll(C0, 1, 0)); O = np.cross(T, unitn(C0 - s.ec)); O = O if ((O * (C0 - C0.mean(0))).sum(1)).sum() > 0 else -O; O = unitn(sum(np.roll(O, k_, 0) for k_ in (-1, 0, 1))); wd = lerp(.036, .060, smooth(-1., -.1, t)) * s.H
        rows = [onto(f, C0 + O * (u * wd)[:, None], 0, 3) for u in us]; return (rows, list(us), t, an, top, C0, O) if full else (rows, np.array(us, float))
    def eyes(s):
        """Eyeball, a thin moving upper lid with its lash line, and the iris with its light."""
        H, R, F = s.H, s.eR, s.F; g = lambda nu, nv: np.array([t for i in range(nv - 1) for j in range(nu - 1) for t in ([i * nu + j, i * nu + j + 1, (i + 1) * nu + j], [i * nu + j + 1, (i + 1) * nu + j + 1, (i + 1) * nu + j])])
        def patch(mat, T, A, r, bone, paint, aux=None, **k):
            nv, nu = T.shape; v = s.eyept(T.ravel(), A.ravel(), np.ravel(r) if np.ndim(r) else np.full(T.size, r)); f = g(nu, nv); n = unitn(v - s.ec); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ n[f[0, 0]] > 0 else f[:, ::-1]; a, b = (np.zeros(T.size), np.zeros(T.size)) if aux is None else aux; s.both(mat, (v, f, a, b), bone, paint, **k)
        t, a = np.meshgrid(np.linspace(-1.35, 1.35, 15), np.linspace(-1.05, 1.05, 13)); patch('eye', t, a, R, 'eye', s.sclera_paint, tex=1.)
        t, k = np.meshgrid(np.linspace(-1.04, 1.04, 15), np.r_[-.012, 0, .06, .15, .27, .41, .56, .74, 1.]); up = s.lids(t)[0] - WIDE; A = up + np.radians(108) * np.maximum(k, 0); r = np.where(k < 0, R * .995, R + .0062); patch('skin', t, A, r, 'lids', s.lid_paint, (k.ravel(), t.ravel()), tex=2.3); s.parts[-1]['noao'] = s.parts[-2]['noao'] = True
        # skin around the eye: clean rings from the lid edge out to the socket, laid on the face
        rows, tv, t, an, top, C0, O = s.socket(s.shell, (0, .05, .14, .28, .46, .70, 1.0, 1.03), 1)
        rows = [s.eyept(t, an, R + .0015), s.eyept(t, an, R + .0075)] + [q + unitn(q - s.ec) * (.0018 * H * np.exp(-((u - .05) / .07) ** 2)) + grad(s.shell, q) * (.0001 + .0004 * smooth(.3, .7, u) - .0016 * (u > 1)) for q, u in zip(rows, tv)]; tv = [-.2, -.1, *tv]
        s.ring('skin', rows, tv, top, 'head', s.socket_paint, s.shell, tex=2.3)
        s.mouth()
        # lash line: a dark ledge along the lid that lifts and thins out past the outer corner
        L = F['lash']; t = np.r_[np.linspace(-1.0, .9, 13), 1.02, 1.10 + .10 * L]; up = s.lids(t)[0] - WIDE + np.radians(1.0) + np.radians(9. * L) * smooth(.62, 1.22, t); C = s.eyept(t, up, np.linspace(R + .006, R + .013 + .010 * L, len(t))); w = np.interp(t, [-1, -.7, .2, .75, 1.0, 1.25], np.array([.0020, .0050, .0078, .0088, .0055, .0004]) * (.55 + .45 * L)) * H; out = unitn(C - s.ec); m = sweep2(C, [(-1., -.55), (.5, -.35), (1.2, .0), (.5, .45), (-1., .55)], len(C) * 2, lambda t_, C_: np.cross(unitn(np.gradient(C_, axis=0)), unitn(C_ - s.ec)) * -1, w=w, h=w * 1., smooth_=True); s.both('eye', m, 'lids', s.lash_paint, tex=.6)
        if F['lash'] > 1.05:  # two or three single lashes at the corner
            for t0, l in ((.70, .020), (.92, .027), (1.08, .024)): u0 = s.lids(np.array([t0]))[0] - WIDE; a_, b_, c_ = s.eyept([t0], u0 + .02, R + .010)[0], s.eyept([t0 + .10], u0 + .10, R + .010 + l * .8)[0], s.eyept([t0 + .24], u0 + .30, R + .012 + l * 1.25)[0]; s.both('eye', sweep2([a_, b_, c_], circle(5), 5, (0, 0, 1), w=np.array([.0034, .0024, .0003]) * H, h=np.array([.0034, .0024, .0003]) * H), 'lids', s.lash_paint, tex=.4)
        rho = np.r_[0, .30, .55, .80, 1.]; ph = np.arange(29) / 28 * 2 * np.pi; k, p = np.meshgrid(rho, ph, indexing='ij'); ang = np.arcsin(.645) * k; d = np.stack([np.sin(ang) * np.cos(p), np.sin(ang) * np.sin(p), np.cos(ang)], -1).reshape(-1, 3); gz = np.radians(3.5); G = np.stack([V(np.cos(gz), 0, -np.sin(gz)), V(0, 1, 0), V(np.sin(gz), 0, np.cos(gz))]); v = s.ec + d @ G * ((R * 1.004 + .0017 * (1 - k.ravel() ** 2)) * H)[:, None]; n = d @ G; f = g(29, 5); c = np.cross(v[f[60, 1]] - v[f[60, 0]], v[f[60, 2]] - v[f[60, 0]]); f = f if c @ n[f[60, 0]] > 0 else f[:, ::-1]; x, y = (k * np.cos(p)).ravel(), (k * np.sin(p)).ravel()
        for sg in (1, -1): s.add('eye_iris', v * V(sg, 1, 1), f if sg > 0 else f[:, ::-1], 'eyeR' if sg > 0 else 'eyeL', None, n=n * V(sg, 1, 1), uv=np.c_[.5 + .49 * x * sg, .5 - .49 * y])
    def lipline(s, x): F = s.F; k = np.clip(np.abs(x) / s.lw, 0, 1.3); return s.m0 + F['smile'] * k ** 2.6 - .0018 * np.exp(-(x / .020) ** 2)
    def ring(s, mat, rows, tv, side, w, paint, f=None, both=True, close=True, **k):
        """A clean patch of rings, inside to outside. The last rings take their light from the surface f they lie on."""
        m, n = len(rows), len(rows[0]); v = np.vstack(rows); F_ = []
        for i in range(m - 1):
            for j in range(n if close else n - 1): q = (j + 1) % n; a, b, c, d = i * n + j, i * n + q, (i + 1) * n + j, (i + 1) * n + q; F_ += [[a, b, c], [b, d, c]]
        F_ = np.array(F_); nn = normals(v, F_); u = np.repeat(tv, n)
        if f is not None:
            g_ = grad(f, v); i = n * (m - 2)
            if (nn[i:] * g_[i:]).sum() < 0: F_ = F_[:, ::-1]; nn = -nn
            nn = unitn(lerp(nn, g_, smooth(.45, .9, u)[:, None]))
        a = np.c_[u, np.tile(side, m)]
        for sg in ((1, -1) if both else (1,)): s.add(mat, v * V(sg, 1, 1), F_ if sg > 0 else F_[:, ::-1], (w + 'R' if w + 'R' in s.bi else w) if isinstance(w, str) else w(v * V(sg, 1, 1), a), paint, a, n=nn * V(sg, 1, 1), **k)
    def mouth(s):
        """Two lips with a cupid's bow that meet in one clean line and part with the jaw, a dark mouth and a row of teeth behind them."""
        H, F, lw, m0 = s.H, s.F, s.lw, s.m0; lp = F['lip']; N_ = 25; ph = np.linspace(0, np.pi, N_); cx = np.cos(ph); cx = np.sign(cx) * np.abs(cx) ** .92; bow = lambda x: (1 - .20 * np.exp(-(x / .014) ** 2) + .06 * np.exp(-((np.abs(x) - .028) / .014) ** 2))
        def front(x, y):
            o = np.stack([s.h(a, b, .56) for a, b in zip(x, y)]); a, b = np.zeros(len(o)), np.full(len(o), .36 * H)
            for _ in range(22): c = (a + b) / 2; q = s.shell(o - V(0, 0, 1) * c[:, None]) > 0; a, b = np.where(q, c, a), np.where(q, b, c)
            return o - V(0, 0, 1) * a[:, None]
        for up in (1, 0):
            sg = 1 if up else -1; k = np.clip(1 - np.abs(cx) ** 2.2, 0, 1); hh = (.0205 * lp * bow(cx * lw) * k ** .90 if up else .0250 * lp * k ** .72) + .0012; x0 = cx * lw; y0 = s.lipline(x0); rows, tv = [], []
            out = lambda u: (x0 * (1 + .045 * min(u, 1)) + np.sign(cx) * np.abs(cx) ** 6 * max(u - 1, 0) * .040, y0 + sg * (hh * min(u, 1) + (.030 * k ** .5 + .004) * max(u - 1, 0)))
            for dz, dy in ((.050, .020), (.022, .009)): q = front(x0 * .97, y0); rows.append(q + V(0, sg * dy * H, -dz * H) * np.clip(k * 1.6, .15, 1)[:, None]); tv.append(-dz * 10)
            prof = ((0, -.0085), (.07, .0005), (.22, .0085), (.45, .0118), (.70, .0088), (.90, .0030), (1.0, .0014), (1.18, .0012), (1.5, .0016), (2., .0016), (2.04, -.006)) if up else ((0, -.0085), (.07, .0010), (.22, .0100), (.45, .0140), (.70, .0100), (.90, .0030), (1.0, .0014), (1.18, .0012), (1.5, .0016), (2., .0016), (2.04, -.006))
            for u, d in prof: x, y = out(u); q = front(x, y); rows.append(q + grad(s.shell, q) * (d * H * ((.25 + .75 * k ** .5) * lerp(1, lp, .6) if u <= 1.2 else np.ones(N_)))[:, None]); tv.append(u)
            s.ring('skin', rows, np.array(tv) / 2., np.full(N_, float(up)), lambda v, a: s.wt(v + V(0, (.009 if a[0, 1] else -.009) * H, 0) * (a[:, :1] < .3)), s.lip_paint, s.shell, both=False, close=False, tex=2.3)
        zt = front(np.array([0., .05, .078]), np.array([m0] * 3))[:, 2]; C = np.array([[s.h(x, 0, 0)[0], s.h(0, m0 + .010, 0)[1], z - .030 * H] for x, z in zip((-.078, -.05, 0, .05, .078), zt[[2, 1, 0, 1, 2]])]); s.swept('eye', sweep2(C, flatp(1, 1), 13, (0, 0, 1), w=.011 * H, h=.004 * H), 'head', lambda P, N, a: (np.tile(V(.80, .76, .68), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .3)), tex=.4)
    def iris(s, tint='#4a8fa8', ring=None, dark=.16, S=256):
        """Grey-scale iris that takes its colour from the material tint, so eye colour is an option. ring: colour of a thin glowing ring."""
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; y = -y; r = np.hypot(x, y); a = np.arctan2(y, x); fib = noise3(np.stack([np.cos(a) * 5, np.sin(a) * 5, r * .7], -1).reshape(-1, 3), 2.4, 3).reshape(S, S); I = lerp(.36, 1.05, smooth(.55, -.85, y)) * (.84 + .34 * fib); I = I * lerp(1., dark * 1.4, smooth(.74, .95, r)); I = I * lerp(.62, 1., smooth(.36, .58, r)); pu = smooth(.39, .35, r); c = np.repeat(I[..., None], 3, 2); e = np.zeros((S, S, 3))
        if ring: q = np.exp(-((r - .52) / .030) ** 2) * (.70 + .6 * fib) * lerp(.30, 1., smooth(.6, -.4, y)); e += hexc(ring) * q[..., None] * .8; c = c * (1 - .7 * q)[..., None]
        c = c * (1 - pu)[..., None] + .012 * pu[..., None]; e = e * (1 - pu)[..., None]
        for X, Y, rx, ry, k in ((-.30, .36, .19, .17, 1.), (.34, -.40, .10, .08, .42)): q = smooth(1.12, .88, np.hypot((x - X) / rx, (y - Y) / ry)) * k; e = mix(e, V(1, 1, 1), q); c = mix(c, V(1, 1, 1), q)
        im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); s.mats['eye_iris'] = dict(tint=hexc(tint), rough=.12, pic=dict(color=im(c), emit=im(e)))
    # -------------------------------------------------------- paint
    def sclera_paint(s, P, N, a): q, r, an, t = s.eyeq(P); c = mix(V(.86, .845, .82), V(.70, .56, .52), smooth(.62, 1.15, np.abs(t)) * .8); up = s.lids(np.clip(t, -1, 1))[0]; return c * lerp(.50, 1., smooth(.02, .42, up - an))[:, None], np.zeros(len(P)), np.full(len(P), .22)
    def lash_paint(s, P, N, a): return np.tile(V(.030, .018, .020), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .6)
    def lid_paint(s, P, N, a): c, h_, r, *_ = s.face_paint(P, N, a); k = a[:, 0]; return mix(c, c * V(.70, .52, .50), smooth(.10, .0, k) * .8 + .22 * s.F.get('shadow', 0) * smooth(.4, .1, k)), h_ * 0, r
    def lip_paint(s, P, N, a):
        c, h_, r, *_ = s.face_paint(P, N, a, rims=False); K = {**Folk.skinp, **s.__dict__.get('skin', {})}; u, up = a[:, 0] * 2, a[:, 1]; x = np.abs(s.hp(P)[:, 0]) / s.lw; n = noise3(P * V(3, 1, 1), 160., 2); k = K['lipk'] * smooth(1.06, .84, u) * smooth(1.04, .80, x); lc = c * V(*K['lips']) * lerp(1., .80, up)[:, None] * (1 + .10 * (n - .5))[:, None]
        c = mix(c, lc, k); c = mix(c, V(.15, .035, .04), smooth(.10, .015, u) * smooth(1.05, .75, x) * .92); return c, h_ * 0 + (n - .5) * .00012 * smooth(1, .8, u), r - .16 * k
    def socket_paint(s, P, N, a): c, h_, r, *_ = s.face_paint(P, N, a, rims=False); u, top = a[:, 0], a[:, 1]; k = np.exp(-(np.maximum(u, 0) / .10) ** 2); c = mix(c, c * lerp(V(.93, .74, .70), V(.72, .54, .50), top[:, None]), k * .8); c = mix(c, c * V(.42, .27, .25), (1 - top) * np.exp(-((u + .10) / .07) ** 2) * .62); c = c * mix(np.ones((len(P), 3)), V(.88, .76, .74), top * np.exp(-((u - .22) / .2) ** 2) * .35); return c, h_ * 0, r
    skinp = dict(blush=1., lips=(.88, .54, .51), lipk=.80, beard=0., freckles=0., age=0., paint=None)
    def face_paint(s, P, N, a, rims=True):
        """Near-white skin with only its warm and cool places painted in: the tone itself is the material tint."""
        q = s.hp(P); x, y, z = q.T; K = {**Folk.skinp, **s.__dict__.get('skin', {})}; g = lambda c, r: np.exp(-(((x - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2)); F = s.F; lg = F['long']
        n1, n2 = noise3(P, 26., 3), noise3(P + 3, 90., 2); c = np.tile(V(.92, .90, .885), (len(P), 1)) * (1 + .07 * (n1 - .5) + .05 * (n2 - .5))[:, None]; warm = V(.96, .66, .60)
        c = mix(c, c * V(1.03, 1.02, .96), smooth(.10, .28, y) * smooth(0., .2, z)); b = K['blush']; c = mix(c, warm, np.clip(.62 * b * g((.165, -.120, .25), (.090, .066, .14)) + .50 * b * g((0, -.125, .39), (.060, .040, .060)) + .34 * g((.33, -.03, -.05), (.08, .13, .08)) + .22 * b * g((0, -.40, .28), (.07, .05, .1)) + .16 * g((.13, .0, .30), (.11, .07, .10)), 0, .8))
        c = c * (1 - .10 * smooth(-.36, -.52, y) - .06 * smooth(.16, .34, x) * smooth(.3, .0, z))[:, None]
        if K['beard']: bz = smooth(-.13, -.24, y + .28 * np.clip(.24 - z, 0, .3)) * smooth(-.50, -.42, y) * smooth(-.02, .10, z) * (1 - .8 * np.exp(-((x / .05) ** 2 + ((y + .33) / .025) ** 2))); c = c * mix(np.ones((len(P), 3)), V(.70, .73, .80), bz * K['beard'] * (.7 + .5 * n2))
        eq, r, an, t = s.eyeq(P); up, lo, cr = s.lids(np.clip(t, -1, 1)); ne = smooth(1.45, 1.12, r / (s.eR * s.H)) * smooth(1.28, .95, np.abs(t)) * (eq[:, 2] > 0) * 0; c = mix(c, c * V(.56, .38, .34), ne * np.exp(-((an - cr) / .035) ** 2) * .7); c = mix(c, c * V(.80, .56, .52), ne * np.exp(-((an - lo) / .050) ** 2) * .8); c = c * mix(np.ones((len(P), 3)), V(.86, .74, .74), ne * smooth(.5, .0, np.abs(an - cr - .20)) * .5)
        c = mix(c, V(.22, .05, .055), smooth(.004, .014, s.shell(P) * -1 / s.H) * (z > .1) * (np.abs(y - s.m0) < .08) * (x < .12))
        nt = np.exp(-(((x - .0185 * F['nosew']) / .0085) ** 2 + ((y + .172 - F['nosey']) / .0075) ** 2)) * (z > .30); c = mix(c, V(.34, .13, .11), np.clip(nt * 1.2, 0, .85))
        if K['freckles']: fr = smooth(.70, .78, noise3(P + 9, 260., 1)) * smooth(.5, .62, noise3(P + 4, 60., 2)) * (g((.12, -.10, .30), (.12, .05, .12)) + g((0, -.10, .40), (.06, .05, .08))); c = mix(c, c * V(.72, .50, .38), np.clip(fr * K['freckles'], 0, .8))
        hm = (n2 - .5) * .00006 + (noise3(P, 420., 2) - .5) * .00008 * smooth(.0, .3, z)
        if K['age']: w = K['age']; ln = lambda y0, x1: np.exp(-((y - y0 - .010 * np.cos(x * 14)) / .0042) ** 2) * smooth(x1, x1 * .6, x) * (z > .15); l = (ln(.235, .17) + ln(.278, .15) + ln(.195, .10)) * .8 + ne * 0; cf = sum(np.exp(-((y - .01 - (x - .225) * k) / .0045) ** 2) * smooth(.222, .236, x) * smooth(.285, .262, x) for k in (-.55, .05, .6)); bg = np.exp(-((y + .101 - 6.5 * (x - .130) ** 2) / .0058) ** 2) * smooth(.062, .090, x) * smooth(.200, .165, x) * (z > .1); nl = np.exp(-((x - .070 - .052 * smooth(-.145, -.235, y)) / .0060) ** 2) * smooth(-.140, -.165, y) * smooth(-.262, -.225, y) * (z > .1); l = np.clip(l + cf + .75 * bg + .7 * nl, 0, 1); c = c * (1 - .16 * w * l)[:, None]; hm -= l * .0011 * w
        if K['paint']: c = K['paint'](s, P, q, c, n1)
        return c.clip(0, 1), hm, .56 - .10 * g((0, -.12, .42), (.05, .06, .06)) - .06 * g((0, .22, .3), (.12, .1, .1))
    # -------------------------------------------------------- brows
    def brows(s, mat='hair', paint=None, node='body', uv=None):
        F = s.F; y0 = F['browy']; a = F['brow_a']; L = F['browl']; pts = [(.046, .118 + .016 * a, .33), (.096, .136 + .010 * a, .33), (.160, .146 - .004 * a, .30), (.226 * L ** .3, .112 - .014 * a, .22)]; C = np.array([s.h(x, y + y0, z) for x, y, z in pts]); C = catmull(C, 9); C = np.array([ray(s.face, p + V(0, 0, .10), V(0, 0, -1), .2, True) for p in C]); N = grad(s.face, C); C = C + N * .0021; w = np.interp(np.linspace(0, 1, 9), [0, .16, .48, .8, 1], np.array([.0040, .0140, .0150, .0085, .0010]) * F['browt']) * s.H
        m = sweep2(C, [(-1, -.5), (1, -.5), (.85, .25), (.0, .55), (-.85, .25)], 13, lambda t, C_: grad(s.face, C_), w=w, h=np.maximum(w * .62, .0008)); s.both(mat, m, 'brow', paint, node=node); return m
