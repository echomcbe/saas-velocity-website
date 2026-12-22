"""Fire line. 1: smoky cub with a candle tail. 2: lanky hunter with a mohawk of fire. 3: winged lion-dragon. 4-5: crowned, four-winged. fire.py out.glb stage [tex]"""
from kit import *
out, st, tex = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1024
K = Kit(st + 20); up = lambda *a: float(np.interp(st, [1, 2, 3, 4, 5], a)); LG, G, L = up(.34, .74, .92, 1.04, 1.16), up(.195, .200, .285, .325, .370), up(.20, .37, .47, .52, .58); hz = -L
tl = up(.42, 1.05, 1.12, 1.28, 1.45); T = [V(0, LG + .08, hz - G * .72), V(0, LG + .02, hz - G * .72 - .28 * tl), V(0, LG - .10, hz - G * .72 - .60 * tl), V(0, LG - .06, hz - G * .72 - .92 * tl), V(0, LG + .16 * tl, hz - G * .72 - 1.14 * tl), V(0, LG + .46 * tl, hz - G * .72 - 1.18 * tl)]
K.quad(leg=LG, L=L, G=G, H=up(.98, .80, .94, 1.02, 1.12), N=up(.12, .82, .92, 1.05, 1.15), limb=up(.60, .62, .86, 1.0, 1.18), paw=up(.70, .74, .98, 1.12, 1.3), chest=1.22, tail=T, tr=np.array([.10, .078, .066, .060, .045]) * up(.8, .9, 1., 1.1, 1.2), waist=up(1.05, .80, .82, .80, .80), tuck=up(-.05, .24, .16, .18, .18), hump=up(0, .5, 1., 1.1, 1.2))
H, h, B = K.H, K.h, up(.62, .78, 1., 1.12, 1.25)
K.head(ml=up(.34, .74, .74, .80, .86), mw=up(.84, .76, .94, .97, 1.0), mh=up(1., 1.06, 1.16, 1.2, 1.24), cheek=up(1.08, 1., .92, .92, .94), brow=up(.8, 1., 1.25, 1.35, 1.45), chin=up(.9, .96, 1.06, 1.12, 1.18), smile=up(8, 6, 3, 2, 1), cran=(.265, .235, .285), nose=.92)
z1 = .20 + .30 * K.ml; K.b.ell('head', K.h(.062, -.098, z1 - .075), np.array([.066, .056, .078]) * K.H, .035 * K.H); K.b.cap('head', K.h(.105, .020, .285), K.h(.055, .000, z1 - .08), .022 * K.H, .016 * K.H, .03 * K.H)
K.eye(at=(.150, .012, .205), look=(.66, .04, .75), size=up(.136, .110, .100, .098, .098), upper=up(66, 45, 38, 36, 35), lower=up(60, 57, 52, 50, 48), tilt=up(3, 12, 22, 25, 27)); K.add_claws(up(.42, .8, .92, 1.1, 1.3)); z1 = .20 + .30 * K.ml
# ---- ears and a crown of swept horns
e_ = up(1.25, 1.30, .92, .9, .9); K.ear(h(.165, .165, -.04), h(.165 + .20 * e_, .165 + .30 * e_, -.10 - .10 * e_), .115 * H * e_, face=(.35, .1, 1))
hl = up(.22, .48, 1.05, 1.4, 1.8)
def horn(p, d, L_, w, curl, n=26): d = unit(d); P = [h(*p), h(*(V(*p) + d * L_ * .30 + V(0, -.02, 0) * L_)), h(*(V(*p) + d * L_ * .62 + V(*curl) * L_ * .16)), h(*(V(*p) + d * L_ * .98 + V(*curl) * L_ * .55))]; K.hard(P, np.array([1., .90, .60, .04]) * w * H, 1, 'head', n=n, seg=12, ridge=.035, rn=7)
if st > 1: horn((.085, .195, -.02), (.32, .62, -.95), .62 * hl, .054 * (.6 + .4 * hl), (.10, .85, .25), 30)
if st > 2: horn((.175, .110, -.12), (.62, .22, -.95), .42 * hl, .040 * (.6 + .4 * hl), (.1, .7, 0)); 
if st > 3: horn((.030, .215, .10), (.10, .85, -.40), .34 * hl, .030, (0, .6, .2), 16); horn((.215, .02, -.16), (.80, -.12, -.75), .36 * hl, .036, (.1, .6, .3), 18)
for z, L2 in (((.42, .040),) if st == 1 else ((.42, .075), (.27, .042)) if st < 4 else ((.42, .120), (.30, .070), (.18, .045))):
    zz = .16 + z * K.ml; y = K.my(h(0, 0, zz)[None])[0]; p, nn = K.on(V(0, y + .022 * H, h(0, 0, zz)[2]), V(1, 0, 0)); p = p - nn * .012 * H; K.hard([p + V(0, .010, 0) * H, p + nn * .010 * H - V(0, L2 * .45, 0) * H, p + nn * .003 * H - V(0, L2, .006) * H], np.array([.0165, .0135, .001]) * H * up(.7, .85, 1., 1.05, 1.1), 2, 'head', n=9, seg=10)
