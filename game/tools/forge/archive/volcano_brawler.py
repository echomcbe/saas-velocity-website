"""Fire line: a living volcano. Pot-bellied stove imp as a baby, furnace-hearted titan when grown. fire.py out.glb stage [tex]"""
from kit import *
out, st, tex = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1024
K = Kit(st + 10); up = lambda *a: float(np.interp(st, [1, 2, 3, 4, 5], a)); big = st > 2
K.biped(ht=up(.50, .72, 1., 1.12, 1.25), W=up(.60, .82, 1.12, 1.30, 1.48), bulk=up(.80, .90, 1.08, 1.2, 1.32), arm=up(.62, .85, 1.12, 1.28, 1.45), fist=up(1.25, 1.35, 1.5, 1.55, 1.6), leg=up(.70, .82, 1.02, 1.14, 1.28), H=up(.92, .95, .98, 1.0, 1.04), stoop=up(.5, 1.1, 1.9, 2.2, 2.5), legl=up(.62, .72, .82, .84, .86), arml=up(.78, .88, 1., 1.02, 1.05), belly=up(1.35, 1.15, 1., .95, .92), foot=up(.85, .95, 1.15, 1.3, 1.45), tr=np.array([.15, .115, .09, .07, .05]) * up(.7, .85, 1.1, 1.25, 1.4))
H, h, W, cy, hy, ht, B = K.H, K.h, K.W, K.cy, K.hy, K.ht, K.bulk
K.head(ml=up(.42, .55, .72, .80, .86), mw=up(1., .92, .84, .86, .88), mh=up(1., 1.0, 1.02, 1.05, 1.08), cheek=up(1.1, 1.02, .98, 1., 1.02), brow=up(.7, 1., 1.3, 1.4, 1.5), chin=up(.9, 1., 1.18, 1.28, 1.35), smile=up(9, 4, -4, -6, -8), cran=(.275, .225, .28), nose=up(1., .8, .7, .7, .7))
K.eye(at=(.155, .0, .20), size=up(.122, .112, .100, .094, .090), upper=up(58, 50, 38, 33, 29), lower=up(60, 54, 46, 44, 42), tilt=up(0, 9, 17, 20, 22), look=(.62, .04, .78))
# ---- furnace: an opening in the torso with a burning core behind stone ribs
fy = lerp(hy + .17 * ht, cy, up(.25, .45, .70, .74, .76)); fr = up(.125, .140, .175, .200, .225); o = V(0, fy, 0); front, fn_ = K.on(o, V(0, .04, 1)); core = front - V(0, 0, fr * .55); K.b.cut('chest' if big else 'spine', front - V(0, 0, fr * .18), [fr * .98, fr * 1.12, fr * .95], .025); fb = 'chest' if big else 'spine'
s_ = np.linspace(0, np.pi, 11)[:, None]; K.parts.append((sweep(core + np.c_[np.zeros(11), -np.cos(s_[:, 0]) * fr * .74, np.zeros(11)], np.r_[.05, np.sin(s_[1:-1, 0]) * .72, .05] * fr, n=22, seg=20, up=(1, 0, 0)), 3, fb, False)); K.core = core
cc = front - V(0, 0, fr * .18)
for x in (.0, .46): w = np.sqrt(1 - x * x); K.blade([cc + V(x * fr * (1 + .1 * abs(y)), y * w * fr * 1.22, fr * (.98 * np.sqrt(max(0, 1 - (y * .80) ** 2)) + .10)) for y in (1., .5, 0, -.5, -1.)], np.array([.030, .024, .021, .024, .030]) * B, .020 * B, fb, up=(1, 0, 0), n=7, mirror=x > 0)
for i in range(7): a = np.pi * (i + .5) / 7; d = V(np.sin(a), np.cos(a) * 1.10, 0); p, n_ = K.on(cc + d * fr * 1.16 - V(0, 0, fr * .6), V(0, 0, 1)); K.plate(p - n_ * .008, n_, d, fr * .62, fr * .50, fr * .22, fb, lift=.35)
# ---- volcano shoulders
v_ = up(.0, .75, 1.28, 1.55, 1.85); K.vents = []
if st > 1:
    ax = unit(V(.52, 1, -.28)); base = K.sh + V(.035, .045, -.02) * K.ht; K.lathe(base - ax * .06, ax, np.array([(.200, 0), (.170, .07), (.122, .155), (.088, .215), (.078, .232), (.060, .222), (.040, .180), (.0, .165)]) * v_, 'faR', 1, 30, .07); K.vents = [base + ax * .17 * v_]; vt = K.vents[0]
    for i in range(5): a = i * 2.51; e = V(np.cos(a), 0, np.sin(a)); K.flame(vt - ax * .03, ax + e * .30, (.26 - .03 * i) * v_, .040 * v_, 'faR', curl=(-.1, .5, -.55))
    if st > 3: ax2 = unit(V(.25, 1, -.75)); b2 = K.sh + V(-.12, .10, -.20) * K.ht; K.lathe(b2 - ax2 * .05, ax2, np.array([(.140, 0), (.115, .06), (.078, .14), (.056, .18), (.040, .172), (.0, .13)]) * v_, 'chest', 1, 26, .07); K.vents.append(b2 + ax2 * .12 * v_); [K.flame(b2 + ax2 * .12 * v_, ax2 + V(np.cos(i * 2.1), 0, np.sin(i * 2.1)) * .3, .20 * v_, .032 * v_, 'chest', curl=(0, .4, -.6)) for i in range(4)]
