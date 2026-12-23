"""The hero, the Ringbearer: short petrol travel jacket with ring fastenings, glider scarf, ring gauntlet on the right forearm and a pack built on a round bentwood hoop.
Two presets share one rig. python ringbearer.py OUT.glb  (env WHO=masc|fem, HAIR=style, PACK=0..2)"""
from wear import *
PETROL, CREAM, OAT, UMBER, CHEST, GOLD, MARI, CORAL = '#24566a', '#ead9b4', '#d9c49a', '#54483c', '#7a4526', '#dba544', '#e58e26', '#c4452e'
FACES = dict(fem=dict(jaw=.90, chin=.90, long=.93, lip=1.16, smile=.020, neck=.88, lash=1.12, browt=.85, brow=.8, brow_a=.15, tilt=6., nosew=.90, eye=1.07), masc=dict(jaw=.95, chin=1.0, long=.94, lip=1.02, smile=.021, cheek=1.06, neck=1.04, lash=.7, browt=1.2, brow=1.2, brow_a=.05, au=26., crease=6.5, tilt=5., eye=1.05, bridge=1.15))
HAIRCOL = '#5a3420'
def dress(K, pack=(0,)):
    K.packz = -.168 - .118 * (K.b['dp'] - 1)
    H = K.S; back = lambda P: P[:, 2] < -.02
    # ---- trousers with knee patches, tucked into the boots
    def knee(P, N): y, r, a = K.legt(P); return smooth(.074, .066, np.hypot((y - K.K[1] - .005) * .92, a * .062)) * (np.cos(a) > 0)
    def kneeline(P, N): y, r, a = K.legt(P); return line(np.hypot((y - K.K[1] - .005) * .92, a * .062) - .062, .0016) * (np.cos(a) > 0)
    def side(P, N): y, r, a = K.legt(P); return line((np.abs(a) - 1.75) * r, .0014) * (y < .95) * (P[:, 0] * np.sign(P[:, 0]) > .05)
    K.trousers(fabric(UMBER, vary=.12, dirt=.55, dirty=.35, trims=((knee, leather('#6d4a30', wear=.5), .0012), (kneeline, '#2f241c', -.0008), (side, '#33291f', -.0008))), r=(.086, .063, .044), y1=.96, y0=.335, tris=1200, keep=lambda c: .875 - c[:, 1])
    # ---- boots
    g = lambda P: P[:, 1]
    def cap_(P, N): x, y, z = K.footxy(P); return smooth(.078, .084, z - .012 * np.cos(x * 40)) * (y > .02)
    def capl(P, N): x, y, z = K.footxy(P); return line(z - .012 * np.cos(x * 40) - .078, .0016) * (y > .024)
    def sole_(P, N): return smooth(.0235, .0215, P[:, 1])
    def lace(P, N): x, y, z = K.footxy(P); return line(((y - z * .55 + .06) / .021 % 1 - .5) * .021, .0024) * smooth(.020, .016, np.abs(x)) * (z > .00) * (z < .075) * (y > .05)
    top = .375; K.boots(leather(CHEST, wear=.45, trims=((cap_, leather('#5c3019', wear=.5), .0012), (capl, '#3a1d10', -.0012), (sole_, leather('#3b2a20', .8, wear=.2)), (lambda P, N: smooth(top - .0555, top - .0515, P[:, 1]), fleece('#efe2c4')))), top=top, r=.066, cuff=.010, cuffh=.050, tris=2100)
    for sg in (1, -1):  # ankle strap with a ring
        c = K.A + V(0, .028, 0); C = [c + V(np.sin(a) * .056, .010 * np.cos(a), np.cos(a) * .058) for a in np.linspace(0, 2 * np.pi, 13)[:-1]]; Q = onto(K.bootm, np.array(C) * V(1, 1, 1), .0025); Q = Q * V(sg, 1, 1); D = unitn(Q - (c * V(sg, 1, 1))) * V(1, 0, 1); K.band(Q[::sg], D[::sg], .010, .0028, 'bb' + 'LR'[sg > 0], leather('#4a2816'), 20); p = c + V(.030, .004, .0); p = onto(K.bootm, (c + V(.056, .004, .018))[None], .006)[0] * V(sg, 1, 1); K.ringclasp(p, unit(V(sg * .95, 0, .3)), .0135, .0030, wt='bb' + 'LR'[sg > 0], seg=16)
    # ---- oat tunic: seen in the opening and as a short skirt under the belt
    b = K.b; t0 = .815; fl = .020; tun = Mix(.02); tun.add(K.torso(.006, t0, 1.40, rows=((t0, b['hi'] + .050, .152 * b['dp'], -.006), (.90, b['hi'] + .040, .142 * b['dp'], -.006), (.995, lerp(b['hi'], b['wa'], .5) + .008, .108 * b['dp'] + b['belly'] * .8, .001)))); tun.also(K.pleats(.98, t0, 9, .012, 3.)); tun.also(K.gather(.965, .0030, 22, .022))
    def hem(P, N): return smooth(t0 + .0215, t0 + .0195, P[:, 1])
    def hemdot(P, N): a = np.arctan2(P[:, 0], P[:, 2]); u = (a * .155 / .024) % 1 - .5; v = (P[:, 1] - t0 - .0105) / .024; return line(np.hypot(u, v) * .024 - .0062, .0014)
    def cleft(P, N): return line(P[:, 0], .0014) * (P[:, 2] > 0) * (P[:, 1] > 1.10)
    def lacing(P, N): return line(np.abs(P[:, 0]) - .016 + .022 * np.abs(((P[:, 1] - 1.1) / .036) % 1 - .5) * 1.4, .0016) * (P[:, 2] > 0) * (P[:, 1] > 1.13) * (P[:, 1] < 1.33)
    K.garment(tun, fabric(OAT, vary=.09, trims=((hem, '#b5532e', .0006), (hemdot, '#f3dfae', .0005), (cleft, '#8d7446', -.0012), (lacing, '#7a4526', .0010))), (-.26, t0 - .02, -.22), (.26, 1.41, .22), 1250, w=lambda P: K.weigh(P, np.c_[np.where(P[:, 1] < .96, 9, 0), np.where(P[:, 1] < .96, 0, 9)], ['torso', 'skirt']), keep=lambda c: np.where(c[:, 1] > 1.06, np.where(c[:, 2] > .02, .085 - np.abs(c[:, 0]), -1), 1))
    # ---- belt with a ring buckle and two pouches
    C, D = K.skinline(1.008, 28, -.006, .0045); C = np.array([sum(np.roll(C, k_, 0) for k_ in (-1, 0, 1)) / 3])[0]; K.band(C, D, .0165, .0036, K.follow(), leather('#5a3219', wear=.5, trims=((lambda P, N: line(np.abs(P[:, 1] - 1.008 + .006 * np.cos(np.arctan2(P[:, 0], P[:, 2]))) - .0125, .0010), '#c79a58', .0004),)), 28); p, n = K.front(.0, 1.002, off=.006); K.ringclasp(p, n, .0235, .0046, wt='hips'); K.strap([p + V(-.004, 0, 0), p + V(.030, -.001, -.002), p + V(.055, -.004, -.006)], .0085, .0022, 'hips', leather('#4a2816'), 8, .0065); K.ringclasp(p + V(.002, 0, .003), n, .0045, .0024, wt='hips', seg=10)
    for x0, sz in ((-1.18, 1.), (-1.62, .86)):  # pouches on the side of the gauntlet hand
        i = int(np.argmin(np.abs(np.arctan2(C[:, 0], C[:, 2]) - x0))); c = C[i] + D[i] * .017 * sz + V(0, -.036 * sz, 0); R = np.stack([unit(np.cross(V(0, 1, 0), D[i])), V(0, 1, 0), D[i]], 1); q = Sdf(g='hips', mir=False, k=.008); q.box(c, np.array([.030, .034, .018]) * sz, .013 * sz, None, R); q.box(c + V(0, .014 * sz, 0) + D[i] * .003, np.array([.0325, .020, .020]) * sz, .010 * sz, .0015, R); K.garment(q, leather('#8a5530', wear=.55, trims=((lambda P, N, c=c, sz=sz: line(P[:, 1] - c[1] + .006 * sz, .0014), '#4a2816', -.0014),)), c - .055, c + .055, 260, .0030, 1.2); K.ball(c + D[i] * .024 * sz + V(0, -.001, 0), .0050 * sz, 'hips', brass(), n=8)
    # ---- the jacket
    y0 = 1.058; J = Mix(.030); J.add(K.torso(.016, y0, 1.412, rows=((y0, b['wa'] + .030, .115 * b['dp'] + b['belly'], b['belly'] * .6), (1.10, b['wa'] + .026, .113 * b['dp'] + b['belly'], b['belly'] * .6), (1.412, .080, .072, -.026)))); S = K.sleeve(.066, .0555, .0480, .90); J.add(S, 'arm'); wv = lambda y: np.interp(y, [y0, 1.10, 1.18, 1.30, 1.40], [.036, .024, .022, .040, .062]); J.cut(lambda P: np.maximum(np.abs(P[:, 0]) - wv(P[:, 1]), -P[:, 2]), .006); L = np.linalg.norm(K.E - K.S) + np.linalg.norm(K.W - K.E); J.also(K.elbow_folds(.0048, None, .031, .045)); J.also(K.elbow_folds(.0026, .085, .040, .05, 6.)); J.also(K.gather(y0 + .035, .0026, 18, .030)); J.also(lambda P: .0040 * np.exp(-((K.armt(P)[0] - L * .795) / .0055) ** 2) * (K.armt(P)[1] < .08))
    L1 = np.linalg.norm(K.E - K.S); L2 = L - L1; J.cut(lambda P: np.where((P[:, 0] < 0) & (P[:, 0] < -.15), L1 + .34 * L2 - K.armt(P)[0], .05), .003)
    yk = lambda P: P[:, 1] - 1.302 + .030 * np.cos(np.clip(P[:, 0] * 14, -3.1, 3.1)) * np.where(P[:, 2] < 0, 1., -.55)
    def yoke(P, N): t, r, a = K.armt(P); return smooth(-.001, .001, yk(P)) * smooth(.052, .048, np.where(r < .085, t, -1))
    def yline(P, N): t, r, a = K.armt(P); return np.maximum(line(yk(P), .0018) * (np.where(r < .085, t, -1) < .05), line(np.where(r < .085, t, -9) - .050, .0018) * (yk(P) > 0))
    def ysti(P, N): t, r, a = K.armt(P); u = P[:, 0] + P[:, 2]; return np.maximum(stitch(yk(P) - .006, u) * (np.where(r < .085, t, -1) < .044), 0)
    def edge(P, N): return smooth(.0085, .0070, np.abs(P[:, 0]) - wv(P[:, 1])) * (P[:, 2] > 0) * (P[:, 1] < 1.40)
    def hemj(P, N): return smooth(y0 + .0235, y0 + .0215, P[:, 1]) * (K.armt(P)[1] > .068)
    def cuff(P, N): t, r, a = K.armt(P); return smooth(L * .795, L * .80, t) * (r < .08)
    def quilt(P, N, a_): t, r, a = K.armt(P); z = fleece(CREAM)(P, N, a_); u, v = t / .024 + a * .055 / .024, t / .024 - a * .055 / .024; q = np.minimum(np.abs(u % 1 - .5), np.abs(v % 1 - .5)); c = C_(CREAM) * lerp(.80, 1.03, smooth(0., .22, q))[:, None]; return c, smooth(0, .30, q) * .0016, np.full(len(P), .88)
    def gold_(P, N): t, r, a = K.armt(P); return line(t - L * .797, .0016) * (r < .08)
    K.garment(J, fabric(PETROL, vary=.13, fade=.16, warm='#2f6a70', trims=((hemj, '#17394a', .0008), (yoke, fabric(CREAM, vary=.08), .0010), (yline, '#b8782e', .0010), (ysti, '#b8782e', .0006), (edge, '#b8782e', .0012), (cuff, quilt), (gold_, '#b8782e', .0012))), (-.48, .84, -.20), (.48, 1.43, .20), 3000, keep=lambda c: np.where((np.abs(c[:, 0]) < .058) & (c[:, 1] > 1.395), -1, 1)); K.jk = J = K.layers[-1]
    for i, y in enumerate((1.10, 1.165, 1.232)):  # ring fastenings: a leather tab on each side of a brass ring
        w = wv(y); (a, na), (b_, nb) = K.front(-w - .012, y, J, .0035), K.front(w + .012, y, J, .0035); c = (a + b_) / 2 + V(0, 0, .010); K.ringclasp(c, V(0, .06, 1), .0150, .0033, wt='chest')
        for q in (a, b_): sg = np.sign(q[0]); K.strap([c + V(sg * .0120, 0, .002), q + V(0, 0, .004), q + V(sg * .020, 0, -.002)], .0072, .0020, 'chest', leather('#8a5530', wear=.5), 6, 0, lay=False, f=J); K.ball(q + V(sg * .014, 0, .002), .0036, 'chest', brass(), n=7)
    # ---- scarf: two soft loops and a ring clasp, tails on their own bones
    def loop(y, r, th, z, tilt, ph, dz=1.): a = np.linspace(0, 2 * np.pi, 15); return [V(np.sin(q + ph) * r, y + tilt * np.cos(q + ph), z + np.cos(q + ph) * r * dz) for q in a], th
    Sc = Sdf(g='sc', mir=False, k=.010); nk = K.F['neck'] * .5 + .5
    for (pts, th) in (loop(1.402, .092 * nk, .027, -.012, -.022, 0, 1.02), loop(1.430, .078 * nk, .025, -.020, -.020, .5, 1.02)): Sc.chain(pts, [th * (1 + .08 * np.sin(i * 2.1)) for i in range(len(pts))], .014)
    def sfold(P): a = np.arctan2(P[:, 0], P[:, 2] + .012); n = noise3(P, 10., 2) - .5; return .0030 * np.sin((P[:, 1] * 1. + .012 * np.sin(a * 2 + 1) + n * .022) / .0265 * 2 * np.pi)
    M = Mix(); M.add(Sc, 'chest'); M.also(sfold); mc = mix(C_(MARI), C_(CORAL), .0)
    def scarfp(P, N, a): n1 = noise3(P, 22., 3); g_ = sfold(P) / .0042; c = mix(np.tile(C_(MARI), (len(P), 1)), np.tile(C_(CORAL), (len(P), 1)), smooth(.35, 1.1, .5 - .5 * g_ + .25 * (n1 - .5)) * .55) * (1 + .16 * (n1 - .5))[:, None]; return c.clip(0, 1), (noise3(P, 300., 2) - .5) * .0004, np.full(len(P), .82)
    def sw(v): t = smooth(1.395, 1.455, v[:, 1])[:, None] * .75; return K.one(len(v), 'chest') * (1 - t) + K.one(len(v), 'neck') * t
    K.garment(M, scarfp, (-.16, 1.33, -.17), (.16, 1.50, .15), 1900, .0034, 1.1, w=sw); K.scarff = K.layers[-1]
    p, n = K.front(.020, 1.394, M, .0085); K.ringclasp(p, unit(n * V(1, .3, 1)), .027, .0058, wt='chest', seg=22); K.scarfc = p
    for i, (sg, L_, w0, w1, bn) in enumerate(((-1, .62, .030, .045, ['scarf0', 'scarf1', 'scarf2']), (1, .46, .028, .041, ['scarf3', 'scarf4', 'scarf5']))):  # over the hoop and down both sides of the pack
        zp = K.packz; C = np.array([V(sg * .045, 1.418, -.100), V(sg * .098, 1.424, zp + .010), V(sg * .150, 1.372, zp - .052)] + [V(sg * (.178 + .010 * np.sin(t * 5 + i)), 1.33 - L_ * t, zp - .068 + .030 * smooth(.1, .9, t) - .014 * np.sin(t * 5)) for t in np.linspace(.12, 1, 4)])
        for j, q in enumerate(bn): K.bone(q, 'chest' if j == 0 else bn[j - 1], C[[2, 3, 5][j]])
        m = sweep2(C, [(-1, 0), (-.5, -1), (.5, -1), (1, 0), (.5, 1), (-.5, 1)], 19, lambda t_, Q: unitn(np.stack([0 * t_ + sg * .25, smooth(.40, .05, t_) * 2.2, -np.ones_like(t_)], 1)), w=[.6 * w0, w0, lerp(w0, w1, .5), w1, w1 * 1.05], h=[.012, .0070, .0055, .0050, .0045]); e = catmull(C, 60)[51]; tn = unit(C[-1] - C[-2])
        def tail(P, N, a, e=e, tn=tn, w1=w1):
            t = a[:, 0]; n1 = noise3(P, 20., 3); c = mix(np.tile(C_(MARI), (len(P), 1)), np.tile(C_(CORAL), (len(P), 1)), smooth(.35, .80, t + .12 * (n1 - .5))) * (1 + .14 * (n1 - .5))[:, None]; q = P - e; d = np.linalg.norm(q - np.outer(q @ V(0, 0, 1), V(0, 0, 1)), axis=1); k = smooth(w1 * .66, w1 * .60, d) * smooth(w1 * .36, w1 * .42, d); c = mix(c, C_('#f6e3b0'), k); c = mix(c, C_('#f6e3b0'), smooth(w1 * .20, w1 * .15, d)); st = np.maximum(line(t - .985, .006), line(t - .70, .004)); c = mix(c, C_('#f6e3b0'), st * .9); return c.clip(0, 1), (noise3(P, 300., 2) - .5) * .0004, np.full(len(P), .84)
        K.swept('cloth', m, lambda v, bn=bn: K.chainw(v, ['chest', *bn], [0, .02, .05, .05]), tail, tex=1.0)
        for j in range(5): q = C[-1] + V((j - 2) / 2 * w1 * .9, .004, 0); K.swept('cloth', sweep2([q, q + V(.001 * (j - 2), -.030 - .004 * (j % 2), -.002)], circle(5), 3, (0, 0, 1), w=[.0034, .0024], h=[.0034, .0024]), bn[-1], flat_(CORAL, .85), tex=.7)
    gauntlet(K); packs(K, pack)
