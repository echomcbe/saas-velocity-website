"""The skull of Vastaryn, once for the head alone and for the whole body: shield, brow that becomes the horns, four eyes, velvet with nap. All in head units, so it fits any size."""
import os
import myth_form_kit as mf
from myth_form_kit import *
mf.VELV, mf.DEEP, mf.SOFT = X('#40346c'), X('#271e50'), X('#7466a8'); EDGE = X('#b9add8')
NEAR = [(-1.04, -.13), (-.60, .125), (-.10, .195), (.45, .145), (1.06, -.13), (.55, -.30), (.05, -.36), (-.55, -.31)]; TEAR = [(-1., -.02), (-.55, .19), (0, .25), (.55, .19), (1., .02), (.52, -.17), (0, -.22), (-.55, -.17)]; GREY = os.environ.get('GREY')
EYE = [((.076, -.004), .056), ((.128, .108), .027)]      # near and far eye: middle (x, y) and half width
def zf(x, y): t = (.120 - y) / .395; return .218 + .105 * t - .018 * (2 * t - 1) ** 2 - .42 * x - .9 * x ** 2      # the plane of the face
def front(K, x, y):      # where the skin really lies there, seen from the front (the parts swell one another)
    x, y = np.atleast_1d(x), np.atleast_1d(y); return (K.drop(K.b.arrays(), K.h(0, 0, 0) + np.stack([x, y, zf(x, y)], 1) * K.H, V(0, 0, 1.)) - K.h(0, 0, 0))[:, 2] / K.H
def lids(K, bone, at, size, up_, lo_, r, folds, z0):
    """soft skin round an eye: the heavy upper lid, a fold above it, the thin lower lid and the bag under it. up_, lo_: the outline of the eye in its own units"""
    for pts, rows in ((up_, folds[0]), (lo_, folds[1])):
        for off, rr, zz, cutx in rows:
            u = np.linspace(-1.06 if abs(off) < .3 else -.62, 1.10, 13) * cutx; v = np.interp(u, [p[0] for p in pts], [p[1] for p in pts]) + off * (1 - .35 * (u / 1.1) ** 2); x = at[0] + u * size * .90; y = at[1] + v * size; z = z0(x, y) + zz; w = r * rr * np.sin(np.pi * np.clip((u / cutx + 1.25) / 2.5, 0, 1)) ** .6
            for i in range(12): K._c(bone, (x[i], y[i], z[i]), (x[i + 1], y[i + 1], z[i + 1]), w[i], w[i + 1], .006)
