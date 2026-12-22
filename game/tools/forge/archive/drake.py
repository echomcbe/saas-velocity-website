"""Fire line: an ember drake with a flame tail, curled horns and furnace markings. Usage: fire.py out.glb stage [tex]"""
from kit import *
out, st, tex = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1024
g = (st - 1) / 4; K = Kit(st); up = lambda *a: float(np.interp(st, [1, 2, 3, 4, 5], a))
K.quad(leg=up(.42, .60, .86, .98, 1.08), L=up(.26, .34, .46, .52, .58), G=up(.235, .275, .335, .375, .42), H=up(1.02, 1.06, 1.12, 1.14, 1.18), N=up(.25, .55, .95, 1.15, 1.3), limb=up(.78, .88, 1.08, 1.22, 1.36), paw=up(.82, .92, 1.12, 1.24, 1.36))
K.head(ml=up(.50, .64, .80, .90, .98), mw=up(1., .98, .96, .98, 1.0), mh=up(1., 1.04, 1.1, 1.14, 1.18), smile=7., cheek=up(1.12, 1.06, 1., .98, .96), brow=up(.75, .95, 1.2, 1.35, 1.5)); K.eye(size=up(.128, .122, .114, .106, .100), upper=up(60, 56, 50, 45, 41), lower=60, tilt=up(2, 7, 12, 16, 19))
H, h, G, leg = K.H, K.h, K.G, K.leg; K.add_claws(up(.7, .85, 1., 1.1, 1.2))
hl = up(.30, .7, 1.2, 1.45, 1.75)  # curled horns
K.hard([h(.135, .165, -.03), h(.135 + .07 * hl, .165 + .12 * hl, -.06 - .10 * hl), h(.135 + .12 * hl, .165 + .15 * hl, -.06 - .30 * hl), h(.135 + .15 * hl, .165 + .13 * hl, -.06 - .46 * hl), h(.135 + .15 * hl, .165 + .22 * hl, -.06 - .58 * hl)], np.array([.080, .078, .060, .038, .006]) * H * (.7 + .3 * hl), 1, 'head', n=34, seg=16, ridge=.03, rn=6)
if st > 1: K.hard([h(.235, .035, -.09), h(.235 + .09 * hl, .06, -.10 - .10 * hl), h(.235 + .13 * hl, .11, -.10 - .22 * hl)], np.array([.040, .030, .004]) * H, 1, 'head', n=18, seg=12, ridge=.02, rn=4)
K.hard([h(0, .02, .20 + .30 * K.ml - .10), h(0, .075, .20 + .30 * K.ml - .11), h(0, .115, .20 + .30 * K.ml - .16)], np.array([.030, .021, .003]) * H * up(.5, .7, 1., 1.1, 1.2), 1, 'head', False, n=12, seg=12)
for z, L_ in ((.40, .062), (.24, .040)):  # little fangs over the lip, seated on the real lip surface
    zz = .16 + z * K.ml; y = K.my(h(0, 0, zz)[None])[0]; p, nn = K.on(V(0, y + .024 * H, h(0, 0, zz)[2]), V(1, 0, 0)); p = p - nn * .010 * H; K.hard([p + V(0, .012, 0) * H, p + nn * .010 * H - V(0, L_ * .4, 0) * H, p + nn * .004 * H - V(0, L_, 0) * H], np.array([.015, .0125, .001]) * H, 2, 'head', n=9, seg=10)
