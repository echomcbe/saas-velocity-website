"""Fire line: the kiln-born. A black beast in cracked white porcelain, mended with molten gold.
1: cub in a cap of its own eggshell. 2: lean hunter in a half mask. 3: winged, full mask. 4: mask cracking. 5: mask shattered, fire loose. fire.py out.glb stage [tex]"""
from kit import *
out, st, tex = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1024
K = Kit(st + 60); up = lambda *a: float(np.interp(st, [1, 2, 3, 4, 5], a)); LG, G, L = up(.34, .78, 1.02, 1.14, 1.28), up(.19, .205, .300, .340, .385), up(.20, .37, .48, .54, .61); hz = -L; tl = up(.42, 1.05, 1.22, 1.4, 1.6)
T = [V(0, LG + .08, hz - G * .72), V(0, LG + .04, hz - G * .72 - .28 * tl), V(0, LG - .10, hz - G * .72 - .60 * tl), V(0, LG - .10, hz - G * .72 - .94 * tl), V(0, LG + .12 * tl, hz - G * .72 - 1.20 * tl), V(0, LG + .44 * tl, hz - G * .72 - 1.28 * tl)]
K.quad(leg=LG, L=L, G=G, H=up(.98, .74, .82, .90, 1.0), N=up(.12, .92, 1.10, 1.2, 1.3), limb=up(.60, .60, .84, .97, 1.12), paw=up(.70, .74, 1.0, 1.14, 1.3), chest=up(1.1, 1.2, 1.32, 1.34, 1.36), tail=T, tr=np.array([.095, .072, .058, .046, .032]) * up(.8, .85, 1., 1.12, 1.25), waist=up(1.05, .80, .78, .77, .76), tuck=up(-.05, .24, .22, .22, .22), hump=up(0, .5, 1.1, 1.2, 1.3))
H, h, nb, hc = K.H, K.h, K.nb, K.hc; m = up(.42, .66, 1., 1.18, 1.4)
K.head(ml=up(.36, .66, .74, .76, .78), mw=up(.80, .60, .58, .60, .62), mh=up(.95, .92, .96, 1., 1.02), cheek=up(1.05, .82, .76, .78, .80), brow=up(.6, .8, .8, .8, .8), chin=up(.9, 1., 1.22, 1.28, 1.35), smile=up(9, 5, 0, -2, -4), cran=(.238, .225, .280), nose=.6); z1 = .20 + .30 * K.ml; Ah = K.b.arrays()
K.eye(at=(.140, .018, .205), look=(.60, .03, .80), size=up(.112, .090, .090, .092, .096), upper=up(66, 52, 48, 50, 56), lower=up(62, 54, 50, 52, 56), tilt=up(4, 22, 27, 27, 27), bulge=.80)
K.add_claws(up(.42, .8, 1.0, 1.15, 1.35))
# ================= the mask
hp = lambda q, a, b_, ra, rb, k=.03: q.cap('head', h(*a), h(*b_), ra * H, rb * H, k * H)
def slit(q, w=.112, t=.027): q.cut('head', K.ec + K.eR[:, 2] * .05 * H, np.array([w, t, .20]) * H, .004 * H, K.eR)
def full_mask(q):
    c = up(0, .75, 1., 1.14, 1.3); hp(q, (0, .085, .27), (0, -.015, z1), .080, .058); hp(q, (0, -.020, z1 + .01), (0, -.125, z1 + .060), .054, .010, .025)
    hp(q, (.035, .060, .360), (.215, .172, .150), .040, .050, .03); hp(q, (.185, .175, .140), (.185 + .17 * c, .175 + .34 * c, .10 - .40 * c), .060, .004, .03); hp(q, (.120, .215, .09), (.120 + .05 * c, .215 + .46 * c, .05 - .34 * c), .050, .003, .03); hp(q, (0, .215, .13), (0, .215 + .26 * c, .10 - .26 * c), .046, .003, .03)
    hp(q, (.225, -.030, .03), (.225 + .20 * c, -.030 + .07 * c, .03 - .32 * c), .054, .004, .03); hp(q, (.205, -.120, .04), (.205 + .12 * c, -.120 - .10 * c, .04 - .24 * c), .042, .003, .03); slit(q); q.cut('head', h(.045, -.030, z1 + .045), np.array([.010, .020, .040]) * H, .004 * H, rot(0, -25, 30))