# ---- gauntlets: slabs of cooled rock over molten forearms and fists
el, wr, hd, f = K.elb, K.wri, K.hd, K.f; ad = unit(wr - el); r1 = np.cross(ad, V(0, 0, 1)); r1 = unit(r1); r2_ = np.cross(ad, r1)
for ring, (t, cnt, sz) in enumerate(((.24, 5, .80), (.60, 6, .95), (.98, 6, 1.05))):
    for i in range(cnt): a = (i + .5 * (ring % 2)) / cnt * 6.283; d = r1 * np.cos(a) + r2_ * np.sin(a); p, n_ = K.on(lerp(el, wr, t), d); K.plate(p - n_ * .004, n_, -ad, f * .92 * sz, f * .60 * sz, f * .20, 'fbR', lift=.42)
for d in ((0, .55, .85), (.75, .35, .35), (-.60, .45, .45), (.45, .75, -.25), (-.3, .8, -.3), (.95, -.25, .1), (.4, .1, -.95), (-.45, .0, -.9), (.0, -.05, 1.)): p, n_ = K.on(hd, V(*d)); K.plate(p - n_ * .004, n_, V(0, 1, -.35), f * .80, f * .58, f * .22, 'fcR', lift=.2)
for a, e in K.kn_: n_ = unit(V(a[0] - hd[0], .15, f * .9)); K.gem(lerp(a, e, .25) + n_ * f * .22, [f * .30, f * .34, f * .24], 'fcR', n=14); K.gem(lerp(a, e, .95) + V(0, 0, f * .16), [f * .25, f * .24, f * .20], 'fcR', n=12)
K.add_claws(up(.55, .7, .85, .95, 1.05))
# shin guards and toes of rock
for t, sz in ((.20, 1.), (.72, .85)): p, n_ = K.on(lerp(K.kn, K.hk, t), V(.25, .1, 1)); K.plate(p - n_ * .004, n_, V(0, 1, .2), f * .95 * sz, f * .62 * sz, f * .2, 'bbR', lift=.35)
p, n_ = K.on(K.ft + V(0, .06, .05), V(0, 1, .45)); K.plate(p, n_, V(0, .2, -1), f * .9, f * .7, f * .2, 'bcR', lift=.25)
# ---- obsidian mask, jaw guard and horns; the left horn is snapped off and still burning
z1 = .20 + .30 * K.ml; mk = lambda *P: [h(*q) for q in P]
if st > 1:
    K.armor(mk((0, -.055, z1 + .03), (.070, -.050, z1), (.105, -.020, z1 - .11), (.080, .040, .27), (.055, .110, .24), (0, .140, .23)), mk((0, -.01, z1 - .02), (0, .06, .29)), 'head', .045, sym=True)
    K.armor(mk((.050, .045, .27), (.110, .062, .27), (.200, .098, .20), (.275, .140, .05), (.245, .205, .0), (.075, .185, .18)), mk((.095, .085, .27), (.175, .125, .20), (.245, .155, .08)), 'head', .062)
    K.armor(mk((0, .145, .22), (.085, .195, .17), (.165, .235, .0), (.110, .240, -.16), (0, .26, -.20)), mk((0, .22, .10), (0, .26, -.06)), 'head', .060, sym=True)
    K.armor(mk((.205, -.055, .17), (.275, -.030, .04), (.270, -.12, -.06), (.215, -.225, .0), (.165, -.170, .16)), mk((.265, -.095, .06), (.25, -.16, .05)), 'head', .045); K.blade([h(.255, -.10, .02), h(.315, -.10, -.10), h(.375, -.06, -.25)], np.array([.055, .045, .005]) * H, .030 * H, 'head', up=(0, 1, 0), n=5)
    K.armor(mk((0, -.205, z1 - .02), (.075, -.205, z1 - .07), (.130, -.215, .20), (.085, -.27, .16), (0, -.275, .16)), mk((0, -.24, z1 - .05), (.06, -.25, z1 - .12)), 'jaw', .050, sym=True)
