"""Fire line: a winged lion-dragon with midnight fur and a mane that smoulders gold at the tips. fire.py out.glb stage [tex]"""
from kit import *
out, st, tex = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1024
K = Kit(st + 20); up = lambda *a: float(np.interp(st, [1, 2, 3, 4, 5], a)); LG, G, L = up(.40, .62, .92, 1.02, 1.12), up(.200, .235, .285, .315, .350), up(.24, .34, .47, .52, .58); hz = -L
tl = up(.55, .8, 1.12, 1.28, 1.45); T = [V(0, LG + .08, hz - G * .72), V(0, LG + .02, hz - G * .72 - .28 * tl), V(0, LG - .10, hz - G * .72 - .60 * tl), V(0, LG - .06, hz - G * .72 - .92 * tl), V(0, LG + .16 * tl, hz - G * .72 - 1.14 * tl), V(0, LG + .46 * tl, hz - G * .72 - 1.18 * tl)]
K.quad(leg=LG, L=L, G=G, H=up(.92, .94, .94, .97, 1.02), N=up(.25, .55, .92, 1.05, 1.15), limb=up(.66, .74, .86, .97, 1.10), paw=up(.76, .84, .98, 1.08, 1.2), chest=1.22, tail=T, tr=np.array([.10, .078, .066, .060, .045]) * up(.8, .9, 1., 1.1, 1.2), waist=up(1., .92, .82, .80, .80), tuck=up(0, .06, .16, .18, .18), hump=up(0, .5, 1., 1.1, 1.2))
H, h, B = K.H, K.h, up(.62, .78, 1., 1.12, 1.25)
K.head(ml=up(.44, .58, .74, .80, .86), mw=up(.90, .90, .94, .97, 1.0), mh=up(1., 1.06, 1.16, 1.2, 1.24), cheek=up(1.08, 1., .92, .92, .94), brow=up(.8, 1., 1.25, 1.35, 1.45), chin=up(.9, .96, 1.06, 1.12, 1.18), smile=up(8, 6, 3, 2, 1), cran=(.265, .235, .285), nose=.92)
z1 = .20 + .30 * K.ml; K.b.ell('head', K.h(.062, -.098, z1 - .075), np.array([.066, .056, .078]) * K.H, .035 * K.H); K.b.cap('head', K.h(.105, .020, .285), K.h(.055, .000, z1 - .08), .022 * K.H, .016 * K.H, .03 * K.H)
K.eye(at=(.150, .012, .205), look=(.66, .04, .75), size=up(.126, .116, .100, .093, .088), upper=up(60, 52, 38, 34, 31), lower=up(60, 57, 52, 50, 48), tilt=up(3, 12, 22, 25, 27)); K.add_claws(up(.6, .75, .92, 1.05, 1.2)); z1 = .20 + .30 * K.ml
# ---- ears and a crown of swept horns
e_ = up(1.05, 1., .92, .9, .9); K.ear(h(.165, .165, -.04), h(.165 + .20 * e_, .165 + .30 * e_, -.10 - .10 * e_), .115 * H * e_, face=(.35, .1, 1))
hl = up(.22, .60, 1., 1.25, 1.55)
def horn(p, d, L_, w, curl, n=26): d = unit(d); P = [h(*p), h(*(V(*p) + d * L_ * .30 + V(0, -.02, 0) * L_)), h(*(V(*p) + d * L_ * .62 + V(*curl) * L_ * .16)), h(*(V(*p) + d * L_ * .98 + V(*curl) * L_ * .55))]; K.hard(P, np.array([1., .90, .60, .04]) * w * H, 1, 'head', n=n, seg=12, ridge=.035, rn=7)
horn((.085, .195, -.02), (.32, .62, -.95), .62 * hl, .054 * (.6 + .4 * hl), (.10, .85, -.1), 30)
if st > 1: horn((.175, .110, -.12), (.62, .22, -.95), .42 * hl, .040 * (.6 + .4 * hl), (.1, .7, 0)); 
if st > 3: horn((.030, .215, .10), (.05, .75, -.60), .26 * hl, .030, (0, .6, 0), 16)
for z, L2 in ((.42, .075), (.27, .042)):
    zz = .16 + z * K.ml; y = K.my(h(0, 0, zz)[None])[0]; p, nn = K.on(V(0, y + .022 * H, h(0, 0, zz)[2]), V(1, 0, 0)); p = p - nn * .012 * H; K.hard([p + V(0, .010, 0) * H, p + nn * .010 * H - V(0, L2 * .45, 0) * H, p + nn * .003 * H - V(0, L2, .006) * H], np.array([.0165, .0135, .001]) * H * up(.7, .85, 1., 1.05, 1.1), 2, 'head', n=9, seg=10)