OUT = [(z1 + .12, -.150), (z1 + .02, -.120), (.34, -.098), (.24, -.118), (.13, -.175), (.02, -.205), (-.06, -.150), (-.12, -.060), (-.13, .020), (-.02, .060), (.05, .085), (-.02, .150), (-.16, .230), (-.20, .330), (.10, .380), (z1 + .15, .20)]
def out3(P): l = (P - hc) / H; return np.maximum(poly(l[:, 2], l[:, 1], OUT), -.02 - l[:, 2] * 0 - .25) * H
def outh(P): l = (P - hc) / H; return poly(l[:, 2], l[:, 1], [(z1 - .02, .10), (z1 - .02, -.045), (.36, -.010), (.27, .002), (.12, .030), (-.02, .080), (-.14, .20), (-.12, .34), (.2, .34)]) * H
def brk(P):  # chips: the left cheek has been knocked away, a bite is missing from the right brow
    d = [np.linalg.norm((P - h(-.270, -.150, .02)) / (V(.12, .085, .12) * H), axis=1) - 1, np.linalg.norm((P - h(.235, .275, -.02)) / (V(.050, .040, .040) * H), axis=1) - 1, np.linalg.norm((P - h(-.04, .33, .02)) / (V(.05, .07, .05) * H), axis=1) - 1]; return np.min(d, 0) * .06 * H + (noise3(P, 38. / H, 3) - .5) * .024 * H
def half_mask(q): hp(q, (0, .085, .27), (0, -.005, z1 - .03), .070, .044); hp(q, (.035, .060, .350), (.205, .165, .140), .034, .044, .03); hp(q, (.180, .170, .120), (.285, .400, -.14), .052, .004, .03); slit(q, .108, .036)
def cap_shell(q): q.ell('head', h(0, .030, -.015), np.array([.300, .275, .325]) * H, .05 * H)
def cap_cut(P):  # jagged rim of a broken egg
    a = np.arctan2(P[:, 0], (P - hc)[:, 2]); zig = .045 * np.abs(((a / 6.283 * 9) % 1.) - .5) * 4 - .045; return ((P - hc) / H)[:, 1] - .125 - zig + .16 * ((P - hc) / H)[:, 2] * 0 - .05 * (((P - hc) / H)[:, 2] > .1) * 0
if st == 1: K.shell(cap_shell, 'head', lambda P: np.minimum(cap_cut(P) * H, np.linalg.norm((P - h(.02, .27, .05)) / (V(.075, .08, .075) * H), axis=1) * .05 - .05), res=.007, tris=3500, under=Ah)
elif st == 5:
    fc = lambda P: (cracks(P, .150 * H, 77, .35, .05)[2] - .085) * .10 * H
    v = K.shell(full_mask, 'head', lambda P: np.minimum(brk(P), fc(P)), res=.0065, tris=15000, under=Ah, skinned=(.030 * H, out3, .02)); from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    (vv, ff, sl_), mt_, bo_, mi_ = K.parts[-1]; nc, lab = connected_components(coo_matrix((np.ones(len(ff) * 2), (np.r_[ff[:, 0], ff[:, 1]], np.r_[ff[:, 1], ff[:, 2]])), (len(vv), len(vv)))); 
    for q in range(nc):
        w_ = lab == q; ce_ = vv[w_].mean(0); l_ = (ce_ - hc) / H; o_ = unit(l_ * V(1.1, 1., .7) + V(0, .12, .10)); far = np.clip(np.abs(l_[0]) * .30 + max(0, l_[1]) * .34 + .022, .02, .20); 
        if w_.sum() < 40: far += .10
        R_ = rot(*(K.r.normal(size=3) * 9 * min(1, far * 8))); vv[w_] = (vv[w_] - ce_) @ R_.T + ce_ + o_ * far * H
    K.parts[-1] = ((vv, ff, sl_), mt_, bo_, mi_)