L_ = up(.25, .55, 1., 1.25, 1.5); hp = [h(.205, .165, -.03), h(.205 + .20 * L_, .185 + .03 * L_, -.05 - .02 * L_), h(.205 + .33 * L_, .20 + .20 * L_, .00 + .02 * L_), h(.205 + .33 * L_, .22 + .44 * L_, .05 + .12 * L_), h(.205 + .25 * L_, .24 + .60 * L_, .08 + .24 * L_)]; hw = np.array([.095, .088, .066, .040, .006]) * H * (.55 + .45 * L_)
if st == 1: K.hard(hp, hw, 1, 'head', n=20, seg=12)
else:
    K.blade(hp, hw, hw[0] * .80, 'head', up=(0, .3, 1), n=11, mirror=False, jit=.09); C = [q * V(-1, 1, 1) for q in hp]; q3 = lerp(C[1], C[2], .75); K.blade([C[0], lerp(C[0], C[1], .6), C[1], q3], [hw[0], hw[1] * 1.0, hw[1], hw[2] * 1.05], hw[0] * .80, 'head', up=(0, .3, 1), n=7, mirror=False, jit=.10); K.stub = q3; td = unit(q3 - C[1]); K.gem(q3 + td * .005, [hw[2] * .85, hw[2] * .6, hw[2] * .85], 'head', n=14, mirror=False, glow=1.); [K.flame(q3, td + V(np.cos(i * 2.2), .3, np.sin(i * 2.2)) * .35, .15 * L_ * H, .034 * L_, 'head', curl=(0, .6, -.4), mirror=False) for i in range(4)]
for x, zf, s2 in ((.095, .43, 1.05), (.150, .27, .72), (.15, .12, .5)):  # tusks rise from the jaw
    if st > 1: zz = .16 + zf * K.ml; y = K.my(h(0, 0, zz)[None])[0]; p, n_ = K.on(V(0, y - .030 * H, h(0, 0, zz)[2]), V(1, 0, .15)); K.hard([p - n_ * .016 * H, p + n_ * .012 * H + V(0, .035, 0) * H * s2, p + n_ * .002 * H + V(0, .100, .01) * H * s2], np.array([.026, .021, .002]) * H * s2, 2, 'jaw', n=10, seg=10)
# ---- mane of fire from crown to mid back
m = up(.36, .62, 1., 1.2, 1.45); back = [(h(0, .22, -.10), 'head', V(0, 1, -.35), .42), (h(0, .16, -.22), 'head', V(0, .75, -.8), .50), (K.nb + V(0, .06, -.12), 'neck', V(0, .75, -.8), .54), (V(0, cy + .18 * ht, -.14), 'chest', V(0, .65, -.9), .56), (V(0, cy + .02 * ht, -.20), 'chest', V(0, .45, -1), .48), (V(0, cy - .14 * ht, -.20), 'spine', V(0, .35, -1), .38)]
for i, (p, bone, d, L2) in enumerate(back):
    if st == 1 and i > 1: break
    q = K.top(p, d, .5); K.flame(q, d, L2 * m, .080 * m, bone, curl=(0, .75, .1), mirror=False, flat=.55)
    for x, k in ((.36, .82), (.72, .62)): dd = unit(d + V(x, 0, 0)); q, _ = K.on(p - d * .02, dd); K.flame(q, d + V(x * .75, 0, 0), L2 * m * k, .066 * m * (1 - .2 * x), bone, curl=(.1, .7, .1), flat=.55)
