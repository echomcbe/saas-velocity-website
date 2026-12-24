"""The skull of Vastaryn, once for the head alone and for the whole body: shield, brow that becomes the horns, four eyes, velvet with nap. All in head units, so it fits any size."""
import myth_form_kit as mf
from myth_form_kit import *
mf.VELV, mf.DEEP, mf.SOFT = X('#40346c'), X('#271e50'), X('#7466a8'); EDGE = X('#b9add8')
def skull(K):
    global OUT, MID, HR
    e, c = K._e, K._c
    e('head', (0, .045, -.06), (.098, .125, .21), .08); e('head', (0, -.050, .06), (.070, .100, .12), .05)      # the narrow skull behind the shield
    # the shield: rows from the keel to the edge, V-shaped above so that the brow climbs into the horns, flat below
    ts = np.linspace(0, 1, 37); wd = PI([0, .22, .45, .68, .86, 1.], [.168, .172, .146, .100, .052, .016])(ts); y0 = lerp(.120, -.275, ts); ris = .135 * (1 - ts) ** 1.7; z0 = .218 + .105 * ts - .018 * (2 * ts - 1) ** 2; OUT = np.stack([wd, y0 + ris, z0 - .42 * wd - .9 * wd ** 2], 1); MID = np.stack([0 * ts, y0, z0], 1)
    for i in range(37):      # real planes: the keel stands up, a still hollow beside it, then the edge of the cheek, then the drop to the free rim
        fl = 1 - 1.15 * np.exp(-((y0[i] + .40 * ris[i] - .012) / .050) ** 2); kz = .020 * smooth(1.05, .7, ts[i]); a_ = lerp(MID[i], OUT[i], .42) + V(0, -.12 * ris[i], -.017 * fl * wd[i] / .17); p_ = lerp(MID[i], OUT[i], .76) + V(0, -.05 * ris[i], .021 * fl * wd[i] / .17)
        c('head', MID[i] + V(0, 0, .3 * kz), a_, .022, .022, .012); c('head', a_, p_, .022, .020, .010); c('head', p_, OUT[i], .020, .012, .008)
    OE = catmull(OUT, 60)
    for i in range(59): c('head', OE[i], OE[i + 1], .0120, .0120, .010)      # one clean free edge all round
    # the brow that is the horn
    g_ = getattr(K, 'grow_', 1.); up = [(.0, .126, .224), (.080, .166, .190), (.156, .256, .108), (.204, .372, -.030), (.246, .530, -.175), (.292, .720, -.290)]; b0 = V(.292, .720, -.290); up += [tuple(b0 + (V(*p) - b0) * g_) for p in ((.330, .960, -.345), (.318, 1.210, -.27), (.235, 1.430, -.08), (.125, 1.540, .14))]      # brow and horn are ONE body from the keel to the point
    HR = catmull(np.array(up), 80); HW = np.interp(np.linspace(0, 1, 80), [0, .10, .20, .36, .62, .82, 1.], [.018, .029, .035, .040, .037, .024, .0055])
    for i in range(79): c('head', HR[i], HR[i + 1], HW[i], HW[i + 1], float(np.interp(i, [10, 46], [.030, .003])))
    for i in range(36): c('head', MID[i] + V(0, .010 if i == 0 else 0, .020 + .010 * np.sin(np.pi * ts[i])), MID[i + 1] + V(0, 0, .020 + .010 * np.sin(np.pi * ts[i + 1])) - V(0, 0, .016 if i == 35 else 0), .0085, .0085, .010)      # the raised keel
    s_ = MID[28]; K.b.cut('head', K.h(.030, s_[1], s_[2] + .012), np.array([.0034, .022, .013]) * K.H, .004 * K.H, rot(-14, 0))      # narrow slits to breathe
    e('jaw', (0, -.150, .165), (.050, .060, .085), .02)