elif st == 2: K.shell(half_mask, 'head', None, res=.0055, tris=5000, under=Ah, skinned=(.020 * H, outh, .02))
else: K.shell(full_mask, 'head', brk, res=.0060, tris=11000, under=Ah, skinned=(.026 * H, out3, .02))
# ---- porcelain armour: shoulder, haunch, shins
if st > 1:
    fx, bx = G * .84, G * .80; a_ = up(0, .72, 1., 1.05, 1.1)
    A0 = K.b.arrays()
    def pauld(q): q.cap('faR', [fx * 1.12, LG + .13 * m, L * .72], [fx * 1.30 + .03, LG + .34 * m, L * .20], .058 * m * a_, .003, .03); q.cap('faR', [fx * 1.22, LG + .01, L * .66], [fx * 1.42, LG + .09 * m, L * .12], .054 * m * a_, .003, .03); q.cap('faR', [fx * 1.18, LG - .10 * m, L * .66], [fx * 1.34, LG - .14 * m, L * .20], .042 * m * a_, .003, .03)
    K.shell(pauld, 'faR', None, mirror=True, tris=2800, res=.0075, under=A0, skinned=(.022 * m, lambda P: np.maximum(poly((P[:, 2] - L * .78) / m, (P[:, 1] - LG) / m, [(.17, .10), (.06, .22), (-.10, .20), (-.17, .10), (-.10, .02), (-.15, -.08), (-.04, -.12), (.02, -.25), (.10, -.12), (.17, -.04)]) * m, G * .45 - P[:, 0]), .03), box=(V(0, LG - .3 * m, L * .4), V(G * 1.6, LG + .3 * m, L * 1.3)))
    def shin(q): q.cap('fbR', [fx + .01, LG * .50, L * .78 + .045 * m], [fx + .012, LG * .22, L * .78 + .085 * m], .070 * m * K.r.uniform(.98, 1.), .070 * m, .03); q.cap('fbR', [fx + .01, LG * .50, L * .78 + .05 * m], [fx + .03, LG * .66, L * .78 + .03 * m], .055 * m, .006, .03)
    K.shell(shin, 'fbR', None, mirror=True, tris=1100, res=.0075)
    if st > 2:
        def haunch(q): q.cap('baR', [bx * 1.12, LG + .10 * m, hz - .08], [bx * 1.36, LG + .24 * m, hz - .44 * m], .052 * m, .003, .03); q.cap('baR', [bx * 1.16, LG - .02 * m, hz - .10], [bx * 1.42, LG + .02 * m, hz - .40 * m], .044 * m, .003, .03)
        K.shell(haunch, 'baR', None, mirror=True, tris=2200, res=.0075, under=A0, skinned=(.020 * m, lambda P: np.maximum(poly((P[:, 2] - hz) / m, (P[:, 1] - LG) / m, [(.17, .06), (.06, .18), (-.12, .16), (-.20, .06), (-.12, -.02), (-.16, -.12), (-.02, -.14), (.05, -.28), (.12, -.12)]) * m, G * .40 - P[:, 0]), .03), box=(V(0, LG - .35 * m, hz - .3 * m), V(G * 1.6, LG + .3 * m, hz + .3 * m)))
        K.crest([V(0, LG + G * .8, L * .3), V(0, LG + G * .7, 0), V(0, LG + G * .6, hz), T[1], T[2], T[3], T[4]], 13, lambda t: .125 * m * (1 - .62 * t), 7, .9, .40)
# fangs
for z, L2, w in (((.42, .045, .7),) if st == 1 else ((.36, .115, 1.), (.22, .060, .8))):
    zz = .16 + z * K.ml; y = K.my(h(0, 0, zz)[None])[0]; p, nn = K.on(V(0, y + .024 * H, h(0, 0, zz)[2]), V(1, 0, 0)); K.hard([p - nn * .010 * H, p + nn * .014 * H - V(0, L2 * .45, 0) * H, p + nn * .006 * H - V(0, L2, .008) * H], np.array([.0165, .0135, .001]) * H * w, 2, 'head', n=9, seg=10)
