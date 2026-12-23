"""Folk: the anatomy every person in the game shares. Skeleton, face, eyes, brows, ears, neck and hands, all with sliders, so
twenty people can look like twenty people. Clothes are in wear.py, hair in hair.py.

Head units: h(x, y, z) counts from the middle of the head at eye height, 1 unit = chin to crown.
"""
from people import *

FACE = dict(  # sliders, 1 is the neutral young adult
    jaw=1., jawy=0., chin=1., chinz=0., cheek=1., cheeky=0., long=.955, brow=1., nose=1., nosew=1., nosez=1., nosey=.008, bridge=1., hook=0., lip=1., lipw=1., smile=.010, fat=0., old=0., neck=1.,
    eye=1., au=29., al=25., tilt=5., crease=10., eyex=.131, bw=60., lash=1., socket=1., ear=1., browy=0., browt=1., brow_a=0., browl=1., mouthy=0., adam=0.)

class Folk(Person):
    def __init__(s, name, H=.262, face=None, sh=.165, hip=.090, legw=.112, armz=0., seed=None, **k):
        super().__init__(name, seed); s.H = H; s.F = {**FACE, **(face or {})}; s.sh, s.hipw, s.legw = sh, hip, legw; F = s.F
        s.hc = V(0, 1.438 + .47 * H, .012); B = s.bone; h = s.h
        B('root', None, [0, 0, 0]); B('hips', 'root', [0, .935, -.005]); B('spine', 'hips', [0, 1.03, -.004]); B('chest', 'spine', [0, 1.175, -.012]); B('neck', 'chest', [0, 1.385, -.028]); B('head', 'neck', [0, 1.462, -.010]); B('jaw', 'head', h(0, -.17, -.02))
        s.S = V(sh, 1.338, -.022); s.E = s.S + .258 * unit(V(.40, -.90, -.02)); s.W = s.E + .232 * unit(V(.30, -.93, .17)); s.Hj = V(hip, .905, -.004); s.K = V(lerp(hip, legw, .55), .492, .012); s.A = V(legw, .092, -.022)
        s.pair('fa', 'chest', s.S); s.pair('fb', 'fa', s.E); s.pair('fc', 'fb', s.W); s.pair('ba', 'hips', s.Hj); s.pair('bb', 'ba', s.K); s.pair('bc', 'bb', s.A)
        s.eR = .096 * F['eye']; s.ec = s.h(F['eyex'], 0, .305 - .096 * F['eye']); s.pair('eye', 'head', s.ec); s.pair('lid', 'head', s.ec); s.pair('brow', 'head', h(.135, .16, .27)); s.info.update(H=.33, hc=[float(q) for q in s.h(0, .03, -.03)])
        yaw = np.radians(9.); s.Re = np.stack([V(np.cos(yaw), 0, -np.sin(yaw)), V(0, 1, 0), V(np.sin(yaw), 0, np.cos(yaw))])  # rows: outward, up, forward
    def h(s, *a): return s.hc + s.H * np.array(a, float)
    def hp(s, P): q = (P - s.hc) / s.H; return np.c_[np.abs(q[:, 0]), q[:, 1:]]
    # -------------------------------------------------------- eyelid curves, angles on the eyeball in radians
    def lids(s, t):
        F = s.F; c = np.clip(np.abs(t), 0, 1); ti = np.radians(F['tilt']) * t; up = np.radians(F['au']) * (1 - c ** 2.3) ** .85 * (1 - .10 * t) + ti; lo = -np.radians(F['al']) * (1 - c ** 2.6) ** .85 * (1 + .16 * t) + ti; cr = up + np.radians(F['crease']) * (1 - .55 * c ** 2) * (c < 1.); return up, lo, cr
    def eyeq(s, P):
        q = (np.c_[np.abs(P[:, 0]), P[:, 1:]] - s.ec) @ s.Re.T; r = np.linalg.norm(q, axis=1) + 1e-9; return q, r, np.arctan2(q[:, 1], q[:, 2]), np.degrees(np.arcsin(np.clip(q[:, 0] / r, -1, 1))) / s.F['bw']
    def eyept(s, t, a, r):
        """A point on the eyeball sphere: t across (-1 inner corner, 1 outer corner), a lid angle, r radius in head units."""
        b = np.radians(np.asarray(t) * s.F['bw']); q = np.stack([np.sin(b), np.cos(b) * np.sin(a), np.cos(b) * np.cos(a)], -1) * np.reshape(np.asarray(r, float) * s.H, (-1, 1) if np.ndim(r) else ()); return q @ s.Re + s.ec
    # -------------------------------------------------------- the head as one function
    def head(s, tris=9000, res=.0017, tex=2.3, paint=None):
        F, H, h = s.F, s.H, s.h; B = s.hs = Sdf(g='head'); e = lambda c, r, k, R=None, op=1: B.ell(h(*c), np.array(r) * H, k * H, R, op=op); c = lambda a, b, ra, rb, k: B.cap(h(*a), h(*b), ra * H, rb * H, k * H); lg = F['long']; J = F['jaw']; my = F['mouthy']; ft = F['fat']
        e((0, .175, -.055), (.298, .335, .378), .02); e((0, .02, .065), (.270 + .02 * ft, .30, .268), .10); e((0, -.13 * lg, .050), (.262 + .035 * ft, .250, .246), .12); e((0, -.22 * lg, .110), (.200 + .03 * ft, .205, .222), .10)
        c((.196 * J, -.170 + F['jawy'], .010), (.058, -.396 * lg, .205), .062, .050, .10); e((0, -.402 * lg, .236 + F['chinz']), (.070 * F['chin'], .056, .058), .075); e((.158, -.128 + F['cheeky'], .186), (.098, .082 + .02 * ft, .100), .10)
        if F['cheek'] != 1: e((.165, -.105 + F['cheeky'], .198), (.088 * F['cheek'], .070, .098 * F['cheek']), .08)
        if ft > 0: e((0, -.40, .10), (.15 + .04 * ft, .075, .13), .10)
        c((.040, .092, .300 + .012 * (F['brow'] - 1)), (.200, .106, .214), .028 * F['brow'], .022 * F['brow'], .07); e((.142, .006, .352), np.array((.100, .064, .050)) * V(1, 1, F['socket']), .070, None, -1)
        # nose: bridge, tip, wings, nostrils
        nz, nw, ny, hk = F['nosez'], F['nosew'], F['nosey'], F['hook']; tip = V(0, -.128 + ny - .014 * hk, .326 + .058 * nz * F['nose'] - .006 * hk); br = V(0, .055, .302 + .012 * F['bridge']); mid = lerp(br, tip, .55) + V(0, 0, .008 * (F['bridge'] - 1) + .018 * hk)
        e((0, -.118 + ny, .296), np.array((.062 * nw, .046, .054)), .050); c(br, mid, .024 * nw ** .5, .027 * nw ** .5, .055); c(mid, tip + V(0, .004, -.010), .027 * nw ** .5, .031 * nw, .030); e(tip, np.array((.036 * nw, .030, .032)) * F['nose'] ** .4, .022); e((.0385 * nw, tip[1] - .014, tip[2] - .026), (.0210 * nw, .0210, .029), .016); e((.0190 * nw, tip[1] - .032, tip[2] - .012), (.0105 * nw, .0075, .0140), .009, rot(10, -22, 0), -1)
        # mouth: a soft muzzle, two lips with a cupid's bow, small dents at the corners
        lw, lp = .092 * F['lipw'], F['lip']; m0 = -.258 * lg + my; s.lw, s.m0 = lw, m0; zl = .344 + F['chinz'] * .5; e((0, m0 - .002, .262 + F['chinz'] * .5), (.128 * F['lipw'], .086, .072), .07); Lp = s.lipf = Sdf(g='head'); sm = F['smile']; zc = zl - .046 - .03 * (F['lipw'] - 1); s.zc = zc
        for D, kk in ((B, .012), (Lp, .008)):
            q = lambda a, b, ra, rb: D.cap(h(*a), h(*b), ra * H, rb * H, kk * H); q((0, m0 + .0160, zl + .005), (.024, m0 + .0205, zl + .002), .0095 * lp, .0120 * lp); q((.024, m0 + .0205, zl + .002), (.062 * F['lipw'], m0 + .0125 + sm * .5, zl - .018), .0120 * lp, .0090 * lp); q((.062 * F['lipw'], m0 + .0125 + sm * .5, zl - .018), (lw * .97, m0 + .002 + sm, zc), .0090 * lp, .0040); q((0, m0 - .0205, zl), (.034, m0 - .0190, zl - .004), .0165 * lp, .0155 * lp); q((.034, m0 - .0190, zl - .004), (.066 * F['lipw'], m0 - .0110 + sm * .5, zl - .021), .0155 * lp, .0100 * lp); q((.066 * F['lipw'], m0 - .0110 + sm * .5, zl - .021), (lw * .95, m0 - .001 + sm, zc), .0100 * lp, .0040)
        e((0, m0 - .062, zl + .010), (.060, .015, .018), .030, None, -1)
        if F['old']: o = F['old']; B.fold([h(.052, -.158, .372), h(.090, -.205, .345), h(.108, m0 - .01, .300)], .010 * o * H, .020 * H, op=-1); B.fold([h(.112, m0 - .035, .290), h(.108, m0 - .085, .262), h(.090, m0 - .12, .24)], .008 * o * H, .02 * H, op=-1); e((.130, -.085, .283), (.052, .020, .020), .03); B.fold([h(.07, -.066, .345), h(.125, -.098, .318), h(.185, -.080, .270)], .006 * o * H, .016 * H, op=-1)
        # ear
        a = F['ear']; R = rot(-12, -24, -5); E = V(.288, -.030, -.050); o = lambda x, y, z: E + (R @ V(x, y, z)) * a
        e(o(.012, .012, .0), np.array((.020, .098, .058)) * a, .018, R); e(o(.010, -.070, .010), np.array((.017, .038, .030)) * a, .018, R); e(o(.034, .022, .002), np.array((.016, .070, .036)) * a, .010, R, -1); e(o(.030, -.018, .014), np.array((.022, .032, .022)) * a, .010, R, -1); B.chain([h(*o(.022, .062, -.006)), h(*o(.026, .025, -.020)), h(*o(.022, -.025, -.016))], np.array([.008, .010, .007]) * a * H, .008 * H); e(o(.026, -.022, .034), np.array((.011, .018, .010)) * a, .010, R)
        # neck, with the two long muscles that meet at the collar bones
        n = F['neck']; B.chain([h(0, -.12, -.10), h(0, -.40, -.105), h(0, -.62, -.150)], np.array([.170, .158, .176]) * n * H, .09 * H, g='torso'); B.cap(h(.17, -.14, -.12), h(.045, -.63, .015), .034 * n * H, .030 * n * H, .05 * H, g='torso'); B.cap(h(0, -.62, -.16), h(.42, -.80, -.17), .14 * H, .09 * H, .12 * H, g='torso')
        if F['adam']: e((0, -.52, .055), (.026, .040, .030), .035)
        R_, th, gp = s.eR, .0115, .0050
        def face(P):
            Q = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = B(Q); near = np.nonzero(np.linalg.norm(Q - s.ec, axis=1) < (R_ + .075) * H)[0]
            if len(near):
                p = Q[near]; dn = d[near]; q, r, a, t = s.eyeq(p); up, lo, cr = s.lids(t); ball = r - (R_ + th) * H; dn = smin(dn, np.maximum(ball, -q[:, 2] - .02 * H), .030 * H); op = np.maximum(lo - a, a - cr) * r; op = np.where(np.abs(t) < 1, op, .02 * H + 0 * r); cut = np.minimum(np.maximum(op, -(q[:, 2] - .25 * R_ * H)), r - (R_ + gp) * H); d[near] = smax(dn, -cut, .0065 * H)
            x, y, z = Q[:, 0] / H, (Q[:, 1] - s.hc[1]) / H, (Q[:, 2] - s.hc[2]) / H; m = (z > .20) & (np.abs(y - m0) < .06) & (x < lw + .03)
            if m.any(): xm = x[m]; yl = m0 + sm * (xm / lw) ** 2 + .004 * np.exp(-(xm / .02) ** 2) * -1 + .0035 * np.sin(np.clip(xm / lw, 0, 1) * np.pi); s_ = np.maximum(np.maximum(np.abs(y[m] - yl) - .0040 * (1 - .55 * (xm / lw) ** 2), xm - lw * .97), .235 - z[m]) * H; d[m] = smax(d[m], -s_, .004 * H)
            return d
        face.sdf = B; s.face = face
        def wt(P):
            G = B.groups(P); W = s.weigh(P, G, B.gn, .02); p = s.hp(P); hd, j, nk = s.bi['head'], s.bi['jaw'], s.bi['neck']  # lower lip, chin and jaw line follow the jaw bone
            yl = m0 + sm * (p[:, 0] / lw) ** 2; low = smooth(.004, -.004, p[:, 1] - yl); fr = smooth(.10, .24, p[:, 2]) * smooth(lw * 1.9, lw * .9, p[:, 0]); far_ = smooth(-.17, -.33, p[:, 1] - .28 * np.clip(.2 - p[:, 2], 0, .3)) * smooth(-.08, .14, p[:, 2]) * smooth(-.62, -.44, p[:, 1]); k = np.maximum(low * fr, far_ * lerp(1., low, smooth(lw * 1.5, lw * 1., p[:, 0]))); t = W[:, hd].copy(); W[:, hd] = t * (1 - k); W[:, j] += t * k; return W
        P_ = s.solid('skin', face, h(-.42, -.74, -.52), h(.42, .56, .48), res, tris, wt, paint or s.face_paint, tex=lambda v: 1 + (tex - 1) * smooth(.02, .16, s.hp(v)[:, 2]) * smooth(-.50, -.40, s.hp(v)[:, 1])); s.eyes(); return P_
    def eyes(s):
        """Eyeball, a thin moving upper lid with its lash line, and the iris with its light."""
        H, R, F = s.H, s.eR, s.F; g = lambda nu, nv: np.array([t for i in range(nv - 1) for j in range(nu - 1) for t in ([i * nu + j, i * nu + j + 1, (i + 1) * nu + j], [i * nu + j + 1, (i + 1) * nu + j + 1, (i + 1) * nu + j])])
        def patch(mat, T, A, r, bone, paint, aux=None, **k):
            nv, nu = T.shape; v = s.eyept(T.ravel(), A.ravel(), np.ravel(r) if np.ndim(r) else np.full(T.size, r)); f = g(nu, nv); n = unitn(v - s.ec); c = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if c @ n[f[0, 0]] > 0 else f[:, ::-1]; a, b = (np.zeros(T.size), np.zeros(T.size)) if aux is None else aux; s.both(mat, (v, f, a, b), bone, paint, **k)
        t, a = np.meshgrid(np.linspace(-1.35, 1.35, 15), np.linspace(-1.05, 1.05, 13)); patch('eye', t, a, R, 'eye', s.sclera_paint, tex=1.)
        t, k = np.meshgrid(np.linspace(-1.04, 1.04, 17), np.r_[-.012, 0, .10, .3, .6, 1.]); up = s.lids(t)[0]; A = up + np.radians(75) * np.maximum(k, 0); r = np.where(k < 0, R * .995, R + .0036); patch('skin', t, A, r, 'lid', s.lid_paint, (k.ravel(), t.ravel()), tex=2.3)
        # lash line: a dark ledge along the lid that lifts and thins out past the outer corner
        L = F['lash']; t = np.r_[np.linspace(-1.0, .9, 13), 1.02, 1.10 + .10 * L]; up = s.lids(t)[0] + np.radians(1.0) + np.radians(9. * L) * smooth(.62, 1.22, t); C = s.eyept(t, up, np.linspace(R + .006, R + .013 + .010 * L, len(t))); w = np.interp(t, [-1, -.7, .2, .75, 1.0, 1.25], np.array([.0020, .0050, .0078, .0088, .0055, .0004]) * (.55 + .45 * L)) * H; out = unitn(C - s.ec); m = sweep2(C, [(-1., -.55), (.5, -.35), (1.2, .0), (.5, .45), (-1., .55)], len(C) * 2, lambda t_, C_: np.cross(unitn(np.gradient(C_, axis=0)), unitn(C_ - s.ec)) * -1, w=w, h=w * 1., smooth_=True); s.both('eye', m, 'lid', s.lash_paint, tex=.6)
        if F['lash'] > 1.05:  # two or three single lashes at the corner
            for t0, l in ((.70, .020), (.92, .027), (1.08, .024)): u0 = s.lids(np.array([t0]))[0]; a_, b_, c_ = s.eyept([t0], u0 + .02, R + .010)[0], s.eyept([t0 + .10], u0 + .10, R + .010 + l * .8)[0], s.eyept([t0 + .24], u0 + .30, R + .012 + l * 1.25)[0]; s.both('eye', sweep2([a_, b_, c_], circle(5), 5, (0, 0, 1), w=np.array([.0034, .0024, .0003]) * H, h=np.array([.0034, .0024, .0003]) * H), 'lid', s.lash_paint, tex=.4)
        rho = np.r_[0, .30, .55, .80, 1.]; ph = np.arange(29) / 28 * 2 * np.pi; k, p = np.meshgrid(rho, ph, indexing='ij'); ang = np.arcsin(.60) * k; d = np.stack([np.sin(ang) * np.cos(p), np.sin(ang) * np.sin(p), np.cos(ang)], -1).reshape(-1, 3); gz = np.radians(3.5); G = np.stack([V(np.cos(gz), 0, -np.sin(gz)), V(0, 1, 0), V(np.sin(gz), 0, np.cos(gz))]); v = s.ec + d @ G * ((R * 1.004 + .0035 * (1 - k.ravel() ** 2)) * H)[:, None]; n = d @ G; f = g(29, 5); c = np.cross(v[f[60, 1]] - v[f[60, 0]], v[f[60, 2]] - v[f[60, 0]]); f = f if c @ n[f[60, 0]] > 0 else f[:, ::-1]; x, y = (k * np.cos(p)).ravel(), (k * np.sin(p)).ravel()
        for sg in (1, -1): s.add('eye_iris', v * V(sg, 1, 1), f if sg > 0 else f[:, ::-1], 'eyeR' if sg > 0 else 'eyeL', None, n=n * V(sg, 1, 1), uv=np.c_[.5 + .49 * x * sg, .5 - .49 * y])
    def iris(s, tint='#4a8fa8', ring=None, dark=.16, S=256):
        """Grey-scale iris that takes its colour from the material tint, so eye colour is an option. ring: colour of a thin glowing ring."""
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; y = -y; r = np.hypot(x, y); a = np.arctan2(y, x); fib = noise3(np.stack([np.cos(a) * 5, np.sin(a) * 5, r * .7], -1).reshape(-1, 3), 2.4, 3).reshape(S, S); I = lerp(.36, 1.05, smooth(.55, -.85, y)) * (.84 + .34 * fib); I = I * lerp(1., dark * 1.4, smooth(.74, .95, r)); I = I * lerp(.62, 1., smooth(.36, .58, r)); pu = smooth(.39, .35, r); c = np.repeat(I[..., None], 3, 2); e = np.zeros((S, S, 3))
        if ring: q = np.exp(-((r - .50) / .052) ** 2) * (.75 + .5 * fib) * lerp(.55, 1., smooth(.6, -.4, y)); e += hexc(ring) * q[..., None] * .85; c = c * (1 - .7 * q)[..., None]
        c = c * (1 - pu)[..., None] + .012 * pu[..., None]; e = e * (1 - pu)[..., None]
        for X, Y, rx, ry, k in ((-.30, .36, .19, .17, 1.), (.34, -.40, .10, .08, .42)): q = smooth(1.12, .88, np.hypot((x - X) / rx, (y - Y) / ry)) * k; e = mix(e, V(1, 1, 1), q); c = mix(c, V(1, 1, 1), q)
        im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); s.mats['eye_iris'] = dict(tint=hexc(tint), rough=.12, pic=dict(color=im(c), emit=im(e)))
    # -------------------------------------------------------- paint
    def sclera_paint(s, P, N, a): q, r, an, t = s.eyeq(P); c = mix(V(.86, .845, .82), V(.70, .56, .52), smooth(.62, 1.15, np.abs(t)) * .8); up = s.lids(np.clip(t, -1, 1))[0]; return c * lerp(.50, 1., smooth(.02, .42, up - an))[:, None], np.zeros(len(P)), np.full(len(P), .22)
    def lash_paint(s, P, N, a): return np.tile(V(.030, .018, .020), (len(P), 1)), np.zeros(len(P)), np.full(len(P), .6)
    def lid_paint(s, P, N, a): c, h_, r, *_ = s.face_paint(P, N, a); k = a[:, 0]; return mix(c, c * V(.70, .52, .50), smooth(.10, .0, k) * .8 + .22 * s.F.get('shadow', 0) * smooth(.4, .1, k)), h_ * 0, r
    skinp = dict(blush=1., lips='#c46a62', lipk=.75, beard=0., freckles=0., age=0., paint=None)
    def face_paint(s, P, N, a):
        """Near-white skin with only its warm and cool places painted in: the tone itself is the material tint."""
        q = s.hp(P); x, y, z = q.T; K = {**Folk.skinp, **s.__dict__.get('skin', {})}; g = lambda c, r: np.exp(-(((x - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2)); F = s.F; lg = F['long']
        n1, n2 = noise3(P, 26., 3), noise3(P + 3, 90., 2); c = np.tile(V(.92, .90, .885), (len(P), 1)) * (1 + .07 * (n1 - .5) + .05 * (n2 - .5))[:, None]; warm = V(.96, .66, .60)
        c = mix(c, c * V(1.03, 1.02, .96), smooth(.10, .28, y) * smooth(0., .2, z)); b = K['blush']; c = mix(c, warm, np.clip(.62 * b * g((.165, -.120, .25), (.090, .066, .14)) + .50 * b * g((0, -.125, .39), (.060, .040, .060)) + .34 * g((.33, -.03, -.05), (.08, .13, .08)) + .22 * b * g((0, -.40, .28), (.07, .05, .1)) + .16 * g((.13, .0, .30), (.11, .07, .10)), 0, .8))
        c = c * (1 - .10 * smooth(-.36, -.52, y) - .06 * smooth(.16, .34, x) * smooth(.3, .0, z))[:, None]
        if K['beard']: bz = smooth(-.13, -.24, y + .28 * np.clip(.24 - z, 0, .3)) * smooth(-.50, -.42, y) * smooth(-.02, .10, z) * (1 - .8 * np.exp(-((x / .05) ** 2 + ((y + .33) / .025) ** 2))); c = c * mix(np.ones((len(P), 3)), V(.70, .73, .80), bz * K['beard'] * (.7 + .5 * n2))
        eq, r, an, t = s.eyeq(P); up, lo, cr = s.lids(np.clip(t, -1, 1)); ne = smooth(1.45, 1.12, r / (s.eR * s.H)) * smooth(1.28, .95, np.abs(t)) * (eq[:, 2] > 0); c = mix(c, c * V(.56, .38, .34), ne * np.exp(-((an - cr) / .035) ** 2) * .7); c = mix(c, c * V(.80, .56, .52), ne * np.exp(-((an - lo) / .050) ** 2) * .8); c = c * mix(np.ones((len(P), 3)), V(.86, .74, .74), ne * smooth(.5, .0, np.abs(an - cr - .20)) * .5)
        ld = s.lipf(np.c_[np.abs(P[:, 0]), P[:, 1:]]) / s.H; lk = smooth(.0075, .0005, ld) * smooth(.25, .30, z) * K['lipk']; up_ = smooth(-.002, .004, y - s.m0); lc = hexc(K['lips']) * V(1.55, 1.5, 1.5); c = mix(c, lc * lerp(1., .80, up_)[:, None] * (1 + .10 * (n2 - .5))[:, None], lk)
        sl = np.exp(-((y - s.m0 - F['smile'] * (x / s.lw) ** 2) / .0052) ** 2) * smooth(s.lw * 1.06, s.lw * .92, x) * (z > .2); c = mix(c, V(.20, .055, .055), sl * .92); c = mix(c, V(.16, .04, .045), smooth(.0, .012, -s.face(P + N * .004 * 0) / s.H - .010) * 0)
        nt = np.exp(-(((x - .0185 * F['nosew']) / .0085) ** 2 + ((y + .172 - F['nosey']) / .0075) ** 2)) * (z > .30); c = mix(c, V(.34, .13, .11), np.clip(nt * 1.2, 0, .85))
        if K['freckles']: fr = smooth(.70, .78, noise3(P + 9, 260., 1)) * smooth(.5, .62, noise3(P + 4, 60., 2)) * (g((.12, -.10, .30), (.12, .05, .12)) + g((0, -.10, .40), (.06, .05, .08))); c = mix(c, c * V(.72, .50, .38), np.clip(fr * K['freckles'], 0, .8))
        hm = (n2 - .5) * .00006 + (noise3(P, 420., 2) - .5) * .00008 * smooth(.0, .3, z)
        if K['age']: w = K['age']; ln = lambda y0, x1: np.exp(-((y - y0 - .010 * np.cos(x * 14)) / .0042) ** 2) * smooth(x1, x1 * .6, x) * (z > .15); l = (ln(.235, .17) + ln(.278, .15) + ln(.195, .10)) * .8 + ne * 0; cf = sum(np.exp(-((y - .01 - (x - .225) * k) / .0045) ** 2) * smooth(.222, .236, x) * smooth(.285, .262, x) for k in (-.55, .05, .6)); l = np.clip(l + cf, 0, 1); c = c * (1 - .16 * w * l)[:, None]; hm -= l * .0011 * w
        if K['paint']: c = K['paint'](s, P, q, c, n1)
        return c.clip(0, 1), hm, .56 - .10 * g((0, -.12, .42), (.05, .06, .06)) - .10 * lk - .06 * g((0, .22, .3), (.12, .1, .1))
    # -------------------------------------------------------- brows
    def brows(s, mat='hair', paint=None, node='body', uv=None):
        F = s.F; y0 = F['browy']; a = F['brow_a']; L = F['browl']; pts = [(.044, .112 - .030 * a, .33), (.090, .128 - .012 * a, .33), (.158, .146 + .012 * a, .30), (.226 * L ** .3, .116 + .012 * a, .22)]; C = np.array([s.h(x, y + y0, z) for x, y, z in pts]); C = catmull(C, 9); C = np.array([ray(s.face, p + V(0, 0, .10), V(0, 0, -1), .2, True) for p in C]); N = grad(s.face, C); C = C + N * .0012; w = np.interp(np.linspace(0, 1, 9), [0, .12, .45, .8, 1], np.array([.0100, .0175, .0165, .0095, .0012]) * F['browt']) * s.H
        m = sweep2(C, [(-1, -.5), (1, -.5), (.85, .25), (.0, .55), (-.85, .25)], 13, lambda t, C_: grad(s.face, C_), w=w, h=np.maximum(w * .62, .0008)); s.both(mat, m, 'brow', paint, node=node); return m