# crest of ember plates down the spine, flame at the tail tip
K.crest([h(0, .22, .06), h(0, .16, -.22), K.nb + V(0, G * .3, -G * .45), V(0, leg + G * .6, K.L * .3), V(0, leg + G * .5, -K.L * .4), V(0, leg + G * .5, -K.L * 1.1)] + K.tail[1:5], int(up(7, 9, 12, 13, 14)), lambda t: G * (.52 + .42 * np.exp(-((t - .24) / .2) ** 2)) * (1 - .55 * t) * up(.6, .8, 1., 1.15, 1.3))
te, td = K.tail[5], unit(K.tail[5] - K.tail[4]); fl = up(.24, .34, .50, .62, .76)
for i in range(11): a = i * 2.4; rr = .0 if i == 0 else .42 + .16 * (i % 3); s1 = unit(np.cross(td, V(1, 0, 0))); o = V(1, 0, 0) * np.cos(a) + s1 * np.sin(a); L_ = fl * (1. if i == 0 else .82 - .045 * i); K.tuft(te - td * fl * .10 + o * fl * .05, td + o * rr, L_, fl * .17 * (1 if i else 1.25), 'tail4', 3, bend=tuple(-o * rr * .75 + td * .1), mirror=False, flat=.6, n=12)
# cheek frills and wings
fr = up(.6, .8, 1., 1.12, 1.25); fo = h(.215, -.02, -.10); tip = [h(.215 + .17 * fr, .19 * fr, -.10 - .13 * fr), h(.215 + .24 * fr, .05 * fr, -.10 - .22 * fr), h(.215 + .21 * fr, -.10 * fr, -.10 - .20 * fr)]; cv = [[fo + V(0, y, 0) * H, lerp(fo, e, .5) + V(.02, .015, .02) * H, e] for e, y in zip(tip, (.05, 0, -.05))]; K.sheet(cv, ['head'] * 3, .06, .22, 1, 14, 6)
for c in cv: K.hard(c, np.array([.018, .012, .003]) * H, 5, 'head', n=12, seg=8)
ws = up(.34, .62, 1.12, 1.45, 1.85); so = V(G * .52, leg + G * .92, K.L * .52); el = so + V(.50, .42, -.16) * ws; wr = el + V(.42, .24, .30) * ws
for q, c in ((-1, 'L'), (1, 'R')): K.b.bone('wa' + c, 'chest', so * V(q, 1, 1)); K.b.bone('wb' + c, 'wa' + c, el * V(q, 1, 1)); K.b.bone('wc' + c, 'wb' + c, wr * V(q, 1, 1))
wt = .5 + .5 * ws; K.b.cap('waR', so - V(.06, .08, 0), el, .095 * wt, .056 * wt, .07); K.b.ell('wbR', el, [.066 * wt] * 3, .03); K.b.cap('wbR', el, wr, .055 * wt, .040 * wt, .03); K.b.ell('wcR', wr, [.054 * wt] * 3, .03)
F = [[wr, wr + V(.62, .20, .02) * ws, wr + V(1.22, .06, -.26) * ws], [wr, wr + V(.54, .12, -.36) * ws, wr + V(.92, -.22, -.92) * ws], [wr, wr + V(.24, .06, -.52) * ws, wr + V(.36, -.42, -1.22) * ws], [el, el + V(.10, -.16, -.50) * ws, el + V(.12, -.52, -1.02) * ws], [so + V(0, -.04, -.04), so + V(.03, -.10, -.36) * ws, so + V(.02, -.24, -.72) * ws]]
K.sheet(F, ['wcR', 'wcR', 'wcR', 'wbR', 'chest'], .10, .20, 0, 26, 9)
for q, b_ in zip(F[:4], ('wcR', 'wcR', 'wcR', 'wbR')): K.hard(q, np.array([.036, .025, .006]) * wt, 5, b_, n=22, seg=9)
K.hard([wr + V(0, .02, 0) * ws, wr + V(.0, .11, .07) * ws, wr + V(-.01, .13, .16) * ws], np.array([.036, .025, .003]) * wt, 1, 'wcR', n=12, seg=10)
# ---- paint
RED, DEEP, HOT, CREAM, COAL, EMB = map(hexc, ('#d9371a', '#7d1420', '#f4762a', '#f7cf94', '#2b1b22', '#ff4a08')); Lh = lambda P: (P - K.hc) / H
def belly(P, N): z = P[:, 2]; hd = Lh(P); low = smooth(.05, .62, -N[:, 1] + .35 * (z > K.nb[2]) * N[:, 2]) * smooth(G * .74, G * .46, np.abs(P[:, 0])); front = smooth(.15, .6, N[:, 2]) * smooth(G * .60, G * .40, np.abs(P[:, 0])) * (z > K.L * .6) * (P[:, 1] < h(0, -.12, 0)[1]) * (P[:, 1] > leg * .55); jaw = smooth(-.115, -.155, hd[:, 1] + .10 * smooth(.1, .4, hd[:, 2])) * smooth(-.2, .05, hd[:, 2]) * (hd[:, 1] > -.42); return np.clip(np.maximum(np.maximum(low * (P[:, 1] > leg * .5), front), jaw), 0, 1)
def skin_paint(P, N):
    q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); hd = Lh(q); n1, n2 = noise3(P, 3.2 / G * .33, 3), noise3(P, 14., 3); ishead = smooth(-.30, -.15, hd[:, 2]) * smooth(-.34, -.2, hd[:, 1]); bl = belly(P, N); back = smooth(.25, .9, N[:, 1]) * (1 - ishead * .5) * (P[:, 1] > leg * .7)
    fade = lambda p, n: np.clip(np.maximum(smooth(.10, .55, n[:, 1]) * smooth(leg * .8, leg * 1.05, p[:, 1]), smooth(.45, .85, np.abs(n[:, 0])) * smooth(leg * .55, leg * .8, p[:, 1])) * (1 - belly(p, n)) * (1 - smooth(-.34, -.14, Lh(p)[:, 2]) * smooth(-.4, -.2, Lh(p)[:, 1]) * .96), 0, 1) * smooth(K.tail[3][2], K.tail[1][2], p[:, 2]); flow = lambda p, n: np.c_[p[:, 0] * .5, -.25 - .5 * (p[:, 1] < leg), -np.ones(len(p))]
    ph, pid, pe = plates(K, P, N, lambda p: np.full(len(p), G * .21), fade, flow, .095)
    c = mix(RED, HOT, smooth(.45, -.25, N[:, 1]) * .55 + (n1 - .5) * .35); c = mix(c, DEEP, np.clip(back * .85 + (pid - .5) * .22 * (pid > 0), 0, 1)); c = mix(c, DEEP * .55, pe * .55)
    al = (q[:, 2] - K.L) / G; st_ = np.zeros(len(P))  # furnace stripes on the flank, haunch and cheek
    for i, z0 in enumerate((.10, -.42, -.94)): y0 = (q[:, 1] - leg) / G; x_ = q[:, 2] / G - (z0 + .55 - .34 * y0); st_ = np.maximum(st_, band(x_, 0, .105 * smooth(.95, .1, np.abs(y0 - .12)) + 1e-4, .3) * (np.abs(y0 - .12) < .95) * (np.abs(N[:, 0]) > .42) * (P[:, 1] > leg * .72))
    ck = band(hd[:, 1] + .075 - .35 * (hd[:, 2] - .02), 0, .020 * smooth(.17, .05, np.abs(hd[:, 2] - .03)) + 1e-4, .35) * (hd[:, 0] > .2) * (np.abs(hd[:, 2] - .03) < .17); st_ = np.maximum(st_, ck) * (1 - bl)
    legs = smooth(leg * .48, leg * .20, P[:, 1] + (n2 - .5) * .05); tl = smooth(K.tail[2][2], K.tail[4][2], P[:, 2]); c = mix(c, COAL, np.clip(legs * .95 + tl * .85, 0, .96)); seg = (((q[:, 1] - q[:, 2] * .25) / (G * .24)) % 1.); bc = mix(CREAM, CREAM * V(.86, .60, .42), smooth(.72, 1., seg) * .7 + (n1 - .3) * .4); c = mix(c, bc, bl); ph = ph * (1 - bl) + bl * (smooth(0, .12, seg) * smooth(1., .84, seg)) * G * .020 * (1 - ishead)
    d = np.linalg.norm(q - K.ec, axis=1) / K.er; rim = smooth(1.42, 1.12, d); c = mix(c, COAL * .5, rim * .95); mask = smooth(2.5, 1.5, d + (hd[:, 1] < .0) * .8) * (1 - rim); c = mix(c, DEEP, mask * .7); mz = smooth(.18 + .22 * K.ml, .20 + .34 * K.ml, hd[:, 2]) * (1 - bl); c = mix(c, DEEP * .8, mz * .6)
    if hasattr(K, 'my'): ins = smooth(.030, .012, np.abs(P[:, 1] - K.my(P)) / H) * (np.abs(N[:, 1]) > .8) * (hd[:, 2] > .02) * ishead * (hd[:, 0] < .165 * K.mw); c = mix(c, hexc('#7c1420'), ins)
    e = EMB * (st_ * (1.5 + .4 * n2))[:, None]; hot = smooth(.4, 1., st_); c = mix(c, hexc('#ff6a10'), hot); c = mix(c, COAL, band(st_, .28, .26) * .75); c = c * (.90 + .20 * n2)[:, None]; return c, ph + grain(P) - st_ * .003, np.clip(.60 + .10 * (n2 - .5) - .10 * (ph > .004) + .05 * bl - rim * .2, .3, .85), e