if st > 1:
    for z, L2 in ((.44, .085), (.30, .050)): zz = .16 + z * K.ml; y = K.my(h(0, 0, zz)[None])[0]; p, nn = K.on(V(0, y - .026 * H, h(0, 0, zz)[2]), V(1, 0, 0)); K.hard([p - nn * .014 * H, p + nn * .006 * H + V(0, L2 * .45, 0) * H, p + nn * .000 * H + V(0, L2, 0) * H], np.array([.0145, .0120, .001]) * H, 2, 'jaw', n=9, seg=10)
# ================= wildfire mane: a few big shapes, not many small ones
AX = catmull([V(0, LG + G * .30, L * .62), V(0, LG + G * .75, L * .98), lerp(nb, hc, .45), hc + V(0, -.02, -.12) * H], 60)
def lick(t, a, L2, w, d, bone, mir=True, curl=(0, .35, -.1), wave=.20): n_ = V(np.sin(a), np.cos(a), 0); p, _ = K.on(AX[int(t * 59)], n_, 1.); K.flame(p - n_ * .02, d, L2 * m, w * m, bone, curl=curl, mirror=mir, wave=wave, flat=.34, n=15, up=n_)
if st == 1:
    for x, L2 in ((0, .26), (.05, .18), (-.05, .16)): K.flame(h(.02 + x, .20, .05), V(x * 3, 1, -.35), L2, .046, 'head', curl=(0, .1, .4), mirror=False, flat=.6)
else:
    k3 = 1. if st > 2 else .62
    for t, a, L2, w, d, b_ in ((1., 0, .74, .120, V(0, .80, -.75), 'head'), (.80, 0, .86, .135, V(0, .52, -.95), 'neck'), (.55, 0, .80, .130, V(0, .34, -1.), 'neck'), (.28, 0, .66, .115, V(0, .22, -1.), 'chest')): lick(t, a, L2 * k3, w * k3, d, b_, False)
    for t, a, L2, w, d, b_ in ((1., .62, .74, .115, V(.42, .66, -.80), 'head'), (.96, 1.25, .66, .105, V(.66, .16, -.90), 'head'), (.80, .75, .90, .135, V(.44, .38, -1.), 'neck'), (.76, 1.55, .74, .120, V(.66, -.12, -.90), 'neck'), (.50, .80, .92, .140, V(.42, .22, -1.), 'chest'), (.56, 1.90, .62, .115, V(.52, -.48, -.70), 'neck'), (.74, 2.45, .46, .085, V(.26, -.80, -.40), 'neck'), (.46, 2.50, .54, .100, V(.20, -.95, -.22), 'neck'), (.30, .85, .74, .125, V(.44, .16, -1.), 'chest')): st == 2 and a > 1.6 or lick(t, a, L2 * k3, w * k3, d, b_, True, curl=(0, .30, -.1) if a < 1.6 else (0, .22, -.35))
    if st > 2: lick(.60, np.pi, .56, .110, V(0, -.95, .05), 'neck', False, (0, .15, .35)); lick(.85, np.pi, .40, .080, V(0, -.95, -.10), 'neck', False, (0, .1, .3))
