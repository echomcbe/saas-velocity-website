"""The skull of Vastaryn, once for the head alone and for the whole body: shield, brow that becomes the horns, four eyes, velvet with nap. All in head units, so it fits any size."""
import myth_form_kit as mf
from myth_form_kit import *
mf.VELV, mf.DEEP, mf.SOFT = X('#40346c'), X('#271e50'), X('#7466a8'); EDGE = X('#b9add8')
def skull(K):
    global OUT, MID, HR
    e, c = K._e, K._c
    e('head', (0, .030, -.05), (.112, .130, .22), .08); e('head', (0, -.055, .08), (.088, .105, .13), .06)      # the narrow skull behind the shield
    # the shield: rows from the keel to the edge, V-shaped above so that the brow climbs into the horns, flat below
    ts = np.linspace(0, 1, 19); wd = PI([0, .22, .45, .68, .86, 1.], [.168, .172, .146, .100, .052, .016])(ts); y0 = lerp(.120, -.275, ts); ris = .135 * (1 - ts) ** 1.7; z0 = .218 + .105 * ts - .018 * (2 * ts - 1) ** 2; OUT = np.stack([wd, y0 + ris, z0 - .42 * wd - .9 * wd ** 2], 1); MID = np.stack([0 * ts, y0, z0], 1)
    for i in range(19): m_ = (MID[i] + OUT[i]) / 2 + V(0, -.12 * ris[i], .012 * (wd[i] / .17)); c('head', MID[i], m_, .026, .025, .022); c('head', m_, OUT[i], .025, .017, .022)
    OE = catmull(OUT, 60)
    for i in range(59): c('head', OE[i], OE[i + 1], .0175, .0175, .016)      # one clean edge all round
    # the brow that is the horn
    HR = catmull(np.array([(.0, .128, .222), (.085, .172, .188), (.166, .262, .108), (.212, .372, -.030), (.252, .520, -.180), (.290, .700, -.290)]), 26); HW = np.interp(np.linspace(0, 1, 26), [0, .3, .56, .68, .80, 1], [.018, .032, .046, .036, .012, .006])
    for i in range(25): c('head', HR[i], HR[i + 1], HW[i], HW[i + 1], .030)
    c('head', (0, .135, .226), (0, -.10, .258), .0085, .0075, .014); c('head', (0, -.10, .258), (0, -.285, .318), .0075, .006, .014)      # the keel
    e('jaw', (0, -.150, .165), (.050, .060, .085), .02)
def gaze(K):
    K.nz = .33; K.mz = (.1, .3); K.eyeout = .010; K.nos = []
    plans.EYES['near'] = [(-1., -.10), (-.66, .30), (-.12, .50), (.42, .43), (.98, .12), (.60, -.26), (.05, -.42), (-.58, -.36)]; plans.EYES['tear'] = [(-1., -.03), (-.60, .27), (-.10, .40), (.45, .33), (1.04, .10), (.52, -.20), (-.02, -.31), (-.60, -.22)]
    K.look('near', at=(.084, -.004, .235), look=(.34, .02, .94), size=.075, tilt=13, lid=.008, slit=0, top='#ff9a3a', low='#ffe9b0'); K.look('tear', at=(.139, .128, .165), look=(.52, .06, .85), size=.034, tilt=32, lid=.005, slit=9, top='#ff9a3a', low='#ffe9b0')
    def eye(x, y, shape, **k):
        far = k.get('slit') == 9; cx, cy = .04, .02; c_, m = hero._ep(x, y, shape, top='#a84410' if not far else '#d88a3a', low='#f4b04a' if not far else '#ffdc90', pupil='#120a2a', lash='#241a52', slit=0, iris=(cx, cy, .80), glow=.40 if not far else .7, spark=0, edge=.05); c_, m = pupil(alive(c_, m, x, y, iris=(cx, cy, .80), pupil=None, edge=.05), x, y, (cx, cy), (.20, .37) if not far else (.055, .10), '#120a2a')
        if not far:      # in the near eye one sees the land behind the other opening
            u, v = (x - cx) / .155, (y - cy) / .30; r = np.hypot(u, v); hl = -.12 + .16 * np.sin(u * 2.6 + .6); land = np.where((v > hl)[..., None], ramp(['#ffd9a0', '#7fb4ea'], np.clip((v - hl) * 1.1, 0, 1).ravel()).reshape(v.shape + (3,)), ramp(['#7fb86a', '#2f6a44'], np.clip((hl - v) * 1.2, 0, 1).ravel()).reshape(v.shape + (3,))); k_ = (smooth(1., .72, r) * .80)[..., None]; c_ = np.concatenate([c_[..., :3] * (1 - k_) + land * k_, c_[..., 3:]], -1); m = m * (1 - k_) + land * k_ * .40
        return c_, m
    hero._ep = hero.eye_paint; hero.eye_paint = eye; K.freeze()