def gauntlet(K):
    """On the person's right forearm (x < 0): leather bracer, brass rims, a plate on the back of the hand and three ring hoops. The hoops are parts of their own, so each takes the colour of the ring it holds."""
    m1 = V(-1, 1, 1); E, W = K.E * m1, K.W * m1; d = unit(W - E); L = np.linalg.norm(W - E); lm = K.b['limb'] ** .5; at = lambda t: E + d * L * t; B = Sdf(g='fb', mir=False, k=.01); B.cap(at(.24), at(.96), .0600 * lm, .0425 * lm, .01); f = Mix(.006); f.add(B, 'fbL'); tt = lambda P: ((P - E) @ d) / L
    f.cut(lambda P: (tt(P) - .24) * L, .003); f.cut(lambda P: (.985 - tt(P)) * L, .003)
    out = unit(np.cross(d, V(0, 0, 1))); out = out * (1 if out[0] < 0 else -1); fr = np.cross(out, d); ang = lambda P: np.arctan2((P - E) @ fr, (P - E) @ out)
    seam = lambda P, N: line((np.abs(ang(P)) - 2.55) * .05, .0016); rib = lambda P, N: np.maximum.reduce([line((tt(P) - q) * L, .0022) for q in (.335, .465, .565, .695, .795, .925)])
    K.garment(f, leather('#6b3d22', .50, wear=.45, trims=((seam, '#2c180d', -.0016), (rib, '#3a2010', -.0014), (lambda P, N: stitch((np.abs(ang(P)) - 2.55) * .05 + .006, tt(P) * L), '#d9b070', .0006))), np.minimum(E, W) - .08, np.maximum(E, W) + .08, 700, .0036, 1.25)
    for t, r in ((.245, .0610), (.975, .0432)): K.swept('cloth', torus(at(t), d, r * lm, .0042, 24, 6), 'fbL', brass(), tex=1.1)
    for i, t in enumerate((.40, .63, .86)):
        R = lerp(.0600, .0425, (t - .24) / .72) * lm + .0075; c = at(t); K.mats[f'ring{i}'] = dict(tint=C_('#e2b050'), rough=.26, metal=.9, pic={}); m = torus(c, d, R, .0064, 26, 8); v, f_, a, b = m; K.add(f'ring{i}', v, f_, K.one(len(v), 'fbL'), None, node=f'ring{i}', uv=np.c_[a, b])
        for q in np.arange(4) / 4 * 2 * np.pi + .4: o = out * np.cos(q) + fr * np.sin(q); K.swept('cloth', sweep2([c + o * (R - .010) - d * .010, c + o * (R + .0062) - d * .0075, c + o * (R + .0085), c + o * (R + .0062) + d * .0075, c + o * (R - .010) + d * .010], [(-1, -1), (1, -1), (1, 1), (-1, 1)], 6, np.cross(d, o), w=.0024, h=.0045), 'fbL', brass('#b9812f', .42), tex=.8)
    p = lambda a, b, c: K.hq(a, b, c) * m1; n = K.hf[2] * m1; q = Sdf(g='fc', mir=False, k=.006); q.slab(p(.018, .0, -.030), p(.056, .0, -.033), .021, .026, n, .30); q.slab(p(-.004, 0, -.026), p(.02, 0, -.030), .014, .020, n, .35); K.garment(q, leather('#7a4526', wear=.5, trims=((lambda P, N: line(np.linalg.norm(P - p(.046, 0, -.038), axis=1) - .0155, .0016), '#d9b070', .0006),)), np.minimum(p(-.03, -.05, -.05), p(.1, .05, -.01)) - .01, np.maximum(p(-.03, -.05, -.05), p(.1, .05, -.01)) + .01, 240, .0026, 1.3); K.swept('cloth', torus(p(.046, 0, -.0405), n, .0105, .0024, 16, 7), 'fcL', brass(), tex=1.2)