# tail: bare whip ending in one big flame held in a broken porcelain cup
td = unit(T[5] - T[4]); f_ = up(.55, .7, 1., 1.15, 1.35); K.lathe(T[5] - td * .07 * f_, td, np.array([(.030, 0), (.062, .035), (.078, .085), (.070, .130), (.060, .128), (.050, .080), (.0, .055)]) * f_, 'tail4', 7, 26, .05, False, 5)
for i in range(6): a = i * 2.4; o_ = V(np.cos(a), 0, 0) + unit(np.cross(td, V(1, 0, 0))) * np.sin(a); K.flame(T[5] - td * .02, td + o_ * (.26 if i else 0), (.58 - .05 * i) * f_, (.080 if i == 0 else .060) * f_, 'tail4', curl=tuple(-o_ * .30 + td * .1), mirror=False, flat=.6)
# ================= wings: porcelain bones, ember glass between them
if st > 2:
    ws = up(0, 0, 1.30, 1.62, 2.05); wt = .45 + .5 * ws; so = V(G * .50, LG + G * 1.05, L * .42); el = so + V(.40, .56, -.22) * ws; wr = el + V(.40, .40, .26) * ws
    for q, c in ((-1, 'L'), (1, 'R')): K.b.bone('wa' + c, 'chest', so * V(q, 1, 1)); K.b.bone('wb' + c, 'wa' + c, el * V(q, 1, 1)); K.b.bone('wc' + c, 'wb' + c, wr * V(q, 1, 1))
    K.b.cap('waR', so - V(.05, .10, 0), el, .086 * wt, .046 * wt, .07); K.b.ell('wbR', el, [.052 * wt] * 3, .03); K.b.cap('wbR', el, wr, .044 * wt, .032 * wt, .03); K.b.ell('wcR', wr, [.042 * wt] * 3, .03)
    F = [[wr, wr + V(.64, .36, -.10) * ws, wr + V(1.34, .26, -.48) * ws], [wr, wr + V(.60, .12, -.42) * ws, wr + V(1.10, -.22, -1.04) * ws], [wr, wr + V(.34, -.04, -.58) * ws, wr + V(.60, -.56, -1.32) * ws], [wr, wr + V(.04, -.14, -.58) * ws, wr + V(.06, -.78, -1.26) * ws], [el, el + V(-.04, -.26, -.46) * ws, el + V(-.06, -.80, -.92) * ws], [so + V(0, -.04, -.04), so + V(.02, -.10, -.34) * ws, so + V(.0, -.20, -.66) * ws]]; K.sheet(F, ['wcR', 'wcR', 'wcR', 'wcR', 'wbR', 'chest'], .08, .27, 0, 26, 8)
    for q, b_ in zip(F[:5], ('wcR',) * 4 + ('wbR',)): K.hard(q, np.array([.036, .024, .005]) * wt, 7, b_, n=20, seg=8)
    K.hard([wr + V(0, .02, 0) * ws, wr + V(.0, .16, .08) * ws, wr + V(-.03, .24, .24) * ws], np.array([.040, .028, .003]) * wt, 7, 'wcR', n=12, seg=10)
    ax_ = unit(wr - el); g_ = unit(V(.1, .75, .65) - ax_ * np.dot(ax_, V(.1, .75, .65)))
    K.shell(lambda q: q.cap('wbR', el + V(0, .02, .01) * ws, el + V(-.10, .20, -.05) * ws, .044 * wt, .003, .02), 'wbR', None, mirror=True, tris=1800, res=.008, skinned=(.011 * wt, lambda P: np.maximum(np.maximum(.004 - (P - el) @ g_, -.03 - (P - el) @ ax_), (P - el) @ ax_ - np.linalg.norm(wr - el) * .96)), box=(np.minimum(el, wr) - .1, np.maximum(el, wr) + .1))