# ---- spine and tail: floating rock segments strung on molten core, flame blade at the end
T = K.tail; tw = np.interp(np.linspace(0, 1, 9), np.linspace(0, 1, 5), np.array([.15, .115, .09, .07, .05]) * up(.7, .85, 1.1, 1.25, 1.4)); C = catmull(T, 200)
for i in range(9 if st > 1 else 5):
    t = (i + .25) / 9.4; j = int(t * 199); d = unit(C[min(199, j + 2)] - C[max(0, j - 2)]); u = unit(np.cross(V(1, 0, 0), d)); bone = f'tail{min(4, int(t * 5))}'
    for a in (0., 1.0, 2.1): n_ = u * np.cos(a) + V(1, 0, 0) * np.sin(a); p, n2 = K.on(C[j], n_, .5); K.plate(p - n2 * .003, n2, d, tw[i] * 1.05, tw[i] * (.95 if a else 1.05), tw[i] * .30, bone, mirror=a > 0, lift=.55 if a == 0 else .3)
te, td = T[5], unit(T[5] - T[4]); K.blade([te - td * .06, te + td * .10 * m + V(0, .0, -.03), te + td * .32 * m + V(0, .02, -.02), te + td * .58 * m + V(0, .02, .10) * m], np.array([.05, .125, .10, .006]) * up(.6, .8, 1., 1.2, 1.4), .035 * m, 'tail4', up=(1, 0, 0), n=7, mirror=False)
for i in range(7): a = i * 2.4; o_ = V(np.cos(a) * .6, 0, 0) + unit(np.cross(td, V(1, 0, 0))) * np.sin(a); K.flame(te + td * .03, td + o_ * .45, (.40 - .02 * i) * m, .055 * m, 'tail4', curl=tuple(-o_ * .5), mirror=False)
# ---- wings: blades of black glass that hang in the air, edged with heat
ws = up(0, .42, 1., 1.3, 1.65); pv = V(.17 * W, cy + .16 * ht, -.24)
for q, c in ((-1, 'L'), (1, 'R')): mm = V(q, 1, 1); K.b.bone('wa' + c, 'chest', pv * mm); K.b.bone('wb' + c, 'wa' + c, (pv + V(.22, .16, -.08) * ws) * mm); K.b.bone('wc' + c, 'wb' + c, (pv + V(.42, .34, -.12) * ws) * mm)
if st > 1:
    for i, (a, s0, l2, w2, bone) in enumerate(((1.02, .30, 1.45, .150, 'wcR'), (.70, .30, 1.34, .150, 'wcR'), (.38, .28, 1.14, .138, 'wbR'), (.04, .26, .90, .120, 'wbR'), (-.32, .22, .66, .100, 'waR'))): d = V(np.cos(a) * .92, np.sin(a), -.42 - .06 * i); d = unit(d); b0 = pv + d * s0 * ws; e = b0 + d * l2 * ws; bd = V(.10, -.16, -.05) * ws; fu = V(-np.sin(a), np.cos(a), -.35); K.blade([b0, b0 + d * l2 * .22 * ws + bd * .15, b0 + d * l2 * .60 * ws + bd * .35, e + bd], np.array([.045, w2 * 1.15, w2 * .95, .006]) * ws, .022 * ws, bone, up=fu, n=9, jit=.06)