def horns(K, grow=1.):
    K.pal('horn', ['#41346e', '#6f60a4', '#b7abd8', '#f0ebfb'], rough=.55)
    pts = [(.200, .342, .010), (.226, .420, -.075), (.257, .540, -.190), (.292, .710, -.292), (.330, .950, -.345), (.318, 1.210, -.27), (.235, 1.430, -.08), (.125, 1.540, .14)]; b0 = V(*pts[3]); K.horn([p if i < 4 else tuple(b0 + (V(*p) - b0) * grow) for i, p in enumerate(pts)], [.020, .050, .066, .076, .084, .070, .040, .002], 'horn', ridge=0, flat=.55, seg=20, n=70)
def velvet_nap(K):
    K.nap_ = getattr(K, 'nap_', 1.)      # how many times larger than the head study the strokes are
    OT = KD(catmull(OUT + V(.010, 0, .014), 200)); HT = KD(HR); T_ = K.nap_; body = getattr(K, 'body_', False); WY = lambda y: np.interp(-y, -OUT[:, 1], OUT[:, 0])
    def nap(A, N, q, P, c, g):
        aq = np.c_[np.abs(q[:, 0]), q[:, 1:]]; ax = aq[:, 0]; d = OT.query(aq)[0]; zf = np.interp(-q[:, 1], -MID[:, 1], MID[:, 2]) - .42 * ax - .9 * ax ** 2; sh = smooth(-.050, -.022, q[:, 2] - zf) * smooth(.012, -.004, ax - WY(q[:, 1])) * smooth(-.33, -.30, q[:, 1]) * smooth(.34, .17, q[:, 1])
        fl = np.where(sh[:, None] > .5, V(.25, -.95, .15), V(.10, -.42, -.90)); fl = fl - N * np.einsum('ij,ij->i', fl, N)[:, None]; fl /= np.linalg.norm(fl, axis=1, keepdims=True) + 1e-6; fl = fl * np.where(P[:, :1] < 0, V(-1, 1, 1), V(1, 1, 1)) if 0 else fl
        al = np.einsum('ij,ij->i', P, fl)[:, None] * fl; st = lerp(26., 46., sh)[:, None]; s1 = noise3((P - al) * 120 / T_ + al * st / T_, 1., 3) - .5; ov = noise3(P, 1.8 / T_, 3) - .5
        c = c * (1 + (.50 + .40 * sh) * s1 + .18 * ov)[:, None]; eg = smooth(.15, 1.05, np.abs(N[:, 0])) ** 1.5 * (1 - sh); c = mix(c, EDGE, eg * .36 * (1 + 1.2 * s1)); c = mix(c, mf.SOFT, smooth(.3, 1., N[:, 1]) * .22 * (1 - sh)); c = mix(c, X('#54468a'), sh * .45 * smooth(-.30, .10, q[:, 1]))
        c = mix(c, X('#2c2154'), np.exp(-((ax - .088) / .070) ** 2 - ((q[:, 1] - .015) / .060) ** 2) * sh * .50); kl = np.exp(-(ax / .0065) ** 2) * sh; c = mix(c, EDGE, kl * .55); sm = smooth(.0100, .0030, d); c = mix(c, X('#efe8ff'), sm * .80 * (q[:, 1] < .25)); g = g + X('#cfc0ff') * (sm * .34 * (q[:, 1] < .25))[:, None]      # a seam of pale light along the edge
        bk_ = smooth(-.08, -.22, q[:, 2]) * (0. if body else 1.) * smooth(.35, .8, N[:, 1] - .55 * N[:, 2]) * smooth(.40, .62, noise3(P, 2.2 / T_, 3)); cel = cracks(P, .026 * T_, 5, .3); dt = smooth(.80, .93, cel[2]) * (cel[1] > .60) * bk_; c = mix(c, X('#f4ecff'), dt); g = g + X('#e0d4ff') * dt[:, None] * .9      # dust of light, only there
        hd_, hi = HT.query(aq); c = mix(c, X('#6f60a4'), smooth(9, 17, hi) * smooth(.09, .06, hd_) * .75)
        lgt = (0. if body else 1.) * smooth(.0, -.7, N[:, 2]) * smooth(.12, -.30, q[:, 2]) * smooth(-1.1, -.2, q[:, 1]); c = mix(c, X('#c8a070'), lgt * .30); g = g + X('#ffc880') * (lgt * .07)[:, None]; return c, g      # the day of the other land on neck and cheek
    return nap