def packs(K, keep):
    """The pack grows with you: a hoop of bent ash with a round bag, then bedroll and side pouches, then a second hoop, a bottom roll and a lantern."""
    b = K.b; c = V(0, 1.215, -.168 - .118 * (b['dp'] - 1)); W_ = '#a9713b'; Z = V(0, 0, 1)
    # shoulder straps belong to the body
    for sg in (1, -1): K.strap([V(sg * .100, 1.335, -.13), V(sg * .100, 1.392, -.03), V(sg * .112, 1.32, .08), V(sg * .120, 1.21, .12), V(sg * .138, 1.13, .075), V(sg * .140, 1.095, .0), V(sg * .115, 1.09, -.12)], .0150, .0034, K.near, leather('#7a4a2a', wear=.5, trims=((lambda P, N: 0 * P[:, 0], '#000000'),)), 26, .0030, f=lambda P: np.minimum(K.jk(P), 9)); q, n = K.front(sg * .118, 1.262, K.jk, .010); K.ringclasp(q, n, .0135, .0028, wt=K.near, seg=16)
    for p in K.parts[-4:]: p['f'] = p['f'][K.scarff(p['v'][p['f']].mean(1)) > .0035]  # what runs under the scarf stays under it
    def at(node): K._node = node
    def frame_(node, c, R, r, wd=.0): v = torus(c, Z, R, r, 32, 7); K.swept('cloth', v, 'chest', wood(W_, .5), node=node, tex=1.); [K.swept('cloth', torus(c + V(np.sin(a), np.cos(a), 0) * R, V(np.cos(a), -np.sin(a), 0), r * 1.35, r * .42, 12, 6, flat=2.6), 'chest', leather('#5a3219'), node=node, tex=.9) for a in np.radians([45, 135, 225, 315])]
    if 0 in keep:
        N0 = 'pack_0'; frame_(N0, c + V(0, 0, .010), .200, .0088); B = Sdf(g='chest', mir=False, k=.02); B.slab(c + V(0, -.012, -.030), c + V(0, -.020, -.028), .152, .152, Z, .44, .01); B.ell(c + V(0, -.070, -.050), [.118, .070, .052], .03); f = Mix(.01); f.add(B, 'chest'); F = Sdf(g='chest', mir=False, k=.01); F.slab(c + V(0, .030, -.034), c + V(0, .034, -.034), .150, .150, Z, .50, .01); lim = lambda P: smax(F(P), -(P[:, 1] - c[1] + .028 - .055 * (P[:, 0] / .14) ** 2 * 1.), .010); f.add(lim, 'chest', .0015); f.also(lambda P: .004 * np.sin((P[:, 1] + .02 * noise3(P, 9., 2)) / .034 * 6.28) * smooth(c[1] - .04, c[1] - .10, P[:, 1])); fe = lambda P: P[:, 1] - c[1] + .028 - .055 * (P[:, 0] / .14) ** 2
        K.garment(f, fabric('#8c7a4e', vary=.13, weave=1.3, warm='#a08a52', trims=((lambda P, N: smooth(-.001, .001, fe(P)) * smooth(-.02, -.04, P[:, 2] - c[2]), leather('#8a5530', wear=.55)), (lambda P, N: line(fe(P) - .004, .0018) * (P[:, 2] < c[2] - .03), '#4a2816', .0006), (lambda P, N: stitch(fe(P) - .011, P[:, 0]) * (P[:, 2] < c[2] - .03), '#e8cf98', .0006))), c - V(.19, .20, .13), c + V(.19, .20, .06), 1050, .0044, .95, N0)
        for sg in (1, -1): K.strap([c + V(sg * .055, .150, -.050), c + V(sg * .055, .060, -.12), c + V(sg * .055, -.030, -.12), c + V(sg * .055, -.085, -.11)], .0090, .0026, 'chest', leather('#5a3219', wear=.5), 14, .0025, node=N0, f=f); q = onto(f, (c + V(sg * .055, -.052, -.12))[None], .006)[0]; K.ringclasp(q, -Z, .0125, .0027, wt='chest', node=N0, seg=16)
        q = onto(f, (c + V(0, .045, -.13))[None], .002)[0]; K.swept('cloth', torus(q, -Z, .030, .0045, 24, 8), 'chest', brass(), node=N0); K.swept('cloth', torus(q, -Z, .016, .0030, 18, 8), 'chest', brass('#b9812f'), node=N0)
    if 1 in keep:
        N1 = 'pack_1'; r_ = c + V(0, .188, -.030); f = Sdf(g='chest', mir=False, k=.01); f.cap(r_ - V(.175, 0, 0), r_ + V(.175, 0, 0), .052, .052); g = Mix(); g.add(f, 'chest'); g.cut(lambda P: np.abs(P[:, 0]) * -1 + .178, .008); sp = lambda P: np.arctan2(P[:, 1] - r_[1], P[:, 2] - r_[2]); rr = lambda P: np.hypot(P[:, 1] - r_[1], P[:, 2] - r_[2]); g.also(lambda P: -.0035 * np.exp(-((np.abs(P[:, 0]) - .095) / .010) ** 2) + .0022 * np.sin(P[:, 0] * 60 + 3 * noise3(P, 12., 2)))
        K.garment(g, fabric('#a8452f', vary=.14, warm='#c26a3a', trims=((lambda P, N: line(((rr(P) / .013 - sp(P) / 6.283) % 1 - .5) * .013, .0022) * (np.abs(N[:, 0]) > .7), '#5a2418', -.001), (lambda P, N: smooth(.010, .008, np.abs(np.abs(P[:, 0]) - .145)), '#e9d3a0', .0004))), r_ - V(.20, .08, .08), r_ + V(.20, .08, .08), 620, .0044, .9, N1)
        for sg in (1, -1): K.swept('cloth', torus(r_ + V(sg * .095, 0, 0), V(1, 0, 0), .0525, .0036, 20, 6, flat=2.4), 'chest', leather('#5a3219'), node=N1); q = Sdf(g='chest', mir=False, k=.01); pc = c + V(sg * .178, -.055, -.018); q.box(pc, [.036, .058, .040], .020); q.box(pc + V(0, .028, 0), [.0385, .034, .0425], .016, .0015); K.garment(q, leather('#7a4a2a', wear=.55, trims=((lambda P, N, pc=pc: line(P[:, 1] - pc[1] + .006, .0016), '#3a2010', -.0014),)), pc - .085, pc + .085, 300, .0040, .9, N1); K.swept('cloth', torus(pc + V(sg * .039, .002, 0), V(sg, 0, 0), .0105, .0024, 14, 6), 'chest', brass(), node=N1)
    if 2 in keep:
        N2 = 'pack_2'; frame_(N2, c + V(0, .010, -.105), .235, .0088); [K.swept('cloth', sweep2([c + V(np.sin(a) * .200, np.cos(a) * .200, .010), c + V(np.sin(a) * .235, .010 + np.cos(a) * .235, -.105)], circle(7), 5, (0, 1, .2), w=.0062, h=.0062), 'chest', wood(W_, .5), node=N2) for a in np.radians([60, 120, 240, 300])]
        r_ = c + V(0, -.222, -.045); f = Sdf(g='chest', mir=False, k=.01); f.cap(r_ - V(.150, 0, 0), r_ + V(.150, 0, 0), .046, .046); g = Mix(); g.add(f, 'chest'); g.cut(lambda P: -np.abs(P[:, 0]) + .152, .008); g.also(lambda P: .0022 * np.sin(P[:, 0] * 70 + 3 * noise3(P, 12., 2))); K.garment(g, fabric('#4d6a58', vary=.14, warm='#6a7f55'), r_ - V(.18, .07, .07), r_ + V(.18, .07, .07), 420, .0046, .8, N2); [K.swept('cloth', torus(r_ + V(sg * .08, 0, 0), V(1, 0, 0), .0465, .0034, 18, 6, flat=2.4), 'chest', leather('#5a3219'), node=N2) for sg in (1, -1)]
        lantern(K, c + V(-.215, -.060, -.105), 'chest', N2)