# ---- mane: long layered locks from cheek to chest, black at the root and burning gold at the tip
m = up(.42, .68, 1., 1.18, 1.38); nb, hc = K.nb, K.hc; AX = [V(0, LG + G * .15, L * .55), V(0, LG + G * .62, L * .92), lerp(nb, hc, .35), hc + V(0, -.10, -.10) * H]
K.ruff(AX, 1., ['chest', 'chest', 'neck', 'neck', 'head'], int(up(3, 4, 6, 6, 6)), int(up(5, 7, 9, 9, 10)), lambda t, a: (.30 + .10 * np.sin(a) + .07 * (a > 2.2)) * m * lerp(1.12, .80, t), .062 * m, flow=(0, -.12, -.75), lift=.62, droop=.42)
for x, y, z, L2, dy in ((.205, -.10, .05, .22, -.25), (.225, -.02, -.04, .24, .05), (.185, -.19, .06, .19, -.6), (.225, .06, -.10, .20, .3)): p, nn = K.on(h(0, y, z), V(1, 0, 0)); K.lock(p, V(.55, dy, -.85), L2 * m * H * 1.15, .042 * m * H, 'head', nn, .15)
for i, (x, L2) in enumerate(((0, .20), (.035, .16), (.07, .11))): p, nn = K.on(h(x, -.18, z1 - .16), V(0, -1, .1)); K.lock(p, V(x, -.9, -.45), L2 * m * H, .032 * m * H, 'jaw', nn, .1, mirror=x > 0)
for i in range(5): t = i / 4; p = K.top(h(0, .1, .10 - .30 * t), V(0, 1, -.1 - .6 * t), .4 * H); K.lock(p, V(0, .55, -.8), (.20 + .10 * t) * m * H, .046 * m * H, 'head', V(0, 1, -.2), .05, mirror=False); [K.lock(K.on(h(0, .04, .06 - .30 * t), V(xx, 1, -.2))[0], V(xx * .8, .5, -.8), (.17 + .09 * t) * m * H, .040 * m * H, 'head', unit(V(xx, 1, 0)), .08) for xx in (.45,)]
for j, (bn_, a, n_, L2) in enumerate((('fbR', V(G * .84, LG * .55, L * .78 - .08), V(.15, -.2, -1), .20), ('bbR', V(G * .82, LG * .30, hz - .14), V(.05, .1, -1), .15), ('baR', V(G * .70, LG * .66, hz - .10), V(.2, -.1, -1), .19))):
    for i in range(3): p, nn = K.on(a + V(0, .05 * (i - 1) * B, 0), n_); K.lock(p, n_ + V(0, -.5, 0), L2 * m * (1 - .15 * i), .036 * m, bn_, nn, .3)