def gaze(K):
    K.nz = .33; K.mz = (.1, .3); K.eyeout = .010 * K.H; K.nos = []
    plans.EYES['near'] = [(-1.04, -.13), (-.60, .075), (-.10, .125), (.45, .085), (1.06, -.13), (.55, -.30), (.05, -.36), (-.55, -.31)]; plans.EYES['tear'] = [(-1., -.02), (-.55, .19), (0, .25), (.55, .19), (1., .02), (.52, -.17), (0, -.22), (-.55, -.17)]
    K._c('head', (.018, .052, .236), (.128, .054, .184), .0135, .0110, .022)      # the heavy lid: one still straight ridge
    K.look('near', at=(.076, -.004, .230), look=(.26, .02, .96), size=.056, tilt=2, lid=0, slit=0, top='#ff9a3a', low='#ffe9b0'); K.look('tear', at=(.126, .112, .178), look=(.42, .04, .90), size=.027, tilt=0, lid=.007, slit=9, top='#3a62b0', low='#bfe0ff')
    def eye(x, y, shape, **k):
        far = k.get('slit') == 9; cx, cy = .02, -.11; c_, m = hero._ep(x, y, shape, top='#6a2408' if not far else '#2f58a8', low='#e8982c' if not far else '#b8dcff', pupil='#120a2a', lash='#1c1440', slit=0, iris=(cx, cy, .80), glow=.38 if not far else .75, spark=0, edge=.05); X_, Y_ = x - cx, y - cy; rr = np.hypot(X_, Y_); an = np.arctan2(Y_, X_)
        fb = noise3(np.stack([np.cos(an) * 5, np.sin(an) * 5, rr * 1.6], -1).reshape(-1, 3), 1., 3).reshape(rr.shape); c_[..., :3] *= (.62 + .76 * fb)[..., None]; c_[..., :3] = c_[..., :3] * (1 - .62 * smooth(.42, .85, rr))[..., None]; col = X('#120a2a')
        ux = [q_[0] for q_ in shape[:5]]; uy = [q_[1] for q_ in shape[:5]]; lid_ = smooth(.035, .075, np.interp(x, ux, uy) - y)      # nothing in the eye lies over the lid
        def put(k_, colr, em):
            nonlocal c_, m; k_ = (k_ * lid_)[..., None]; c_ = np.concatenate([c_[..., :3] * (1 - k_) + colr * k_, c_[..., 3:]], -1); m = m * (1 - k_) + colr * k_ * em
        lo_ = sorted([tuple(q_) for q_ in shape[4:]] + [tuple(shape[0])]); lid_ = lid_ * smooth(.02, .05, y - np.interp(x, [q_[0] for q_ in lo_], [q_[1] for q_ in lo_])); c_[..., :3] = c_[..., :3] + (X('#ffd070') * .30) * (smooth(.70, .34, rr) * lid_ * (not far))[..., None]
        if far: put(smooth(1.15, .85, rr / .075), col, 0.)
        else:      # he is where the other opening is: its land lies in his pupil
            pr = np.hypot(X_ / .36, Y_ / .36); put(smooth(1.10, .96, pr), col, 0.); u, v = X_ / .325, Y_ / .32; sh = v.shape; h1 = .02 + .20 * np.sin(u * 2.3 + .8) + .10 * np.sin(u * 5.1); h2 = -.30 + .14 * np.sin(u * 3.1 + 2.); sky = ramp(['#ffe9b8', '#ffb98a', '#7fa6e8', '#3f66c0'], np.clip((v - h1) * 1.0, 0, 1).ravel()).reshape(sh + (3,)); land = mix(sky, X('#6f8fc0'), smooth(.03, -.03, v - h1)); land = mix(land, X('#4fa458'), smooth(.03, -.03, v - h2)); rv = smooth(.05, .0, np.abs(u - .16 * np.sin(v * 7)) - .10 * (-v - .25)); land = mix(land, X('#e6f8ff'), rv * smooth(-.34, -.40, v)); land = mix(land, X('#fff8e0'), smooth(.13, .09, np.hypot(u + .30, v - .46))); put(smooth(1.0, .90, np.hypot(u, v)), land, .62)
        gl = smooth(1.2, .75, np.hypot(x - cx + .30, y - cy - .09) / (.036 if not far else .045)); put(gl * .95, X('#ffffff'), .9); dk = smooth(.02, .20, y - np.interp(x, [q_[0] for q_ in shape[:5]], [q_[1] for q_ in shape[:5]]) + .20) if len(shape) >= 5 else 0 * x; c_[..., :3] *= (1 - .55 * dk)[..., None]; m = m * (1 - .55 * dk)[..., None]      # the heavy lid throws its shadow
        return c_, m
    hero._ep = hero.eye_paint; hero.eye_paint = eye; K.freeze()