def hard_paint(k, P, s):
    n = noise3(P, 26., 3)
    if k == 1: c = mix(COAL * 1.15, hexc('#8a2418'), smooth(.30, .70, s)); c = mix(c, EMB, smooth(.62, .98, s)); return c * (.85 + .3 * n)[:, None], (n - .5) * .0022, .42 + .12 * n, EMB * (smooth(.62, 1., s) ** 1.5 * .95)[:, None]
    if k == 2: c = mix(hexc('#cbb08a'), hexc('#fff4dc'), smooth(0, .6, s)); return c, n * 0, .30 + n * .05, c * 0
    if k == 3: c = mix(hexc('#ffb52a'), hexc('#ff5a0c'), smooth(.05, .55, s)); c = mix(c, hexc('#d9210a'), smooth(.55, 1., s)); return c, (n - .5) * .003, .5 + n * 0, c * (.75 + .3 * n)[:, None]
    c = mix(COAL * 1.1, DEEP * .8, smooth(.2, .9, s)); return c * (.9 + .2 * n)[:, None], (n - .5) * .0015, .5 + n * 0, c * 0
def sheet_paint(r, u, t, n, P):
    fr_ = (u * n) % 1.; mid = np.sin(np.pi * fr_); q, w = noise3(P, 4.5, 3), noise3(P, 40., 3); warp = noise3(P, 7., 2) - .5; vein = smooth(.045, 0., np.abs(noise3(P + warp[:, None] * .12, 5.5, 2) - .5)) * smooth(.0, .4, mid); a = np.clip(t * 1.05 + (q - .5) * .25, 0, 1); c = mix(DEEP, RED, smooth(.05, .5, a)); c = mix(c, HOT, smooth(.45, .85, a) * (.35 + .65 * mid)); c = mix(c, hexc('#ffc05a'), smooth(.80, 1.02, a) * .8 * mid); c = mix(c, DEEP * .7, (1 - smooth(.0, .22, mid)) * .75); c = mix(c, DEEP * .8, vein * .35); return c * (.92 + .16 * w)[:, None], vein * .002 + (w - .5) * .0006 + np.sin(fr_ * 25) * .0006 * mid, .56 + .1 * w, HOT * (smooth(.90, 1.02, a) * mid * .22)[:, None]
K.finish(out, skin_paint, hard_paint, sheet_paint, dict(top='#8f2206', low='#ffc23a', ring='#2a0905', slit=up(.40, .34, .26, .22, .20)), tex)