# ---- tail: sleek, then a torch
te = catmull(T, 100); K.ruff(list(te[62:99:9]), .6, ['tail3', 'tail4'], int(up(2, 3, 3, 4, 4)), 4, lambda t, a: .46 * m * lerp(.8, 1.1, t), .060 * m, flow=tuple(unit(T[5] - T[3]) * 1.1), lift=.45, droop=-.12)
td = unit(T[5] - T[4])
for i in range(8): a = i * 2.4; o_ = V(np.cos(a), 0, 0) + unit(np.cross(td, V(1, 0, 0))) * np.sin(a); K.flame(T[5] - td * .04, td + o_ * (.34 if i else 0), (.62 - .03 * i) * m, .066 * m, 'tail4', curl=tuple(-o_ * .35), mirror=False, flat=.55)
# ---- wings
ws = up(.26, .60, 1.22, 1.52, 1.95); wt = .45 + .5 * ws; so = V(G * .50, LG + G * 1.02, L * .50); el = so + V(.44, .50, -.20) * ws; wr = el + V(.36, .34, .30) * ws
for q, c in ((-1, 'L'), (1, 'R')): K.b.bone('wa' + c, 'chest', so * V(q, 1, 1)); K.b.bone('wb' + c, 'wa' + c, el * V(q, 1, 1)); K.b.bone('wc' + c, 'wb' + c, wr * V(q, 1, 1))
K.b.cap('waR', so - V(.05, .10, 0), el, .086 * wt, .048 * wt, .07); K.b.ell('wbR', el, [.056 * wt] * 3, .03); K.b.cap('wbR', el, wr, .047 * wt, .034 * wt, .03); K.b.ell('wcR', wr, [.044 * wt] * 3, .03)
F = [[wr, wr + V(.62, .30, -.06) * ws, wr + V(1.30, .20, -.40) * ws], [wr, wr + V(.58, .12, -.40) * ws, wr + V(1.06, -.22, -.98) * ws], [wr, wr + V(.34, -.02, -.56) * ws, wr + V(.58, -.52, -1.28) * ws], [wr, wr + V(.06, -.12, -.58) * ws, wr + V(.08, -.72, -1.26) * ws], [el, el + V(-.04, -.24, -.46) * ws, el + V(-.06, -.72, -.94) * ws], [so + V(0, -.04, -.04), so + V(.02, -.10, -.34) * ws, so + V(.0, -.20, -.66) * ws]]
K.sheet(F, ['wcR', 'wcR', 'wcR', 'wcR', 'wbR', 'chest'], .09, .24, 0, 26, 8)
for q, b_ in zip(F[:5], ('wcR',) * 4 + ('wbR',)): K.hard(q, np.array([.032, .021, .005]) * wt, 5, b_, n=20, seg=8)
K.hard([wr + V(0, .02, 0) * ws, wr + V(.0, .12, .06) * ws, wr + V(-.02, .16, .17) * ws], np.array([.034, .024, .003]) * wt, 1, 'wcR', n=12, seg=10)
for i in range(6): t = .12 + i * .15; p, nn = K.on(lerp(so, el, t), V(0, .2, -1)); K.lock(p, V(.3, -.35, -1), .17 * ws * (1.1 - t * .5), .038 * wt, 'waR', nn, .3)
# ================= paint
NIGHT, INK, SLATE, CREAM, GOLD, EMB, ASHY = map(hexc, ('#34324a', '#15131f', '#625c78', '#eed9b8', '#f2a63a', '#ff5a0c', '#8c7f86')); q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
def flow(p, n): z = p[:, 2]; leg_ = smooth(LG * .85, LG * .55, p[:, 1]); hd_ = (p - hc) / H; ih = smooth(-.3, -.15, hd_[:, 2]) * smooth(-.36, -.2, hd_[:, 1]); d = np.c_[np.sign(p[:, 0]) * .10, -.22 - 1.6 * leg_, -np.ones(len(p)) * (1 - .75 * leg_)]; return mix(d, np.c_[p[:, 0] * 2.2 / H, .15 + 0 * z, -np.ones(len(p))], ih)
def skin_paint(P, N):
    q = q_(P); hd_ = (q - hc) / H; n1, n2, n3 = noise3(P, 3.6, 3), noise3(P, 16., 3), noise3(P * V(1, 1, .5), 120., 2); ih = smooth(-.34, -.2, hd_[:, 2]) * smooth(-.40, -.26, hd_[:, 1]); mz = smooth(.24, .40, hd_[:, 2]) * ih
    size = lambda p: 1.12 * np.where(((p - hc) / H)[:, 2] > -.25, np.where(p[:, 1] > hc[1] - .32 * H, .030, .052), .052) * B * np.where(p[:, 1] < LG * .5, .75, 1.); fh, fid, fe = fur(K, P, N, size, flow, 1 - .80 * mz, .105)
    low = smooth(.15, .85, -N[:, 1]) * (P[:, 1] > LG * .62) * (1 - ih); c = mix(NIGHT, SLATE, np.clip(smooth(.2, -.6, N[:, 1]) * .55 + (n1 - .5) * .5, 0, 1)); c = mix(c, INK, smooth(.35, .95, N[:, 1]) * .65); c = mix(c, ASHY, low * .55); c = c * (1 + (fid - .5) * .62)[:, None]; c = mix(c, INK * .6, fe * .80); c = mix(c, SLATE * 1.25, smooth(.55, 1.0, fh / (.052 * B * .105 * 1.4)) * .38 * (1 - mz))
    # cream muzzle, chin, brow spots; gold line running from the eye
    mu = np.clip(smooth(-.045, -.125, hd_[:, 1] - .05 * smooth(.2, .42, hd_[:, 2])) * smooth(.08, .26, hd_[:, 2]) * ih, 0, 1); c = mix(c, mix(hexc('#a8743f'), CREAM, smooth(.2, .9, mu)) * (.72 + .5 * n2)[:, None], mu * .92); wh = np.zeros(len(P))
    for wy, wz in ((-.085, .075), (-.105, .060), (-.090, .045), (-.115, .088)): wh = np.maximum(wh, smooth(.0085, .005, np.hypot(hd_[:, 1] - wy, hd_[:, 2] - (z1 - wz))))
    c = mix(c, INK, wh * ih * .8); tear = band(hd_[:, 0] - (.135 + .22 * (hd_[:, 1] + .06)) , 0, .016 * smooth(-.16, -.06, hd_[:, 1])) * smooth(.02, -.03, hd_[:, 1]) * (hd_[:, 2] > .12) * ih; c = mix(c, INK, tear * .95)
    d = np.linalg.norm(q - K.ec, axis=1) / K.er; rim = smooth(1.50, 1.14, d); c = mix(c, INK * .5, rim * .97)
    bs = smooth(1.15, .7, np.linalg.norm((hd_ - V(.095, .120, .245)) / V(.040, .024, .05), axis=1)) * ih; c = mix(c, GOLD, bs * .95); no = smooth(1.10, .90, np.linalg.norm((hd_ - V(0, -.035, z1 + .01)) / V(.068, .042, .062), axis=1)) * ih; no = np.maximum(no, band(hd_[:, 0], 0, .006) * (hd_[:, 1] < -.05) * (hd_[:, 1] > -.16) * (hd_[:, 2] > z1 - .07) * ih); c = mix(c, INK * .8, no)
    # smouldering markings: forehead blaze, shoulder and haunch sweeps, socks of ember
    fb = np.maximum(band(hd_[:, 0], 0, .026 * smooth(.40, .22, hd_[:, 2]) * smooth(.02, .16, hd_[:, 2]) + 1e-4, .5) * (hd_[:, 1] > .02), band(hd_[:, 0] - .055 - .25 * (.26 - hd_[:, 2]), 0, .011) * smooth(.30, .24, hd_[:, 2]) * smooth(.06, .14, hd_[:, 2]) * (hd_[:, 1] > .1)) * ih
    sw = np.zeros(len(P))
    for zc, yc, r0 in ((L * .80, LG - .02, .62), (hz + .02, LG - .04, .66)):
        dz, dy = (q[:, 2] - zc) / G, (q[:, 1] - yc) / G; a = np.arctan2(dy, dz); r_ = np.hypot(dz, dy)
        for k_, wd in ((0., .070), (.27, .050), (.50, .034)): sw = np.maximum(sw, band(r_ - r0 - k_ * .55 - .13 * (a - .6), 0, wd * np.clip(smooth(-.6, .3, a) * smooth(2.7, 1.5, a), 0, 1) + 1e-4, .4) * (np.abs(N[:, 0]) > .35) * (np.abs(a - 1.) < 1.8))
    ck = np.zeros(len(P)); mark = np.clip(np.maximum(np.maximum(fb, sw * (1 - ih) * (st > 1)), 0), 0, 1); feet = smooth(LG * .26, LG * .06, P[:, 1] + (n2 - .5) * .05); c = mix(c, INK, smooth(LG * .55, LG * .25, P[:, 1]) * .75); toe = feet * smooth(.52, .74, noise3(P, 13., 3) + .20 * feet)
    hot = np.clip(np.maximum(mark, toe * .85), 0, 1); hc_ = mix(EMB, GOLD, smooth(.4, 1., hot * (.6 + .7 * n2))); c = mix(c, hc_, hot); e = hc_ * (hot * (.75 + .5 * n2))[:, None]
    ins = smooth(.028, .010, np.abs(P[:, 1] - K.my(P)) / H) * (np.abs(N[:, 1]) > .8) * (hd_[:, 2] > .02) * ih * (hd_[:, 0] < .16); c = mix(c, hexc('#6e1a22'), ins); sp = spill(P, N, [(T[5], .26 * m, .8)]); e = e + EMB * (sp * .35)[:, None]
    return c * (.92 + .16 * n3)[:, None], fh * (1 - hot * .5) + (n3 - .5) * .0010 * (1 - no), np.clip(.70 - .10 * (fid - .5) - .38 * no - .2 * rim - .1 * ins, .2, .9), e
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 24., 3), noise3(P, 140., 2)
    if k == 4:
        st_ = noise3(P * V(1, .8, .5), 95., 2); tip = smooth(.46, .86, s + (st_ - .5) * .35); c = mix(INK, NIGHT * 1.15, smooth(0, .4, s)); c = mix(c, EMB * V(.75, .55, .5), tip); c = mix(c, GOLD, smooth(.74, 1.02, s + (st_ - .5) * .30)); return c * (.72 + .56 * st_)[:, None], (st_ - .5) * .0045, .68 + 0 * n, (EMB * .9)[None] * (smooth(.58, .92, s + (st_ - .5) * .4) * .55)[:, None] + GOLD * (smooth(.82, 1.02, s) * .35)[:, None]
    if k == 1: c = mix(INK * 1.2, hexc('#4b3a35'), smooth(.0, .5, s) * .6 + n * .2); c = mix(c, GOLD * .85, smooth(.50, .92, s)); return c * (.82 + .36 * n)[:, None], (n - .5) * .0022, .36 + .14 * n, EMB * (smooth(.80, 1., s) * .55)[:, None]
    if k == 2: c = mix(hexc('#b9a27c'), hexc('#fff3da'), smooth(0, .6, s)); return c, n * 0, .30 + n * .05, c * 0
    if k == 3: c = mix(hexc('#ffc23a'), hexc('#ff6a0a'), smooth(.02, .45, s)); c = mix(c, hexc('#d62808'), smooth(.42, .85, s)); return c * .85, (n - .5) * .004, .6 + n * 0, c * (.66 + .3 * n)[:, None]
    c = mix(INK * 1.1, NIGHT, n); return c, (n - .5) * .0015, .5 + n * 0, c * 0