# ---- mane: long layered locks from cheek to chest, black at the root and burning gold at the tip
m = up(.42, .68, 1., 1.18, 1.38); nb, hc = K.nb, K.hc; AX = [V(0, LG + G * .15, L * .55), V(0, LG + G * .62, L * .92), lerp(nb, hc, .35), hc + V(0, -.10, -.10) * H]
if st > 2: K.ruff(AX, 1., ['chest', 'chest', 'neck', 'neck', 'head'], 6, int(up(5, 7, 9, 9, 10)), lambda t, a: (.30 + .10 * np.sin(a) + .07 * (a > 2.2)) * m * lerp(1.12, .80, t), .062 * m, flow=(0, -.12, -.75), lift=.62, droop=.42)
if st == 1:  # soot puff on the chest and a cowlick that has just caught light
    for x, y, L2 in ((0, .10, .13), (.05, .16, .11), (.045, .02, .10), (.10, .10, .09)): p, nn = K.on(V(x, LG + G * y, L * .6), V(x * 1.5, 0, 1)); K.lock(p, V(x * 1.2, -.8, .35), L2, .036, 'chest', nn, .1, mirror=x > 0)
    for x, L2 in ((0, .20), (.055, .15), (-.055, .13)): K.flame(K.top(h(x, .1, .06), V(0, 1, 0), .4), V(x * 3, 1, -.55), L2, .034, 'head', curl=(0, .1, .5), mirror=False, flat=.7)
if st == 2:  # a burning mohawk that runs to the tail
    RG = catmull([h(0, .12, .16), h(0, .10, -.14), nb + V(0, .05, -.06), V(0, LG + G * .5, L * .55), V(0, LG + G * .4, 0), V(0, LG + G * .4, hz), T[1], T[2]], 120); TT = np.gradient(RG, axis=0)
    for i in range(17):
        t = (i + .4) / 17; j_ = int(t * 119); dd = unit(TT[j_]); U_ = unit(np.cross(V(1, 0, 0), dd)); p = K.top(RG[j_], U_, .4); b_ = 'head' if t < .20 else 'neck' if t < .38 else 'chest' if t < .52 else 'spine' if t < .66 else 'hips' if t < .84 else 'tail0' if t < .93 else 'tail1'; L2 = (.17 + .17 * np.exp(-((t - .27) / .17) ** 2)) * (1 - .35 * t); K.flame(p - U_ * .02, U_ * .8 + dd * .75, L2 * 1.15, .036, b_, curl=(0, .3, -.25), mirror=False, flat=.5); K.lock(K.on(RG[j_], U_ + V(.5, 0, 0))[0], U_ * .6 + dd * .9 + V(.3, 0, 0), L2 * .85, .030, b_, unit(U_ + V(.5, 0, 0)), .05)
    for t, a in ((.3, 1.3), (.3, 1.9), (.3, 2.6), (.7, 1.1), (.7, 1.7), (.7, 2.3)): p, nn = K.on(lerp(nb, hc, t * .7), V(np.sin(a), np.cos(a), 0)); K.lock(p, nn * .5 + V(0, -.3, -.8), .19, .034, 'neck', nn, .3)