def skull(K):
    global OUT, MID, HR
    e, c, b, h, H = K._e, K._c, K.b, K.h, K.H
    e('head', (0, .060, .010), (.142, .135, .200), .07); e('head', (0, .040, -.120), (.105, .110, .120), .08); c('head', (0, -.200, .235), (0, -.060, .080), .052, .100, .05)      # the narrow skull behind the face
    ts = np.linspace(0, 1, 37); wd = PI([0, .22, .45, .68, .86, 1.], [.164, .164, .134, .088, .052, .032])(ts); y0 = lerp(.120, -.262, ts); ris = .135 * (1 - ts) ** 1.7; OUT = np.stack([wd, y0 + ris, zf(wd, y0)], 1); MID = np.stack([0 * ts, y0, zf(0 * ts, y0)], 1)
    for i in range(37):
        m_ = lerp(MID[i], OUT[i], .5) + V(0, -.12 * ris[i], .004); c('head', MID[i] - V(0, 0, .012), m_ - V(0, 0, .010), .024, .024, .03); c('head', m_ - V(0, 0, .010), OUT[i] - V(.008, 0, .010), .024, .018, .045)
    # bone and muscle under the skin
    N_ = [V(0, .115, .226), V(0, .020, .258), V(0, -.090, .290), V(0, -.180, .306)]
    for i, (r0, r1) in enumerate(((.024, .020), (.020, .017), (.017, .021))): c('head', N_[i], N_[i + 1], r0, r1, .034)      # the bridge of the nose, broad, no line
    c('head', (.108, -.060, .135), (.048, -.185, .215), .036, .028, .05)      # flesh between cheek and jaw: the face is no shell
    CB = [(.050, -.070, .246), (.094, -.052, .208), (.134, -.022, .158), (.146, .024, .104), (.128, .060, .050)]
    for i in range(4): c('head', CB[i], CB[i + 1], (.010, .017, .021, .019)[i], (.017, .021, .019, .016)[i], .030)      # cheekbone
    b.cut('head', h(.142, -.118, .186), V(.030, .060, .028) * H, .045 * H, rot(-20, 40))      # the hollow under it
    e('head', (.074, -.060, .062), (.056, .092, .086), .045); e('head', (.098, .125, -.010), (.050, .062, .090), .05); b.cut('head', h(.188, .070, .040), V(.030, .040, .046) * H, .040 * H, rot(0, 60))      # cheek muscle, temple muscle, the hollow of the temple
    # soft muzzle: two cushions, a nose pad, slits that breathe, and behind it the lower jaw
    e('head', (.022, -.212, .292), (.030, .056, .036), .020); e('head', (0, -.236, .312), (.026, .030, .020), .018); e('head', (.026, -.248, .270), (.022, .026, .034), .014)
    J_ = [V(.010, -.264, .250), V(.036, -.205, .190), V(.060, -.130, .110), V(.074, -.040, .030)]
    for i, (r0, r1) in enumerate(((.022, .024), (.024, .032), (.032, .040))): c('jaw' if i < 2 else 'head', J_[i], J_[i + 1], r0, r1, .008 if i < 2 else .03)
    e('jaw', (0, -.262, .252), (.026, .022, .026), .010)
    b.cut('head', h(.029, -.212, .334), V(.0040, .017, .012) * H, .006 * H, rot(-14, 0, -16)); c('head', (.040, -.188, .318), (.046, -.216, .308), .0075, .0065, .008); c('head', (.046, -.216, .308), (.038, -.236, .312), .0065, .004, .008)      # slits with a soft wing outside
    # the brow that is the horn: one body from the keel to the point, swollen where the skin grows up against it
    g_ = getattr(K, 'grow_', 1.); up = [(.0, .124, .218), (.074, .160, .186), (.150, .246, .108), (.200, .366, -.030), (.244, .530, -.175), (.292, .720, -.290)]; b0 = V(.292, .720, -.290); up += [tuple(b0 + (V(*p) - b0) * g_) for p in ((.330, .960, -.345), (.318, 1.210, -.27), (.235, 1.430, -.08), (.125, 1.540, .14))]
    HR = catmull(np.array(up), 80); HW = np.interp(np.linspace(0, 1, 80), [0, .10, .20, .28, .34, .62, .82, 1.], [.016, .028, .036, .041, .037, .035, .023, .0055])
    for i in range(79): c('head' if i < 24 else 'hornR', HR[i], HR[i + 1], HW[i], HW[i + 1], float(np.interp(i, [10, 46], [.034, .003])))
    # eyeballs that press out, folded skin round them; laid on the finished face
    Z_ = []
    for (x, y), s_ in EYE: gx, gy = np.meshgrid(np.linspace(-1.5, 1.5, 9) * s_ + x, np.linspace(-1.4, 1.4, 9) * s_ + y, indexing='ij'); zz = front(K, gx.ravel(), gy.ravel()); M = lambda a, b_: np.stack([a * 0 + 1, a, b_, a * a, a * b_, b_ * b_], 1); co = np.linalg.lstsq(M(gx.ravel() - x, gy.ravel() - y), zz, rcond=None)[0]; Z_.append(lambda a, b_, co=co, x=x, y=y, M=M: M(np.atleast_1d(a) - x, np.atleast_1d(b_) - y) @ co)
    K.z0_ = [float(z0(*q_)[0]) for (q_, _), z0 in zip(EYE, Z_)]
    for ((x, y), s_), z0 in zip(EYE, Z_): sl = -(z0(x + .01, y) - z0(x - .01, y))[0] / .02; e('head', (x, y - .10 * s_, z0(x, y)[0] - .44 * s_), V(1.04, .80, .60) * s_, .006, rot(0, np.degrees(np.arctan(sl))))
    lids(K, 'lidR', EYE[0][0], EYE[0][1], NEAR[:5], sorted(NEAR[4:] + NEAR[:1]), .0125, ([(.20, 1.05, .005, 1.), (.62, .80, .0005, 1.02)], [(-.17, .66, .004, .98), (-.56, .60, -.001, .88)]), Z_[0])
    bx = np.linspace(.026, .150, 12); by = np.interp(bx, [.026, .080, .150], [.052, .060, .050]); bz = Z_[0](bx, by) - .003; bw = .0165 * np.sin(np.pi * np.linspace(.16, .92, 12)) ** .5
    for i in range(11): c('head', (bx[i], by[i], bz[i]), (bx[i + 1], by[i + 1], bz[i + 1]), bw[i], bw[i + 1], .014)      # one calm level brow
    lids(K, 'head', EYE[1][0], EYE[1][1], TEAR[:5], sorted(TEAR[4:] + TEAR[:1]), .0070, ([(.26, 1.05, .003, 1.), (.95, .75, -.001, .90)], [(-.24, .75, .002, .96)]), Z_[1])
    # the still line of the mouth: laid on the skin, from the middle under the muzzle to a real corner
    global ML; th = np.radians(np.linspace(0, 138, 21)); yy = -.268 + .052 * smooth(np.radians(72), np.radians(138), th); d_ = np.stack([np.sin(th), 0 * th, np.cos(th)], 1); A = b.arrays(); ML = []
    for t_, y_, d in zip(th, yy, d_): ML.append((K.drop(A, h(0, y_, .252)[None] + d * .05 * H, d)[0] - h(0, 0, 0)) / H)
    ML = np.array(ML)
    for q_, d, t_ in zip(ML, d_, th): b.cut('head', h(*q_), V(.0095, .0050 + .0022 * (t_ > 2.1), .0100) * H, .0045 * H, rot(18, np.degrees(t_)))
    e_ = ML[-1]; b.cut('head', h(*(e_ + V(-.004, .004, -.002))), V(.012, .011, .012) * H, .008 * H); c('head', tuple(e_ + V(.002, .022, .010)), tuple(e_ + V(.000, .006, -.016)), .009, .008, .010); c('head', tuple(e_ + V(.000, .006, -.016)), tuple(e_ + V(-.008, -.014, -.012)), .008, .004, .010)
