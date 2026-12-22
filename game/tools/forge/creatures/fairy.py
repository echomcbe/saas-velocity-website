"""FAIRY. THE TINY TYRANT. Moth-bunny, all sweetness from the front; open wings glare back with a monster's eyes
fairy.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
name = 'fairy'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc; FUR = True
# body, back, front, feet, hard parts, their tips, glow, energy ramp from root to tip
PAL = ('#f6cfe6', '#b978c8', '#fff6fa', '#9a5ab8', '#fff0dc', '#ffd27a', '#ff4ab0', ('#fff4fb', '#ffc1e4', '#c79bff', '#7fd6e8'))
GLOW = '#ff7ac8'  # backdrop light
A, BK, UN, LE, AR, AT_, GL = [X(c) for c in PAL[:7]]; RAMP = [X(c) for c in PAL[7]]
EYE = dict(shape='slit', size=.11, tall=.86, iris=.98, glow=1.25, shine=0, white='#08060a', ring='#1a0a10', top='#ff4ab8', low='#ffe0f4')
# ================= build
S, Lb = 1.00, .36; NC, T = regal(S, Lb, .185, neck=[(0, S + .08, Lb), (0, S + .30, Lb * 1.40), (0, S + .54, Lb * 1.46), (0, S + .70, Lb * 1.80)], leg=.72, paw=.066, toes=2, neck_r=(.88, .64, .52, .46), tr=(.050, .040, .032, .024, .014))
mask(NC[3] + V(0, .05, .07), .54, 'moth', ml=.74, mw=.46, mh=.84, jaw=.9, slit_=(.150, .046), tilt=30, crests=[((.17, .19, .08), (.30, .44, -.20), .036), ((0, .215, .12), (0, .56, -.06), .034), ((.10, .215, .10), (.15, .52, -.12), .030), ((.215, -.02, .03), (.40, .04, -.30), .036)], fangs=((.34, .085, 0),)); h = K.h
for q in (0, 1): fin([h(.13, .22, -.04), h(.24, .52, -.08), h(.46, .80 - q * .0, -.16), h(.74, .72, -.22), h(.86, .52, -.20)], np.array([.050, .105, .125, .085, .004]) * K.H * (1 - .30 * q), 'head', 4 if q == 0 else 9, .22, (.15, .1, 1), n=30) if q == 0 else fin([h(.17, .30, -.045), h(.26, .52, -.045), h(.46, .775, -.12), h(.70, .71, -.185), h(.80, .58, -.18)], np.array([.020, .065, .080, .050, .004]) * K.H, 'head', 9, .22, (.15, .1, 1), n=28)
st_ = catmull([h(.055, .25, .10), h(.10, .46, .20), h(.22, .64, .32), h(.38, .66, .40)], 30); K.hard(st_[::5], [.012, .009, .005], 7, 'head', n=20, seg=7); [leaf(st_[i], unit(np.cross(st_[i + 1] - st_[i - 1], V(0, 0, 1)) * 8 * s_ + (st_[i + 1] - st_[i - 1]) * 22), .13 * (1.25 - i / 32), .016, 'head', V(0, 0, 1), True, 3, 0) for i in range(8, 29, 2) for s_ in (1, -1)]; orb(st_[-1], .030, 'head', 7)
for i in range(9): a = lerp(-1, 1, i / 8); [K.tuft(K.top(lerp(NC[0], NC[2], .5), V(np.sin(q), np.cos(q), .25)) if False else K.on(lerp(NC[0], NC[2], .45), V(np.sin(q), np.cos(q), .3), .7)[0], V(np.sin(q), np.cos(q) - .15, .10), .26, .062, 'neck', bend=(0, -.3, 0)) for q in [np.pi * (i + .5) / 9]]
for i in range(7): q = np.pi * (i + .3) / 7; K.tuft(K.on(V(0, S - .02, Lb * .8), V(np.sin(q), np.cos(q), .75), .7)[0], V(np.sin(q) * .9, np.cos(q) - .2, .55), .17, .058, 'chest', bend=(0, -.35, 0))
for x, y_, l_ in ((0, .35, 1.5), (.30, .15, 1.35), (.55, -.10, 1.15)): d = unit(V(x, y_, -1)); p = T[1]; fin([p, p + d * l_ * .3 - V(0, .10, 0), p + d * l_ * .62 + V(0, .10, 0), p + d * l_ + V(0, -.04, -.05)], [.03, .095, .075, .003], 'tail1', 3, .10, (.4, 1, .2) if x else (1, 0, 0), x > 0, n=30)
pv = V(.07, S + .22, .0); wingb(pv, pv + V(.4, .4, -.1), pv + V(.9, .7, -.2)); WS = 1.32; up_ = [(x * WS, y_ * WS) for x, y_ in ((.30, 1.15), (.72, 1.30), (1.12, 1.22), (1.30, .86), (1.12, .48), (.70, .22))]; lo_ = [(x * WS, y_ * WS) for x, y_ in ((.80, .18), (.98, -.02), (.92, -.32), (.70, -.56), (.40, -.60), (.12, -.20))]
for pts, bn, sc_ in ((up_, 'wbR', .10), (lo_, 'waR', .12)): C_ = [[pv, pv + V(x * .33, y_ * .36, -.10), pv + V(x * .70, y_ * .74, -.22), pv + V(x * 1.02, y_ * 1.02, -.30)] for x, y_ in pts]; K.sheet(C_, [bn] * 6, 0, sc_, 0 if bn == 'wbR' else 1, 48, 14); [K.hard(q, [.020, .013, .008, .002], 7, bn, n=20, seg=7) for q in (C_[0], C_[2], C_[4])]
SPOTS += [(pv + V(.78, .74, 0) * WS, .25 * WS), (pv + V(.62, -.17, 0) * WS, .15 * WS)]; [K.gem(V(x, y_, z), [r] * 3, 'halo' if False else 'chest', None, 10, False, glow=1.) for x, y_, z, r in ((.62, .30, .45, .018), (-.55, .55, .5, .014), (.35, 1.45, .1, .016), (-.85, .2, .3, .02), (-.3, 1.6, .0, .013), (.95, .75, .4, .013))]
# ================= paint
q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); TR = [(cKDTree(c), w * (np.sin(np.pi * np.linspace(.04, .96, len(c))) ** .5), g) for c, w, g in LINES]
def ramp(s): c = mix(RAMP[0], RAMP[1], smooth(.02, .30, s)); c = mix(c, RAMP[2], smooth(.28, .64, s)); return mix(c, RAMP[3], smooth(.62, 1., s))
def flow(p, n): leg_ = smooth(K.leg * .7, K.leg * .4, p[:, 1]); return np.c_[np.sign(p[:, 0]) * .10, -.25 - 1.6 * leg_, -np.ones(len(p)) * (1 - .75 * leg_)]
def skin_paint(P, N):
    q = q_(P); n1, n2 = noise3(P, 3., 3), noise3(P, 40., 3); y = P[:, 1]; hd_ = (q - K.hc) / K.H; r2 = np.linalg.norm(hd_ * V(1, 1.05, .85), axis=1); ih = smooth(.52, .42, r2); de = np.linalg.norm(q - K.ec, axis=1) / K.er; ro = np.full(len(P), .52); g = np.zeros(len(P)); dk = np.zeros(len(P))
    c = mix(A, BK, np.clip(smooth(.10, .85, N[:, 1]) * .9 + (n1 - .5) * .4, 0, 1)); fr = smooth(.20, .80, N[:, 2] * .8 - N[:, 1] * .55) * (np.abs(P[:, 0]) < .24) * (y > .3 * K.leg) * (1 - ih); belly = smooth(.0, -.75, N[:, 1] + (n1 - .5) * .3) * (1 - ih); k_ = dict(water=1., sky=1., fairy=.9, leaf=.95, ice=.9, electric=.55, magic=.6, earth=.55, fire=.75)[name]; c = mix(c, UN, np.maximum(fr, belly * (name in ('water', 'leaf', 'electric', 'sky', 'fairy'))) * k_)
    low = smooth(K.leg * .42, K.leg * .14, y + (n2 - .5) * .06) * (name not in ('water', 'magic')); c = mix(c, LE, low)
    z, x, yy = hd_[:, 2], hd_[:, 0], hd_[:, 1]; c = mix(c, BK, ih * (.85 if name != 'ice' else .55))
    if name == 'water': cy = np.interp(-q[:, 2], [-.9, -.62, -.3, .3, .92, 1.45, 1.9, 2.2], [1.6, 1.05, .78, .66, .52, .46, .62, 1.0]); sp = np.linalg.norm((np.c_[q[:, 2] * 5.2, (q[:, 1] - cy) * 5.2]) % 1. - .5, axis=1) / (.14 + .10 * n1); g = np.maximum(g, smooth(1.1, .8, sp) * (np.abs(q[:, 1] - cy) < .10) * (np.abs(N[:, 0]) > .35) * (1 - ih)); ro[:] = .24
    if name == 'leaf': fs_ = np.linalg.norm((q[:, [2, 1]] * 8.5 + n1[:, None] * 1.5) % 1. - .5, axis=1); c = mix(c, X('#e9d58a'), smooth(.25, .19, fs_) * smooth(.0, .45, N[:, 1] + .35) * (y > .75 * K.leg) * (1 - ih) * (np.abs(N[:, 0]) > .3))
    if name == 'magic': st = smooth(.80, .86, noise3(P, 70., 1)) * smooth(.4, .6, n1); g = np.maximum(g, st * .8); c = mix(c, X('#6a35c8'), smooth(.48, .8, noise3(P + 4, 5., 4)) * .6); ro[:] = .34
    if name == 'sky': c = mix(c, LE, smooth(.46, .36, y))
    if name == 'electric': ro[:] = .32
    if name == 'fire': pk, _, _ = cracks(P, .10, 5, .4, .09); g = np.maximum(g, pk * smooth(K.leg * .30, K.leg * .05, y))
    c = mix(c, X('#050408'), smooth(1.9, 1.2, de) * ih)
    for t_, w, gl in TR: d, i = t_.query(q); g = np.maximum(g, smooth(1., .7, d / w[i]) * gl); dk = np.maximum(dk, smooth(2.2, 1.1, d / w[i]))
    c = mix(c, BK * .6, dk * .6); ins = smooth(.030, .010, np.abs(P[:, 1] - K.my(P)) / K.H) * (np.abs(N[:, 1]) > .72) * (z > .0) * (x < .22) * ih; c = mix(c, X('#5a1020'), ins); g = np.maximum(g, ins * dict(fire=1., magic=1., electric=.9, earth=.5).get(name, .25)); h_ = (n2 - .5) * .0008
    if FUR: fh, fid, fe = fur(K, P, N, lambda p: np.full(len(p), .085 if name != 'fairy' else .055), flow, 1 - .85 * ih, .06); h_ = h_ + fh; c = c * (1 + (fid - .5) * .22 * (1 - ih))[:, None]; c = mix(c, c * .55, fe * .45 * (1 - ih)); ro = ro + .12
    c = mix(c, GL, np.clip(g, 0, 1)); return c * (.95 + .10 * n2)[:, None], h_, np.clip(ro + .15 * (n2 - .5), .1, .9), GL * (g * .9)[:, None]
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 7., 3), noise3(P, 60., 3); q = q_(P); hd_ = (q - K.hc) / K.H; ih = np.linalg.norm(hd_ * V(1, 1, .8), axis=1) < .46; O = np.zeros((len(P), 3))
    if k == 7:
        amt = dict(fire=.4, ice=.7, magic=.3, water=.2, sky=0, leaf=0, earth=1., electric=0, fairy=0)[name]; ck = 0 * n if not amt else cracks(P, dict(ice=.13, earth=.17).get(name, .2), 7, .4, .045)[0] * smooth(.42, .62, noise3(P + 3, 3., 2) + .06) * amt; tip = smooth(.25, 1., s) if name != 'earth' else smooth(.4, 1., s) * .6; c = mix(AR, AT_, tip * .9) * (.80 + .4 * n)[:, None]
        if name == 'fire': rb = .5 + .5 * np.sin(s * 95); c = mix(c * .55, c, rb); 
        if name == 'electric': c = mix(c, X('#ff9a00'), smooth(.012, .0, ed * 0 + .02) * 0)
        x, yy, z = hd_[:, 0], hd_[:, 1], hd_[:, 2]; rim = np.zeros(len(P)); nn_ = lambda t, w: smooth(1.15, .75, np.abs(t) / w)
        for c_, R_, sl in K.op: l_ = (q - c_) @ R_ / K.H; rim = np.maximum(rim, smooth(1.75, 1.2, np.hypot(l_[:, 0] / sl[0], l_[:, 1] / (sl[1] + .004))) * (l_[:, 2] > -.02) * ih)
        taper = lambda t, a, b_: smooth(a, lerp(a, b_, .3), t) * smooth(b_, lerp(a, b_, .3), t) + 1e-4
        if name == 'fire': mk = np.maximum(nn_(x, .016 * taper(yy, .08, .36)), nn_(x - .055 - .20 * (yy - .1), .013 * taper(yy, .10, .32))) * (z > .02); mk = np.maximum(mk, nn_(yy + .03 + .55 * (x - .10), .012 * taper(z, .42, .05)) * (x > .06))
        elif name == 'water': mk = nn_(x - .035, .008 * taper(z, .56, .02)) * (yy > -.02); mk = np.maximum(mk, smooth(1.2, .8, np.hypot(x, ((z * 14) % 1. - .5) / 14) / .011) * (z > .08) * (yy > .0))
        elif name == 'ice': mk = np.max([smooth(1.15, .85, x / .020 / w_ + np.abs(yy - y0) / .050 / w_) for y0, w_ in ((.150, 1.), (.215, .8), (.095, .7))], 0) * (z > .05); mk = np.maximum(mk, nn_(yy + .06 + .28 * (.25 - z), .008 * taper(z, .32, .0)) * (x > .1))
        elif name == 'leaf': mk = nn_(x, .010 * taper(yy, -.04, .36)); v_ = ((yy - x * .9) * 13) % 1. - .5; mk = np.maximum(mk, nn_(v_ / 13, .0055) * (x < .13) * (yy > .06) * (z > .0))
        elif name == 'magic': mk = np.clip(smooth(.066, .060, np.hypot(x, yy - .185)) - smooth(.054, .048, np.hypot(x, yy - .207)), 0, 1) * (z > .05); mk = np.maximum(mk, nn_(x - .125, .010 * taper(yy, .0, -.14)) * (z > .1) * (yy < -.01))
        elif name == 'electric': zz_ = np.abs(((yy + .3) * 9) % 1. - .5) * .085; mk = nn_(z - .20 - zz_, .013) * (yy < -.005) * (x > .08); mk = np.maximum(mk, nn_(x - np.abs(((yy) * 8) % 1. - .5) * .05, .010 * taper(yy, .06, .34)) * (z > .03))
        elif name == 'sky': mk = np.max([nn_(np.hypot(z - .20, yy - .02) - rr_, .007) * (z < .14) * (x > .1) for rr_ in (.17, .215, .26)], 0); mk = np.maximum(mk, nn_(x, .011 * taper(yy, .06, .34)) * (z > .05))
        elif name == 'fairy': mk = np.max([smooth(1.2, .8, np.linalg.norm(np.c_[x - .165 * np.sin(a_), yy - .085 - .115 * np.cos(a_)], axis=1) / (.016 - .004 * a_)) for a_ in (0., .42, .84, 1.26)], 0) * (z > .02); mk = np.maximum(mk, nn_(x - .12, .009 * taper(yy, -.02, -.15)) * (z > .08) * (yy < -.02))
        else: mk = np.zeros(len(P))
        c = mix(c, X('#060409'), rim); ck = np.maximum(ck, np.clip(mk, 0, 1) * ih) * (1 - rim); c = mix(c, BK, smooth(.02, .3, ck) * (1 - smooth(.3, .9, ck)) * .6)
        c = mix(c, GL, ck); return c, ck * .003 + (n2 - .5) * .0006, np.clip(.20 + .22 * n + (.35 if name in ('earth', 'leaf') else 0), .08, .9), GL * (ck * .95)[:, None] + AT_ * (tip * dict(ice=.25, magic=.25, electric=.55, fire=.12).get(name, 0))[:, None]
    if k == 6: gl = s > 1.5; edge = smooth(.012, .002, ed + (n2 - .5) * .006); c = mix(AR * .55, AR * 1.1, smooth(-.2, .9, N[:, 1] + n - .5)); c = mix(c, AT_, edge * .7); ck, _, _ = cracks(P, .20, 5, .4, .05); g = np.where(gl, 1., ck * smooth(.45, .62, n) * (name == 'earth')); moss = smooth(.35, .8, N[:, 1]) * smooth(.4, .6, n2 * .5 + n * .5) * (name == 'earth') * ~gl; c = mix(c, X('#5d8230'), moss); c = mix(c, GL, g); return c, (n2 - .5) * .004, np.where(gl, .2, .22 if name == 'ice' else .7), GL * (g * 1.0)[:, None]
    if k == 3: r_ = ramp(s if name != 'fire' else np.clip(s * .92 + (n - .5) * .35, 0, 1)); e = dict(leaf=.05, sky=.03, water=.16, fairy=.18, ice=.15, earth=.05, fire=.34).get(name, .55); r_ = r_ * (.85 + .3 * n)[:, None]; return r_ * .92, (n2 - .5) * .001, .48 + n * 0, r_ * V(1, .80, .6) ** (name == 'fire') * (e * (1.15 - .75 * s))[:, None]
    if k == 4: c = mix(A, UN, smooth(.1, .8, s)) if name in ('ice', 'fairy') else mix(BK, A * 1.3, smooth(.0, .7, s)); c = mix(c, AT_, smooth(.80, .95, s) * (name == 'sky')); return c * (.84 + .3 * noise3(P * V(1, .6, .6), 50., 2))[:, None], (n2 - .5) * .003, .6 + n * 0, O
    if k == 5: return np.tile(BK * .30, (len(P), 1)), n * 0, .12 + n * 0, X('#3a1490') * (smooth(.52, .85, noise3(P, 6., 4)) * .6)[:, None]
    if k == 8: c = mix(A, RAMP[1], smooth(.30, .80, s)); c = mix(c, RAMP[2], smooth(.75, 1., s) * .8) if name in ('water', 'sky') else mix(A * 1.3, X('#7a3cff'), smooth(.1, 1., s)); sp = smooth(.66, .72, noise3(P, 16., 2)) * (name == 'water') * smooth(.2, .5, s); c = mix(c, GL, sp * .6); return c, (n2 - .5) * .0008, .28 + n * .1, GL * (sp * .3)[:, None]
    if k == 9: c = mix(X('#ff5f9e'), X('#ffe0ee'), smooth(.15, .85, s)) if name != 'fairy' else mix(X('#ff9fd0'), X('#ffd6ec'), s); return c, n * 0, .5 + n * 0, c * .12
    return mix(X('#d8c4a0'), X('#fffaf0'), smooth(0, .5, s)), n * 0, .28 + n * 0, O
def sheet_paint(r, u, t, n, P):
    r, u, t, n = [np.broadcast_to(np.asarray(z), (len(P),)) for z in (r, u, t, n)]; er = r >= 2; e_, m_ = ear_paint(r, u, t, n, P), film_paint(r, u, t, n, P); return tuple(np.where(er if a.ndim == 1 else er[:, None], a, b) for a, b in zip(e_, m_))
def ear_paint(r, u, t, n, P):
        w = noise3(P, 60., 3); inn = r == 2; c = np.where(inn[:, None], dict(leaf=X('#d9ef8a'), magic=X('#e36bff'), ice=X('#8fc4f4')).get(name, UN), A); c = mix(c, np.where(inn[:, None], c * .55, BK), smooth(.3, 0., t) * .7); vein = band((np.abs(u - .5) * 6 + t * 3) % 1., .5, .10, .5) * (name == 'leaf') + band(np.abs(u - .5), 0, .03, .5) * (name == 'leaf'); c = mix(c, c * .6, np.clip(vein, 0, 1) * .7); return c * (.9 + .2 * w)[:, None], (w - .5) * .002, .6 + 0 * w, GL * (.12 * inn * (name == 'magic') * t)[:, None]
def film_paint(r, u, t, n, P):
    q, w = noise3(P, 4., 4), noise3(P, 60., 3)
    f_ = (u * n) % 1.; a = np.clip(t + (q - .5) * .35, 0, 1); ray = smooth(.32, .08, np.abs(((u * n * 4) % 1.) - .5))
    if name == 'magic': c = mix(X('#0c0a26'), X('#5b2fc0'), smooth(.2, .9, a)); c = mix(c, X('#f29bff'), smooth(.80, 1., a)); st = smooth(.80, .85, noise3(P, 46., 1)); c = mix(c, X('#fff2ff'), st); return c, ray * .001, .3 + w * .1, RAMP[1] * (st * .9 + smooth(.8, 1., a) * .4)[:, None]
    if name == 'fairy':
        c = mix(X('#fff2fa'), X('#ffb3dc'), smooth(.1, .5, a)); c = mix(c, X('#b98af5'), smooth(.45, .80, a)); c = mix(c, X('#4a2a86'), smooth(.80, .93, t)); dots = smooth(.32, .24, np.hypot((u * 22) % 1. - .5, (t - .92) * 14)); c = mix(c, X('#ffe9a0'), dots); e = X('#ffe9a0') * (dots * .3)[:, None]
        for (cx, cy, _), R in [(tuple(p), r_) for p, r_ in SPOTS]:
            X_, Y_ = (np.abs(P[:, 0]) - cx) / R, (P[:, 1] - cy) / R; d = np.hypot(X_, Y_ * 1.1); lid = Y_ - .30 - .55 * X_  # slanted inward so the pair glares
            for lim, col in ((1.18, '#3a1a6a'), (1.0, '#ffd24a'), (.74, '#ff4aa0'), (.46, '#1a0a2a')): c = mix(c, X(col), smooth(lim, lim - .05, d))
            c = mix(c, X('#ffffff'), smooth(.17, .12, np.hypot(X_ + .18, Y_ - .12))); c = mix(c, X('#3a1a6a'), smooth(1.20, 1.14, d) * smooth(.0, .05, lid)); e = e + X('#ffb03a') * (smooth(1.0, .95, d) * smooth(.70, .76, d) * (lid < 0) * .35)[:, None]
        return c, ray * .001, .42 + .1 * w, e
    c = ramp(a); c = c * (1 - .28 * ray)[:, None]; sp = smooth(.70, .74, noise3(P, 13., 2)) * smooth(.3, .6, a); c = mix(c, X('#fff4d8'), sp * .5); return c, ray * .0015, .26 + .1 * w, RAMP[2] * (smooth(.45, 1., a) * .10)[:, None]
L.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex)