for x, y, z, L2, dy in ((.205, -.10, .05, .22, -.25), (.225, -.02, -.04, .24, .05), (.185, -.19, .06, .19, -.6), (.225, .06, -.10, .20, .3)): p, nn = K.on(h(0, y, z), V(1, 0, 0)); K.lock(p, V(.55, dy, -.85), L2 * m * H * 1.15, .042 * m * H, 'head', nn, .15)
for i, (x, L2) in enumerate(((0, .20), (.035, .16), (.07, .11))): p, nn = K.on(h(x, -.18, z1 - .16), V(0, -1, .1)); K.lock(p, V(x, -.9, -.45), L2 * m * H, .032 * m * H, 'jaw', nn, .1, mirror=x > 0)
for i in range(5 if st > 1 else 0): t = i / 4; p = K.top(h(0, .1, .10 - .30 * t), V(0, 1, -.1 - .6 * t), .4 * H); K.lock(p, V(0, .55, -.8), (.20 + .10 * t) * m * H, .046 * m * H, 'head', V(0, 1, -.2), .05, mirror=False); [K.lock(K.on(h(0, .04, .06 - .30 * t), V(xx, 1, -.2))[0], V(xx * .8, .5, -.8), (.17 + .09 * t) * m * H, .040 * m * H, 'head', unit(V(xx, 1, 0)), .08) for xx in (.45,)]
for j, (bn_, a, n_, L2) in enumerate((('fbR', V(G * .84, LG * .55, L * .78 - .08), V(.15, -.2, -1), .20), ('bbR', V(G * .82, LG * .30, hz - .14), V(.05, .1, -1), .15), ('baR', V(G * .70, LG * .66, hz - .10), V(.2, -.1, -1), .19))):
    for i in range(0 if st == 1 else 3): p, nn = K.on(a + V(0, .05 * (i - 1) * B, 0), n_); K.lock(p, n_ + V(0, -.5, 0), L2 * m * (1 - .15 * i), .036 * m, bn_, nn, .3)
# ---- tail: sleek, then a torch
te = catmull(T, 100); td = unit(T[5] - T[4])
if st > 1: K.ruff(list(te[62:99:9]), .6, ['tail3', 'tail4'], int(up(2, 2, 3, 4, 4)), 4, lambda t, a: .46 * m * lerp(.8, 1.1, t) * (.75 if st == 2 else 1), .060 * m, flow=tuple(unit(T[5] - T[3]) * 1.1), lift=.45, droop=-.12)
if st == 1: [K.flame(T[5] - td * .03, td + V(np.cos(i * 2.1), 0, np.sin(i * 2.1)) * (.0 if i == 0 else .20), .30 - .04 * i, .062 - .006 * i, 'tail4', curl=(0, .2, .1), mirror=False, flat=.9) for i in range(5)]
else:
    for i in range(8): a = i * 2.4; o_ = V(np.cos(a), 0, 0) + unit(np.cross(td, V(1, 0, 0))) * np.sin(a); K.flame(T[5] - td * .04, td + o_ * (.34 if i else 0), (.62 - .03 * i) * m, .066 * m, 'tail4', curl=tuple(-o_ * .35), mirror=False, flat=.55)