# ================= paint
COAL, INK, SOOT, IVORY, WARM, GOLD, EMB, RED = map(hexc, ('#23222d', '#0e0d14', '#4a4757', '#f6efe2', '#d9c3a4', '#ffb42e', '#ff5206', '#a81a08')); q_ = lambda P: np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); lit = up(.55, .7, .85, 1.2, 1.5)
def flow(p, n): leg_ = smooth(LG * .85, LG * .55, p[:, 1]); return np.c_[np.sign(p[:, 0]) * .10, -.22 - 1.6 * leg_, -np.ones(len(p)) * (1 - .75 * leg_)]
def skin_paint(P, N):
    q = q_(P); hd_ = (q - hc) / H; n1, n2 = noise3(P, 3.6, 3), noise3(P, 16., 3); ih = smooth(-.34, -.2, hd_[:, 2]) * smooth(-.40, -.26, hd_[:, 1]); size = lambda p: .058 * (.5 + .5 * m) * np.where(p[:, 1] < LG * .5, .75, 1.); fh, fid, fe = fur(K, P, N, size, flow, 1 - .75 * ih, .085)
    c = mix(COAL, SOOT, np.clip(smooth(.3, -.7, N[:, 1]) * .55 + (n1 - .5) * .35, 0, 1)); c = mix(c, INK, smooth(.35, .95, N[:, 1]) * .55); c = c * (1 + (fid - .5) * .40)[:, None]; c = mix(c, INK * .6, fe * .60)
    d = np.linalg.norm(q - K.ec, axis=1) / K.er; c = mix(c, INK * .35, smooth(2.6, 1.3, d) * ih); Lc, Le = lava(P, 13.); face = ih * smooth(-.18, .05, hd_[:, 2]) * smooth(-.20, -.10, hd_[:, 1]) * (st == 5) * (1 - smooth(1.5, 1.1, d)); c = mix(c, Lc, face)
    # molten seams run out from under the armour, across ribs and legs
    ck, _, ce = cracks(P * V(1, 1, .8), .23 * m, 3, .5, .040); reach = np.maximum(smooth(1.55, .75, np.linalg.norm((q - V(G * .9, LG, L * .75)) / (V(.3, .34, .36) * m), axis=1)), smooth(1.45, .75, np.linalg.norm((q - V(G * .9, LG - .02, hz)) / (V(.3, .32, .32) * m), axis=1))) * (st > 1); neck = smooth(.05, -.05, hd_[:, 1] + .30) * 0; hot = np.clip(ck * reach, 0, 1) * (np.abs(N[:, 0]) > .2)
    paws = smooth(LG * .20, LG * .03, P[:, 1] + (n2 - .5) * .05); pk, _, _ = cracks(P, .075 * m, 5, .4, .10); hot = np.maximum(hot, pk * paws * (st > 1)); c = mix(c, INK, paws * .6); hc_ = mix(EMB, GOLD, smooth(.3, 1., hot * (.5 + n2))); c = mix(c, hc_, hot); e = hc_ * (hot * lit)[:, None] + Le * (face * .9)[:, None]
    ins = smooth(.030, .010, np.abs(P[:, 1] - K.my(P)) / H) * (np.abs(N[:, 1]) > .8) * (hd_[:, 2] > .02) * ih * (hd_[:, 0] < .15); c = mix(c, RED, ins); e = mix(e, np.tile(EMB * .6 * lit, (len(P), 1)), ins * (st > 2)); sp = spill(P, N, [(T[5], .28 * f_, .8), (hc + V(0, .06, -.26) * H, .20 * m, .5), (lerp(nb, hc, .3) + V(0, .1, -.16), .26 * m, .5)]); e = e + EMB * (sp * .22)[:, None]
    return c, fh * (1 - hot) - hot * .003 + grain(P, .0007), np.clip(.66 - .10 * (fid - .5) - .2 * ins, .25, .9), e
def glaze(P, N, cell=.17):
    """Porcelain: warm white, faint crazing under the glaze, breaks filled with molten gold."""
    n, n2 = noise3(P, 6., 3), noise3(P, 60., 2); ck, cid, ce = cracks(P, cell * (.55 + .45 * m), 11, .42, up(.040, .042, .048, .070, .100)); keep = smooth(.34, .56, noise3(P + 3, 2.6 / m, 2) + up(.02, .05, .10, .20, .4)); ck = ck * keep; fine, _, _ = cracks(P, cell * .30, 23, .3, .022); fine = fine * smooth(.5, .7, n)
    c = mix(IVORY, WARM, np.clip(smooth(.2, -.8, N[:, 1]) * .5 + (n - .5) * .5, 0, 1)) * (.97 + .06 * (cid > .5))[:, None]; c = mix(c, hexc('#8a6a50'), fine * .35); c = mix(c, hexc('#5a3322'), smooth(.16, .04, ce) * keep * .55); hc_ = mix(EMB, hexc('#ff9a12'), smooth(.45, 1., ck * (.5 + .8 * n))); c = mix(c, hc_ * .8, ck); return c, ck * .0035 - fine * .0006 + (n2 - .5) * .0003, .20 + .10 * n + .15 * fine, hc_ * (ck * lit)[:, None], ck