def sheet_paint(r, u, t, n, P):
    fr_ = (u * n) % 1.; mid = np.sin(np.pi * fr_); q, w = noise3(P, 4.2, 4), noise3(P, 60., 3); warp = noise3(P, 7., 2) - .5; vein = smooth(.045, 0., np.abs(noise3(P + warp[:, None] * .14, 5., 2) - .5)) * smooth(0, .4, mid); a = np.clip(t * 1.08 + (q - .5) * .34, 0, 1.1); c = mix(INK, hexc('#4a1a1c'), smooth(.05, .42, a)); c = mix(c, hexc('#b8420f'), smooth(.34, .74, a) * (.35 + .65 * mid)); c = mix(c, GOLD, smooth(.70, 1.02, a) * (.25 + .7 * mid)); c = mix(c, INK, (1 - smooth(.0, .20, mid)) * .8); c = mix(c, INK, vein * .45); e = EMB * (smooth(.62, 1.05, a) * mid * .20)[:, None]
    ir, or_ = r == 2, r == 3; x = np.abs(u - .5) * 2; ci = mix(hexc('#c9571c'), hexc('#5b2320'), smooth(.1, .95, x + .25 * (1 - t))); c[ir] = ci[ir]; e[ir] = (EMB * (.22 * smooth(1., .2, x))[:, None])[ir]; co = mix(NIGHT, INK, smooth(.3, 1., t)); c[or_] = (co * (.8 + .4 * w)[:, None])[or_]; e[or_] = 0; return c * (.9 + .2 * w)[:, None], vein * .0022 * (r == 0) + (w - .5) * .0008, .56 + .12 * w, e
K.finish(out, skin_paint, hard_paint, sheet_paint, dict(top='#b8420a', low='#ffd04a', ring='#2a0d05', white='#e9d9c4', slit=up(.40, .32, .20, .17, .15), tall=.66, iris=up(.76, .82, .90, .92, .94), glow=.55), tex, tris=int(up(16000, 20000, 26000, 28000, 30000)))