def bones(K):
    """a horn and a lid of its own on either side, so that left and right need not be the same"""
    K.pair('horn', 'head', K.h(.196, .356, -.018)); K.pair('lid', 'head', K.h(.076, .030, .200))
def relief(K):
    """the skin itself, in metres: folds round the eyes, fine creases on the muzzle, nap that lies in directions, grooves of growth on the horns"""
    HL = catmull(HR, 700); T = KD(HL); H = K.H; sz = getattr(K, 'nap_', 1.)
    def fn(q, N, P):
        aq = np.c_[np.abs(q[:, 0]), q[:, 1:]]; d, i = T.query(aq); s = i / 699.; n1 = noise3(P * 9 / sz, 1., 3) - .5; r = 0 * d; face = smooth(-.02, .06, q[:, 2]) * smooth(.34, .24, q[:, 1]) * smooth(-.36, -.30, q[:, 1])
        for ((x, y), z_), a_ in zip(EYE, (1., .55)):
            m = np.hypot((aq[:, 0] - x) / z_, (q[:, 1] - y) / (z_ * .62)); an = np.arctan2(q[:, 1] - y, aq[:, 0] - x); w = smooth(1.35, 1.7, m) * smooth(2.7, 1.8, m) * smooth(-.25, .75, np.cos(an)) * face; r -= a_ * .0020 * w * smooth(.55, .95, np.sin((m + .45 * n1) * 15.)) * smooth(.35, .6, noise3(P * 5 / sz + 3, 1., 2))
        mz = smooth(-.12, -.19, q[:, 1]) * face; r -= .0007 * mz * smooth(.60, .92, noise3(P * V(60, 26, 60) / sz, 1., 2) + .15); r += .0030 * face * (noise3(P * 6 / sz + 8, 1., 2) - .5)      # nothing alive is quite even
        hn = smooth(.24, .34, s + .05 * n1) * smooth(.075, .055, d); g = np.abs(((s * 34 + .55 * n1) % 1.) - .5); r = r * (1 - hn) + hn * smooth(1., .60, s) * (-.0050 * np.exp(-(g / .13) ** 2) + .0020 * np.cos(g * 2 * np.pi))
        st = noise3(P * V(34, 90, 34) / sz, 1., 3) - .5; r += .0022 * st * (1 - hn); return r * H
    return fn