# ================= paint
RED, DEEP, HOT, COAL, OBS, ASH, EMB = map(hexc, ('#c92c17', '#5d0f1c', '#f06a24', '#2a1a22', '#17131d', '#b9a79c', '#ff4a08')); q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
SRC = [(core, fr * 2.1, 1.5), (h(.17, .0, .24), .075 * H, .35), (K.tail[5], .20 * m, 1.0)] + [(v, .20 * v_, .9) for v in K.vents] + [(p + d * .10, .22 * m, .55) for p, _, d, _ in back[:(2 if st == 1 else 6)]]
def skin_paint(P, N):
    q = q_(P); hd_ = (q - K.hc) / H; n1, n2 = noise3(P, 3.4, 3), noise3(P, 15., 3); ih = smooth(-.32, -.18, hd_[:, 2]) * smooth(-.36, -.24, hd_[:, 1]) * (hd_[:, 0] < .40)
    fade = lambda p, n: np.clip(smooth(.05, .5, np.maximum(np.abs(n[:, 0]), -n[:, 2])), 0, 1) * (p[:, 1] > hy * .55) * (1 - smooth(-.34, -.2, ((p - K.hc) / H)[:, 2]) * (p[:, 1] > K.hc[1] - .3 * H)); ph, pid, pe = plates(K, P, N, lambda p: np.full(len(p), .070 * B), fade, lambda p, n: np.c_[p[:, 0] * .3, -np.ones(len(p)), -.3 * np.ones(len(p))], .10)
    c = mix(RED, HOT, np.clip(smooth(.1, .9, N[:, 2]) * .50 + (n1 - .5) * .5, 0, 1)); c = mix(c, DEEP, np.clip(smooth(.1, -.7, N[:, 2]) * .8 + smooth(.5, 1., N[:, 1]) * .55 + (pid - .5) * .3 * (pid > 0), 0, 1)); c = mix(c, DEEP * .5, pe * .6)
    # ash-dipped war paint: jaw, chest chevrons, thigh bands
    y0 = (q[:, 1] - fy) / fr; chev = np.maximum(band(y0 - 1.55 - q[:, 0] / fr * .55, 0, .13), band(y0 - 2.05 - q[:, 0] / fr * .55, 0, .09)) * (N[:, 2] > .15) * (q[:, 0] < fr * 2.1) * (1 - ih) * (st > 1); th = np.maximum(band(q[:, 1] - hy * .72 - .10 * q[:, 2], 0, .018 * ht), band(q[:, 1] - hy * .82 - .10 * q[:, 2], 0, .010 * ht)) * (q[:, 0] > .10 * W) * (q[:, 1] < hy); ua = np.maximum(band(seg_d(q, K.sh, K.elb)[0], .60, .055), band(seg_d(q, K.sh, K.elb)[0], .78, .03)) * (seg_d(q, K.sh, K.elb)[1] < .2 * K.f / .15); c = mix(c, OBS * 1.4, np.clip(chev + th + ua, 0, 1) * .92)
    jaw = smooth(-.10, -.17, hd_[:, 1]) * ih; c = mix(c, DEEP * .45, ih * smooth(.02, .30, hd_[:, 2]) * (st > 1) * .85); c = mix(c, mix(ASH, hexc('#e08a55'), .5), jaw * .55 * (st < 2)); d = np.linalg.norm(q - K.ec, axis=1) / K.er; rim = smooth(1.55, 1.12, d); c = mix(c, OBS * .7, rim * .97); sl = band(hd_[:, 1] + .02 + .55 * (.20 - hd_[:, 2]), 0, .020) * (hd_[:, 2] < .20) * (hd_[:, 2] > -.10) * (hd_[:, 0] > .12) * ih; c = mix(c, OBS, sl * .9)
    tf, df = seg_d(q, el, wr); molten = np.maximum(smooth(.02, .16, tf) * (df < f * 1.25) * (q[:, 0] > el[0] - f * 1.2), smooth(f * 1.55, f * 1.3, np.linalg.norm(q - hd, axis=1)) * (q[:, 1] < wr[1])); molten = np.maximum(molten, smooth(T[0][2] + .02, T[0][2] - .10, P[:, 2]) * (q[:, 0] < .2)); fing = np.zeros(len(P))
    for a, e in K.kn_: fing = np.maximum(fing, smooth(f * .55, f * .42, seg_d(q, e, e + V(0, -f * .34, -f * .22))[1]))
    Lc, Le = lava(P, 8.); cr = smooth(.45, .75, noise3(P, 20., 3)); Lc = mix(Lc, OBS, cr * .75); Le = Le * (1 - cr * .9)[:, None]; e = Le * (molten * (1 - fing * .85))[:, None]; c = mix(c, Lc, molten); c = mix(c, OBS * 1.3, fing * molten * .9)
    ins = smooth(1.12, 1.0, np.linalg.norm((P - (front - V(0, 0, fr * .18))) / V(fr * .98, fr * 1.12, fr * .95), axis=1)) * (P[:, 2] > core[2] - fr); lc, le = lava(P, 16.); c = mix(c, lc, ins); e = mix(e, le * 1.2, ins); rimf = band(np.linalg.norm((P - front) * V(1, .88, .3), axis=1), fr * 1.12, fr * .10) * (P[:, 2] > 0) * (1 - ins); c = mix(c, OBS, rimf * .9)
    if K.my is not None: mth = smooth(.030, .012, np.abs(P[:, 1] - K.my(P)) / H) * (np.abs(N[:, 1]) > .75) * (hd_[:, 2] > .02) * ih * (hd_[:, 0] < .17); c = mix(c, hexc('#5c0d14'), mth); e = mix(e, np.tile(EMB * .55, (len(P), 1)), mth)
    feet = smooth(hy * .34, hy * .16, P[:, 1]) * (1 - molten); c = mix(c, OBS * 1.5, feet * .92); sp = spill(P, N, SRC); sp += spill(q, q_(N), SRC[3:3 + len(K.vents)]) * 0; e = e + (c * .8 + EMB * .35) * V(1., .50, .16) * (sp * .62 * (1 - molten) * (1 - ins))[:, None]
    return c * (.88 + .24 * n2)[:, None], ph * (1 - molten) + grain(P, .0009) + (molten * (noise3(P, 24., 3) - .5) * .010), np.clip(.62 + .12 * (n2 - .5) - .12 * (ph > .003) - .2 * rim, .3, .9), e
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 22., 4), noise3(P, 90., 3)
    if k == 6:
        gl = s > 1.5; edge = smooth(.0060 * B, .0010, ed + (n2 - .5) * .004); c = mix(OBS * .8, hexc('#352a3e'), smooth(.1, .95, N[:, 1] * .6 + n * .6)); c = mix(c, hexc('#8d7f98'), edge * .55); r_ = np.linalg.norm(q_(P) - pv, axis=1) / max(ws, .01); wing = (P[:, 2] < -.22) & (r_ > .2) & (np.abs(P[:, 0]) > .17 * W + .16 * ws) & (P[:, 1] > cy - .75 * ws) & (ws > 0); q = noise3(P, 9., 3)
        hot = np.where(wing, smooth(.30 + .30 * (q - .5), .02, s) * smooth(1.9, .9, r_) + smooth(.55, .30, r_ + (q - .5) * .2) * .9, 0)
        cr = smooth(.050, .0, np.abs(noise3(P, 6.5, 3) - .5)) * smooth(.45, .65, noise3(P + 5, 3.5, 2)); hot = np.clip(np.maximum(hot, cr * .8 * (~wing | (q > .55))), 0, 1.3); hot = np.where(gl, 1.1 * (.6 + .7 * n), hot); hc = mix(EMB, hexc('#ffc02e'), smooth(.55, 1.2, hot)); c = mix(c, hc, np.clip(hot, 0, 1)); sp = spill(P, N, SRC); return c, (n2 - .5) * .0012 - cr * .002, .20 + .28 * n + .2 * edge, hc * (hot * 1.15)[:, None] + V(1., .32, .06) * (sp * .30)[:, None]
    if k == 1:
        fl = smooth(.035, .0, np.abs(noise3(P * V(1, .45, 1), 11., 3) - .5)) * smooth(.12, .5, s); cr = smooth(.60, .68, s); c = mix(OBS * 1.3, hexc('#54404a'), n); c = mix(c, hexc('#8a2a14'), smooth(.42, .58, s) * .7); hot = np.clip(np.maximum(fl, cr), 0, 1); hc = mix(EMB, hexc('#ffc93a'), smooth(.66, .9, s)); c = mix(c, hc, hot); return c, (n - .5) * .012 + (n2 - .5) * .003 - fl * .004, .75 - .2 * n, hc * (hot * 1.15)[:, None] + EMB * (smooth(.40, .6, s) * .25)[:, None]
    if k == 2: c = mix(hexc('#8d7a6c'), hexc('#fff0d2'), smooth(0, .55, s)); return c * (.85 + .3 * n)[:, None], (n - .5) * .0015, .34 + n * .1, c * 0
    c = mix(hexc('#ffb51c'), hexc('#ff4a04'), smooth(.02, .38, s)); c = mix(c, hexc('#c4140a'), smooth(.36, .74, s)); c = mix(c, hexc('#4a0818'), smooth(.74, 1., s)); return c * .8, (n - .5) * .006, .6 + n * 0, c * (.62 + .30 * n)[:, None]
K.finish(out, skin_paint, hard_paint, None, dict(top='#ff5204', low='#ffd23a', ring='#6a1204', white='#2a0a08', slit=up(.36, .26, .15, .13, .12), tall=.70, iris=up(.76, .84, .95, .95, .95), glow=1.0), tex, tris=int(up(16000, 20000, 26000, 28000, 30000)))