def lantern(K, p, wt, node, s_=1.):
    """Small brass lamp that hangs from p."""
    L = lambda y: p + V(0, y, 0) * s_; K.swept('cloth', torus(L(-.018), V(1, 0, .3), .017 * s_, .0024 * s_, 16, 6), wt, brass(), node=node); K.swept('cloth', lathe(L(0), (0, 1, 0), [(.0005, -.036), (.012, -.037), (.034, -.050), (.036, -.056), (.030, -.058), (.030, -.060), (0.0005, -.060)][::-1] if False else [(r * s_, y * s_) for r, y in ((.0005, -.126), (.034, -.126), (.036, -.120), (.030, -.114), (.0005, -.114))], 12), wt, brass(), node=node); K.swept('cloth', lathe(L(0), (0, 1, 0), [(r * s_, y * s_) for r, y in ((.0005, -.060), (.030, -.060), (.038, -.055), (.014, -.038), (.0005, -.034))], 12), wt, brass(), node=node); K.swept('cloth', lathe(L(0), (0, 1, 0), [(r * s_, y * s_) for r, y in ((.022, -.114), (.027, -.100), (.027, -.074), (.022, -.060))], 12), wt, flat_('#ffd890', .25, 0, '#e89a3c'), node=node)
    for a in np.arange(4) / 4 * 2 * np.pi + .4: o = V(np.sin(a), 0, np.cos(a)) * .030 * s_; K.swept('cloth', sweep2([L(-.115) + o, L(-.058) + o], circle(5), 3, (0, 0, 1), w=.0022 * s_, h=.0022 * s_), wt, brass('#b9812f'), node=node, tex=.7)