def gaze(K):
    K.nz = .33; K.mz = (.1, .3); K.eyeout = .003 * K.H; K.nos = []
    plans.EYES['near'] = NEAR; plans.EYES['tear'] = TEAR; (xa, sa), (xb, sb) = EYE; nd = lambda x: tuple(unit(V(.42 + 1.8 * x, .02, 1.)))
    K.look('near', at=(xa[0], xa[1], K.z0_[0]), look=nd(xa[0]), size=sa, tilt=0, lid=0, slit=0, top='#ff9a3a', low='#ffe9b0'); K.look('tear', at=(xb[0], xb[1], K.z0_[1]), look=nd(xb[0]), size=sb, tilt=0, lid=0, slit=9, top='#3a62b0', low='#bfe0ff')
    def eye(x, y, shape, **k):
        far = k.get('slit') == 9; cx, cy = .02, -.08; c_, m = hero._ep(x, y, shape, top='#3c1206' if not far else '#2f58a8', low='#c87a1e' if not far else '#b8dcff', pupil='#120a2a', lash='#1c1238', slit=0, iris=(cx, cy, .80), glow=.14 if not far else .45, spark=0, edge=.035); X_, Y_ = x - cx, y - cy; rr = np.hypot(X_, Y_); an = np.arctan2(Y_, X_)
        fb = noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, rr * 1.6], -1).reshape(-1, 3), 1., 3).reshape(rr.shape); c_[..., :3] *= ((.62 if far else .40) + .76 * fb)[..., None]; c_[..., :3] = c_[..., :3] * (1 - .80 * smooth(.40, .74, rr))[..., None]; col = X('#120a2a')
        ux = [q_[0] for q_ in shape[:5]]; uy = [q_[1] for q_ in shape[:5]]; lid_ = smooth(.035, .075, np.interp(x, ux, uy) - y)      # nothing in the eye lies over the lid
        def put(k_, colr, em):
            nonlocal c_, m; k_ = (k_ * lid_)[..., None]; c_ = np.concatenate([c_[..., :3] * (1 - k_) + colr * k_, c_[..., 3:]], -1); m = m * (1 - k_) + colr * k_ * em
        lo_ = sorted([tuple(q_) for q_ in shape[4:]] + [tuple(shape[0])]); lid_ = lid_ * smooth(.02, .05, y - np.interp(x, [q_[0] for q_ in lo_], [q_[1] for q_ in lo_])); c_[..., :3] = c_[..., :3] + (X('#ffd070') * .16) * (smooth(.62, .34, rr) * lid_ * (not far))[..., None]
        if far: put(smooth(1.15, .85, rr / .075), col, 0.)
        else:      # he is where the other opening is: its land lies in his pupil
            pr = np.hypot(X_ / .33, Y_ / .33); put(smooth(1.10, .96, pr), col, 0.); u, v = X_ / .295, Y_ / .295; sh = v.shape; h1 = .02 + .20 * np.sin(u * 2.3 + .8) + .10 * np.sin(u * 5.1); h2 = -.30 + .14 * np.sin(u * 3.1 + 2.); sky = ramp(['#ffe9b8', '#ffb98a', '#7fa6e8', '#3f66c0'], np.clip((v - h1) * 1.0, 0, 1).ravel()).reshape(sh + (3,)); land = mix(sky, X('#6f8fc0'), smooth(.03, -.03, v - h1)); land = mix(land, X('#4fa458'), smooth(.03, -.03, v - h2)); rv = smooth(.05, .0, np.abs(u - .16 * np.sin(v * 7)) - .10 * (-v - .25)); land = mix(land, X('#e6f8ff'), rv * smooth(-.34, -.40, v)); land = mix(land, X('#fff8e0'), smooth(.13, .09, np.hypot(u + .30, v - .46))); put(smooth(1.0, .90, np.hypot(u, v)), land, .62)
        gl = smooth(1.2, .75, np.hypot(x - cx + .30, y - cy - .09) / (.036 if not far else .045)); put(gl * .95, X('#ffffff'), .9); dk = smooth(.02, .20, y - np.interp(x, [q_[0] for q_ in shape[:5]], [q_[1] for q_ in shape[:5]]) + .20) if len(shape) >= 5 else 0 * x; c_[..., :3] *= (1 - .55 * dk)[..., None]; m = m * (1 - .55 * dk)[..., None]      # the heavy lid throws its shadow
        if GREY: k_ = c_[..., :3].mean(-1, keepdims=True); c_[..., :3] = k_ * .8; m = m.mean(-1, keepdims=True) * V(1, 1, 1) * .5
        return c_, m
    hero._ep = hero.eye_paint; hero.eye_paint = eye; K.freeze()