# ---- wings
ws = up(.26, .60, 1.22, 1.52, 1.95); wt = .45 + .5 * ws; so = V(G * .50, LG + G * 1.02, L * .50); el = so + V(.44, .50, -.20) * ws; wr = el + V(.36, .34, .30) * ws
for q, c in ((-1, 'L'), (1, 'R')): st > 2 and K.b.bone('wa' + c, 'chest', so * V(q, 1, 1)); st > 2 and K.b.bone('wb' + c, 'wa' + c, el * V(q, 1, 1)); st > 2 and K.b.bone('wc' + c, 'wb' + c, wr * V(q, 1, 1))
if st > 2:
    K.b.cap('waR', so - V(.05, .10, 0), el, .086 * wt, .048 * wt, .07); K.b.ell('wbR', el, [.056 * wt] * 3, .03); K.b.cap('wbR', el, wr, .047 * wt, .034 * wt, .03); K.b.ell('wcR', wr, [.044 * wt] * 3, .03)
    F = [[wr, wr + V(.62, .30, -.06) * ws, wr + V(1.30, .20, -.40) * ws], [wr, wr + V(.58, .12, -.40) * ws, wr + V(1.06, -.22, -.98) * ws], [wr, wr + V(.34, -.02, -.56) * ws, wr + V(.58, -.52, -1.28) * ws], [wr, wr + V(.06, -.12, -.58) * ws, wr + V(.08, -.72, -1.26) * ws], [el, el + V(-.04, -.24, -.46) * ws, el + V(-.06, -.72, -.94) * ws], [so + V(0, -.04, -.04), so + V(.02, -.10, -.34) * ws, so + V(.0, -.20, -.66) * ws]]
    K.sheet(F, ['wcR', 'wcR', 'wcR', 'wcR', 'wbR', 'chest'], .09, .24, 0, 26, 8)
    for q, b_ in zip(F[:5], ('wcR',) * 4 + ('wbR',)): K.hard(q, np.array([.032, .021, .005]) * wt, 5, b_, n=20, seg=8)
    K.hard([wr + V(0, .02, 0) * ws, wr + V(.0, .12, .06) * ws, wr + V(-.02, .16, .17) * ws], np.array([.034, .024, .003]) * wt, 1, 'wcR', n=12, seg=10)
    for i in range(6): t = .12 + i * .15; p, nn = K.on(lerp(so, el, t), V(0, .2, -1)); K.lock(p, V(.3, -.35, -1), .17 * ws * (1.1 - t * .5), .038 * wt, 'waR', nn, .3)
if st > 3:  # second, lower pair rides on the same wing bones
    k2 = .62; s2 = V(G * .62, LG + G * .80, -L * .05); w2 = s2 + V(.52, .16, -.34) * ws * k2; K.b.cap('waR', s2 - V(.05, .08, 0), w2, .070 * wt, .036 * wt, .06); F2 = [[w2, w2 + V(.62, .02, -.18) * ws * k2, w2 + V(1.25, -.22, -.62) * ws * k2], [w2, w2 + V(.46, -.10, -.46) * ws * k2, w2 + V(.80, -.50, -1.10) * ws * k2], [w2, w2 + V(.18, -.14, -.52) * ws * k2, w2 + V(.24, -.62, -1.20) * ws * k2], [s2 + V(0, -.04, -.04), s2 + V(.03, -.10, -.34) * ws * k2, s2 + V(.02, -.26, -.80) * ws * k2]]; K.sheet(F2, ['waR'] * 4, .09, .24, 0, 22, 7)
    for q in F2[:3]: K.hard(q, np.array([.030, .020, .004]) * wt, 5, 'waR', n=18, seg=8)