def hero(who='masc', hair=None, pack=(0,), hairnodes=None, tris=1.):
    K = Wear('hero', H=.274, build='medium' if who == 'masc' else 'woman', body=dict(sh=.160, ch=.144, wa=.120, limb=.97) if who == 'masc' else dict(sh=.150, limb=.92), face=FACES[who]); K.skin = dict(blush=1.25, freckles=.9); K.head(tris=3600, res=float(os.environ.get('HR', .00135))); K.iris('#3c86a4', ring='#ffc24a'); hc = C_(HAIRCOL); K.mats['brow'] = dict(tint=hc * .62, rough=.75, metal=0., pic={}); K.brows('brow'); [p.update(uv=np.zeros((len(p['v']), 2))) for p in K.parts if p['mat'] == 'brow']
    K.hands(tris=1700, slim=.94 if who == 'fem' else 1.); dress(K, pack); K.tint_hair(HAIRCOL); hair = hair or dict(masc='tousled', fem='bob')[who]
    for st in ([hair] if hairnodes is None else hairnodes): K.hair(st, 'hair_' + st, tris=4300)
    K.mats['skin'] = dict(size=1024, tint=hexc('#e6b48c'), bake=dict(shade=(.74, .52, .48))); K.mats['eye'] = dict(size=512); return K
if __name__ == '__main__':
    from quick import quick
    K = hero(os.environ.get('WHO', 'masc'), os.environ.get('HAIR'), tuple(int(c) for c in os.environ.get('PACK', '0'))); K.census(); K.build(); d = os.path.dirname(sys.argv[1]); K.write(sys.argv[1]); json.dump({**K.info, 'pose': K.pose}, open(sys.argv[1] + '.json', 'w'))
    import pickle; pickle.dump((K.prims, K.mats, K.bones, K.info, K.pose), open(d + '/K.pkl', 'wb'))
    if os.environ.get('V'): quick(K, d + '/q.png', os.environ['V'], int(os.environ.get('Z', 560))); K.say('quick')