def velvet_nap(K):
    K.nap_ = getattr(K, 'nap_', 1.)      # how many times larger than the head study the strokes are
    T_ = K.nap_; body = getattr(K, 'body_', False)
    MT = KD(catmull(ML, 90)); HL = KD(catmull(HR, 700))
    def nap(A, N, q, P, c, g):
        aq = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, z = aq.T; face = smooth(-.03, .07, z) * smooth(.36, .24, y) * smooth(-.36, -.30, y); d, i = HL.query(aq); s = i / 699.
        n1, n2, n3 = noise3(P * V(38, 12, 38) / T_, 1., 3) - .5, noise3(P * 110 / T_, 1., 2) - .5, noise3(P * 2.2 / T_, 1., 3) - .5
        c = c * (1 + .55 * n1 + .30 * n2 + .35 * n3)[:, None]; eg = smooth(.25, 1.05, np.abs(N[:, 0])) ** 1.5; c = mix(c, EDGE, eg * (.30 - .16 * face) * (1 + 1.5 * n1)); c = mix(c, mf.SOFT, smooth(.3, 1., N[:, 1]) * .22)
        c = mix(c, X('#6a5a9c'), face * .38 * smooth(.02, -.16, y) * (1 + n3)); c = mix(c, X('#8a74ac'), face * .42 * smooth(-.16, -.235, y))      # paler and softer towards the muzzle
        c = mix(c, X('#2a2050'), face * .55 * np.exp(-((x - .112) / .035) ** 2 - ((y + .105) / .055) ** 2)); c = mix(c, X('#2a2050'), face * .45 * np.exp(-((x - .030) / .030) ** 2 - ((y - .045) / .060) ** 2))      # shade under the cheekbone and beside the bridge
        for ((ex, ey), es), k_ in zip(EYE, (1., .8)):      # thin bare skin round the eyes: dark, a little rosy, with a wet rim
            m = np.hypot((x - ex) / es, (y - ey) / (es * .60)); c = mix(c, X('#241a48'), face * k_ * .50 * smooth(1.9, 1.0, m)); c = mix(c, X('#8c5a88'), face * k_ * .22 * smooth(1.16, 1.0, m))
        c = mix(c, X('#170f30'), smooth(.0135, .0060, MT.query(aq)[0]) * .85); c = mix(c, X('#170f30'), smooth(1.25, .75, np.sqrt(((x - .029) / .007) ** 2 + ((y + .212) / .019) ** 2 + ((z - .328) / .020) ** 2)) * .8)
        hn = smooth(.23, .36, s + .22 * n1 + .05 * n3) * smooth(.080, .058, d); rg = np.abs(((s * 34) % 1.) - .5); hc = ramp(['#3a2f62', '#5a4c8c', '#9284be', '#d8cfec', '#f6f1fc'], np.clip((s - .22) / .76 + .10 * n3, 0, 1)) * (1 + .30 * n1 - .35 * np.exp(-(rg / .12) ** 2) * smooth(.95, .5, s))[:, None]; c = c * (1 - hn)[:, None] + hc * hn[:, None]      # the nap climbs the root in uneven tips
        lgt = (0. if body else 1.) * smooth(.0, -.7, N[:, 2]) * smooth(.12, -.30, q[:, 2]) * smooth(-1.1, -.2, q[:, 1]); c = mix(c, X('#c8a070'), lgt * .30); g = g + X('#ffc880') * (lgt * .07)[:, None]
        dt_ = smooth(.80, .93, cracks(P, .026 * T_, 5, .3)[2]) * smooth(-.08, -.22, z) * (0. if body else 1.) * smooth(.35, .8, N[:, 1] - .55 * N[:, 2]) * smooth(.44, .66, noise3(P, 2.2 / T_, 3)); c = mix(c, X('#f4ecff'), dt_); g = g + X('#e0d4ff') * dt_[:, None] * .9; return c, g
    return nap