# ================= paint
NIGHT, INK, SLATE, CREAM, GOLD, EMB, ASHY = map(hexc, ('#34324a', '#15131f', '#625c78', '#eed9b8', '#f2a63a', '#ff5a0c', '#8c7f86')); MOKA, TAN = hexc('#5d586e'), hexc('#8b8396')  # soot and smoke
burn = up(0, .5, 1., 1., 1.); q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
def flow(p, n): z = p[:, 2]; leg_ = smooth(LG * .85, LG * .55, p[:, 1]); hd_ = (p - hc) / H; ih = smooth(-.3, -.15, hd_[:, 2]) * smooth(-.36, -.2, hd_[:, 1]); d = np.c_[np.sign(p[:, 0]) * .10, -.22 - 1.6 * leg_, -np.ones(len(p)) * (1 - .75 * leg_)]; return mix(d, np.c_[p[:, 0] * 2.2 / H, .15 + 0 * z, -np.ones(len(p))], ih)
def skin_paint(P, N):
    q = q_(P); hd_ = (q - hc) / H; n1, n2, n3 = noise3(P, 3.6, 3), noise3(P, 16., 3), noise3(P * V(1, 1, .5), 120., 2); ih = smooth(-.34, -.2, hd_[:, 2]) * smooth(-.40, -.26, hd_[:, 1]); mz = smooth(.24, .40, hd_[:, 2]) * ih
    size = lambda p: 1.12 * np.where(((p - hc) / H)[:, 2] > -.25, np.where(p[:, 1] > hc[1] - .32 * H, .030, .052), .052) * B * np.where(p[:, 1] < LG * .5, .75, 1.); fh, fid, fe = fur(K, P, N, size, flow, 1 - .80 * mz, .105)
    low = smooth(.15, .85, -N[:, 1]) * (P[:, 1] > LG * .62) * (1 - ih); c = mix(NIGHT, SLATE, np.clip(smooth(.2, -.6, N[:, 1]) * .55 + (n1 - .5) * .5, 0, 1)); c = mix(c, INK, smooth(.35, .95, N[:, 1]) * .65); c = mix(c, ASHY, low * .55); y_ = np.clip(1 - (P[:, 1] / (LG + G)), 0, 1); bt = np.clip(burn * 1.0 + (0 if st != 2 else (smooth(.10, .55, N[:, 1] * .5 + .30 - y_ * .2 + (n1 - .5) * 1.1 + .22 * (q[:, 2] < 0)) - .5)), 0, 1); pale = mix(mix(MOKA, TAN, smooth(.2, -.6, N[:, 1]) * .6 + (n1 - .5) * .4), CREAM, smooth(.2, .9, -N[:, 1] + .5 * N[:, 2] * (P[:, 1] < h(0, -.1, 0)[1])) * .85 * (1 - ih)); c = mix(pale, c, bt); c = c * (1 + (fid - .5) * .62 * (.55 + .45 * burn))[:, None]; c = mix(c, mix(np.tile(MOKA * .45, (len(P), 1)), np.tile(INK * .6, (len(P), 1)), bt), fe * .80); c = mix(c, SLATE * 1.25, smooth(.55, 1.0, fh / (.052 * B * .105 * 1.4)) * .38 * (1 - mz))
    # cream muzzle, chin, brow spots; gold line running from the eye
    mu = np.clip(smooth(-.045, -.125, hd_[:, 1] - .05 * smooth(.2, .42, hd_[:, 2])) * smooth(.08, .26, hd_[:, 2]) * ih, 0, 1); c = mix(c, mix(hexc('#a8743f'), CREAM, smooth(.2, .9, mu)) * (.72 + .5 * n2)[:, None], mu * .92); wh = np.zeros(len(P))
    for wy, wz in ((-.085, .075), (-.105, .060), (-.090, .045), (-.115, .088)): wh = np.maximum(wh, smooth(.0085, .005, np.hypot(hd_[:, 1] - wy, hd_[:, 2] - (z1 - wz))))
    c = mix(c, INK, wh * ih * .8); tear = band(hd_[:, 0] - (.135 + .22 * (hd_[:, 1] + .06)) , 0, .016 * smooth(-.16, -.06, hd_[:, 1])) * smooth(.02, -.03, hd_[:, 1]) * (hd_[:, 2] > .12) * ih; c = mix(c, INK, tear * .95)
    d = np.linalg.norm(q - K.ec, axis=1) / K.er; rim = smooth(1.50, 1.14, d); c = mix(c, INK * .5, rim * .97)
    bs = smooth(1.15, .7, np.linalg.norm((hd_ - V(.095, .120, .245)) / V(.040, .024, .05), axis=1)) * ih; c = mix(c, GOLD, bs * .95); no = smooth(1.10, .90, np.linalg.norm((hd_ - V(0, -.035, z1 + .01)) / V(.068, .042, .062), axis=1)) * ih; no = np.maximum(no, band(hd_[:, 0], 0, .006) * (hd_[:, 1] < -.05) * (hd_[:, 1] > -.16) * (hd_[:, 2] > z1 - .07) * ih); c = mix(c, INK * .8, no)
    # smouldering markings: forehead blaze, shoulder and haunch sweeps, socks of ember
    fb = (1. if st > 1 else .0) * np.maximum(band(hd_[:, 0], 0, .026 * smooth(.40, .22, hd_[:, 2]) * smooth(.02, .16, hd_[:, 2]) + 1e-4, .5) * (hd_[:, 1] > .02), band(hd_[:, 0] - .055 - .25 * (.26 - hd_[:, 2]), 0, .011) * smooth(.30, .24, hd_[:, 2]) * smooth(.06, .14, hd_[:, 2]) * (hd_[:, 1] > .1)) * ih
    sw = np.zeros(len(P))
    for zc, yc, r0 in ((L * .80, LG - .02, .62), (hz + .02, LG - .04, .66)):
        dz, dy = (q[:, 2] - zc) / G, (q[:, 1] - yc) / G; a = np.arctan2(dy, dz); r_ = np.hypot(dz, dy)
        for k_, wd in ((0., .070), (.27, .050), (.50, .034)): sw = np.maximum(sw, band(r_ - r0 - k_ * .55 - .13 * (a - .6), 0, wd * np.clip(smooth(-.6, .3, a) * smooth(2.7, 1.5, a), 0, 1) + 1e-4, .4) * (np.abs(N[:, 0]) > .35) * (np.abs(a - 1.) < 1.8))
    fk = np.zeros(len(P))
    if st == 1:  # ember freckles over the rump and cheeks
        for a_, b_, c_, rr in ((.9, .75, -.55, .085), (.75, .95, -.95, .11), (.92, .45, -1.05, .07), (.62, 1.02, -.35, .06), (.95, .70, -1.35, .08), (.55, 1.0, -1.45, .06)): fk = np.maximum(fk, smooth(1.1, .75, np.linalg.norm(q - V(a_ * G * .9, LG + G * (b_ - .35), c_ * L), axis=1) / (rr * G * 2.4)))
    ck = np.zeros(len(P)); mark = np.clip(np.maximum(np.maximum(fb, sw * (1 - ih) * (st > 1)), fk * (1 - ih)), 0, 1); feet = smooth(LG * .26, LG * .06, P[:, 1] + (n2 - .5) * .05); c = mix(c, INK, smooth(LG * .55, LG * .25, P[:, 1]) * .75); toe = feet * smooth(.52, .74, noise3(P, 13., 3) + .20 * feet) * (st > 1)
    hot = np.clip(np.maximum(mark, toe * .85), 0, 1); hc_ = mix(EMB, GOLD, smooth(.4, 1., hot * (.6 + .7 * n2))); c = mix(c, hc_, hot); e = hc_ * (hot * (.75 + .5 * n2))[:, None]
    ins = smooth(.028, .010, np.abs(P[:, 1] - K.my(P)) / H) * (np.abs(N[:, 1]) > .8) * (hd_[:, 2] > .02) * ih * (hd_[:, 0] < .16); c = mix(c, hexc('#6e1a22'), ins); sp = spill(P, N, [(T[5], .26 * m, .8)]); e = e + EMB * (sp * .35)[:, None]
    return c * (.92 + .16 * n3)[:, None], fh * (1 - hot * .5) + (n3 - .5) * .0010 * (1 - no), np.clip(.70 - .10 * (fid - .5) - .38 * no - .2 * rim - .1 * ins, .2, .9), e
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 24., 3), noise3(P, 140., 2)
    if k == 4:
        st_ = noise3(P * V(1, .8, .5), 95., 2); tip = smooth(.46, .86, s + (st_ - .5) * .35); c = mix(INK, NIGHT * 1.15, smooth(0, .4, s)) if st > 1 else mix(MOKA * .8, TAN * 1.15, smooth(.0, .8, s)); tip = tip * (st > 1); c = mix(c, EMB * V(.75, .55, .5), tip); c = mix(c, GOLD, smooth(.74, 1.02, s + (st_ - .5) * .30) * (st > 1)); return c * (.72 + .56 * st_)[:, None], (st_ - .5) * .0045, .68 + 0 * n, (st > 1) * (EMB * .9)[None] * (smooth(.58, .92, s + (st_ - .5) * .4) * .55)[:, None] + (st > 1) * GOLD * (smooth(.82, 1.02, s) * .35)[:, None]
    if k == 1: c = mix(INK * 1.2, hexc('#4b3a35'), smooth(.0, .5, s) * .6 + n * .2); c = mix(c, GOLD * .85, smooth(.50, .92, s)); return c * (.82 + .36 * n)[:, None], (n - .5) * .0022, .36 + .14 * n, EMB * (smooth(.80, 1., s) * .55)[:, None]
    if k == 2: c = mix(hexc('#b9a27c'), hexc('#fff3da'), smooth(0, .6, s)); return c, n * 0, .30 + n * .05, c * 0
    if k == 3: c = mix(hexc('#ffc23a'), hexc('#ff6a0a'), smooth(.02, .45, s)); c = mix(c, hexc('#d62808'), smooth(.42, .85, s)); return c * .85, (n - .5) * .004, .6 + n * 0, c * (.66 + .3 * n)[:, None]
    c = mix(INK * 1.1, NIGHT, n); return c, (n - .5) * .0015, .5 + n * 0, c * 0