def velvet_nap(K):
    K.nap_ = getattr(K, 'nap_', 1.)      # how many times larger than the head study the strokes are
    OT = KD(catmull(OUT + V(.010, 0, .014), 200)); HT = KD(HR); T_ = K.nap_; body = getattr(K, 'body_', False); WY = lambda y: np.interp(-y, -OUT[:, 1], OUT[:, 0])
    def nap(A, N, q, P, c, g):
        aq = np.c_[np.abs(q[:, 0]), q[:, 1:]]; ax = aq[:, 0]; d = OT.query(aq)[0]; zf = np.interp(-q[:, 1], -MID[:, 1], MID[:, 2]) - .42 * ax - .9 * ax ** 2; sh = smooth(-.050, -.022, q[:, 2] - zf) * smooth(.012, -.004, ax - WY(q[:, 1])) * smooth(-.33, -.30, q[:, 1]) * smooth(.34, .17, q[:, 1])
        fl = np.where(sh[:, None] > .5, V(.25, -.95, .15), V(.10, -.42, -.90)); fl = fl - N * np.einsum('ij,ij->i', fl, N)[:, None]; fl /= np.linalg.norm(fl, axis=1, keepdims=True) + 1e-6; fl = fl * np.where(P[:, :1] < 0, V(-1, 1, 1), V(1, 1, 1)) if 0 else fl
        al = np.einsum('ij,ij->i', P, fl)[:, None] * fl; st = lerp(26., 46., sh)[:, None]; s1 = noise3((P - al) * 120 / T_ + al * st / T_, 1., 3) - .5; ov = noise3(P, 1.8 / T_, 3) - .5
        c = c * (1 + (.50 + .40 * sh) * s1 + .18 * ov)[:, None]; eg = smooth(.15, 1.05, np.abs(N[:, 0])) ** 1.5 * (1 - sh); c = mix(c, EDGE, eg * .36 * (1 + 1.2 * s1)); c = mix(c, mf.SOFT, smooth(.3, 1., N[:, 1]) * .22 * (1 - sh)); c = mix(c, X('#54468a'), sh * .45 * smooth(-.30, .10, q[:, 1]))
        c = mix(c, X('#2c2154'), np.exp(-((ax - .088) / .070) ** 2 - ((q[:, 1] - .015) / .060) ** 2) * sh * .50); kl = np.exp(-(ax / .0065) ** 2) * sh; c = mix(c, EDGE, kl * .26); sm = smooth(.0068, .0020, d); c = mix(c, X('#cfc2ee'), sm * .42 * (q[:, 1] < .25)); g = g + X('#cfc0ff') * (sm * .07 * (q[:, 1] < .25))[:, None]      # a seam of pale light along the edge
        c = mix(c, X('#1c1440'), smooth(.012, .004, np.linalg.norm((aq - (MID[28] + V(.030, 0, .012))) / V(.40, 1.7, 1.4), axis=1)) * .85)
        bk_ = smooth(-.08, -.22, q[:, 2]) * (0. if body else 1.) * smooth(.35, .8, N[:, 1] - .55 * N[:, 2]) * smooth(.40, .62, noise3(P, 2.2 / T_, 3)); cel = cracks(P, .026 * T_, 5, .3); dt = smooth(.80, .93, cel[2]) * (cel[1] > .60) * bk_; c = mix(c, X('#f4ecff'), dt); g = g + X('#e0d4ff') * dt[:, None] * .9      # dust of light, only there
        hd_, hi = HT.query(aq); wr = ax / np.maximum(WY(q[:, 1]), .02); c = mix(c, mf.SOFT, np.exp(-((wr - .78) / .10) ** 2) * sh * .42); c = mix(c, X('#1f1746'), np.exp(-((wr - .42) / .15) ** 2) * sh * .30 * smooth(.10, .02, q[:, 1])); hf = smooth(.085, .055, hd_) * smooth(10, 40, hi); c = c * (1 - hf[:, None]) + (ramp(['#40346c', '#54468a', '#8779b8', '#cdc2e6', '#f4effc'], np.clip((hi - 16) / 62., 0, 1)) * (1 + .22 * s1)[:, None]) * hf[:, None]
        lgt = (0. if body else 1.) * smooth(.0, -.7, N[:, 2]) * smooth(.12, -.30, q[:, 2]) * smooth(-1.1, -.2, q[:, 1]); c = mix(c, X('#c8a070'), lgt * .30); g = g + X('#ffc880') * (lgt * .07)[:, None]; return c, g      # the day of the other land on neck and cheek
    return nap