def hard_paint(k, P, s, N, ed):
    n = noise3(P, 24., 3)
    if k == 7:
        c, h_, ro, e, ck = glaze(P, N); q = q_(P); hd_ = (q - hc) / H; ih = (hd_[:, 2] > -.5) & (P[:, 1] > hc[1] - .4 * H) & (np.abs(P[:, 0]) < .5 * H)
        l_ = (q - K.ec) @ K.eR / H; rim = smooth(1.75, 1.20, np.hypot(l_[:, 0] / .112, l_[:, 1] / .030)) * (l_[:, 2] > -.02) * ih * (st > 1); c = mix(c, INK * .6, rim); e = e * (1 - rim)[:, None]; ck = ck * (1 - rim)
        if st > 1:  # painted markings: ember brow sweep, cheek strokes, one drop on the forehead
            a = band(hd_[:, 1] - .092 - .60 * (hd_[:, 0] - .10), 0, .013 * smooth(.02, .08, hd_[:, 0]) * smooth(.27, .18, hd_[:, 0]) + 1e-4, .3) * (hd_[:, 2] > .08); b_ = np.max([band(hd_[:, 1] + .062 + .040 * j - .10 * (.20 - hd_[:, 2]), 0, .0085 * smooth(-.16, .06, hd_[:, 2]) * smooth(.30 - .05 * j, .20 - .05 * j, hd_[:, 2]) + 1e-4, .3) for j in range(3)], 0) * (hd_[:, 0] > .13); dr = smooth(1.1, .8, np.linalg.norm(np.c_[hd_[:, 0] / (.026 * smooth(.30, .12, hd_[:, 1]) + .003), (hd_[:, 1] - .175) / .070], axis=1)) * (hd_[:, 2] > .05); mk = np.clip(np.maximum(np.maximum(a, b_), dr), 0, 1) * ih * (1 - ck); c = mix(c, RED * 1.15, mk * .95 * (1 - rim)); tip = smooth(.26, .46, hd_[:, 1]) * ih; c = mix(c, INK * 1.2, tip * .0)
        return c, h_, ro, e
    if k == 2: return mix(WARM, IVORY, smooth(0, .5, s)), n * 0, .24 + n * .05, np.zeros((len(P), 3))
    if k == 3: c = mix(hexc('#ffc63a'), hexc('#ff9410'), smooth(.0, .22, s)); c = mix(c, hexc('#ff4a04'), smooth(.20, .52, s)); c = mix(c, hexc('#8e1206'), smooth(.52, .78, s)); c = mix(c, INK * 1.3, smooth(.76, 1., s)); g = 1 - smooth(.55, .95, s); return c * .8, (n - .5) * .004 + np.sin(s * 9 + n * 4) * .001, .6 + n * 0, c * V(1, .82, .7) * (g * (.46 + .3 * n))[:, None]
    return np.tile(INK, (len(P), 1)), n * 0, .5 + n * 0, np.zeros((len(P), 3))
def sheet_paint(r, u, t, n, P):
    fr_ = (u * n) % 1.; mid = np.sin(np.pi * fr_); q, w = noise3(P, 4.2, 4), noise3(P, 60., 3); ck, cid, ce = cracks(P, .20 * m, 31, .35, .05); a = np.clip(t * 1.05 + (q - .5) * .30, 0, 1.1); c = mix(INK, hexc('#3b0d10'), smooth(.02, .30, a)); c = mix(c, hexc('#c23a08'), smooth(.25, .62, a) * (.5 + .5 * cid)); c = mix(c, GOLD, smooth(.58, 1.0, a) * (.25 + .75 * cid)); c = mix(c, INK, ck * .85); c = mix(c, INK, (1 - smooth(.0, .16, mid)) * .7); return c * (.92 + .16 * w)[:, None], -ck * .002, .34 + .16 * w + .3 * ck, EMB * (smooth(.45, 1.05, a) * (.3 + .7 * cid) * (1 - ck) * .22)[:, None]
K.finish(out, skin_paint, hard_paint, sheet_paint, dict(top='#ff6a08', low='#ffc02a', ring='#3a0a04', white='#0d0608', slit=up(.34, .13, .10, .08, .06), tall=up(.60, .72, .8, .8, .8), iris=up(.80, .90, .96, .97, .98), glow=up(.6, .9, 1., 1.3, 1.6), shine=up(1., .35, 0, 0, 0)), tex, tris=int(up(13000, 18000, 24000, 26000, 28000)))