def sheet_paint(r, u, t, n, P):
    fr_ = (u * n) % 1.; mid = np.sin(np.pi * fr_); q, w = noise3(P, 4.2, 4), noise3(P, 60., 3); warp = noise3(P, 7., 2) - .5; vein = smooth(.045, 0., np.abs(noise3(P + warp[:, None] * .14, 5., 2) - .5)) * smooth(0, .4, mid); a = np.clip(t * 1.08 + (q - .5) * .34, 0, 1.1); c = mix(INK, hexc('#4a1a1c'), smooth(.05, .42, a)); c = mix(c, hexc('#b8420f'), smooth(.34, .74, a) * (.35 + .65 * mid)); c = mix(c, GOLD, smooth(.70, 1.02, a) * (.25 + .7 * mid)); c = mix(c, INK, (1 - smooth(.0, .20, mid)) * .8); c = mix(c, INK, vein * .45); e = EMB * (smooth(.62, 1.05, a) * mid * .20)[:, None]
    ir, or_ = r == 2, r == 3; x = np.abs(u - .5) * 2; ci = mix(hexc('#c9571c'), hexc('#5b2320'), smooth(.1, .95, x + .25 * (1 - t))); c[ir] = ci[ir]; e[ir] = (EMB * (.22 * smooth(1., .2, x))[:, None])[ir]; co = mix(NIGHT, INK, smooth(.3, 1., t)) if st > 1 else mix(MOKA, INK, smooth(.45, .9, t)); c[or_] = (co * (.8 + .4 * w)[:, None])[or_]; e[or_] = 0; return c * (.9 + .2 * w)[:, None], vein * .0022 * (r == 0) + (w - .5) * .0008, .56 + .12 * w, e
K.finish(out, skin_paint, hard_paint, sheet_paint, dict(top='#b8420a' if st < 4 else '#ff5a08', low='#ffd04a', ring='#2a0d05', white='#f3e6d4' if st < 4 else '#3a0d08', slit=up(.40, .32, .20, .17, .15), tall=.66, iris=up(.76, .82, .90, .92, .94), glow=.55 if st < 4 else 1.1), tex, tris=int(up(16000, 20000, 26000, 28000, 30000)))
