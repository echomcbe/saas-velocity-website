"""ICE 3, STAGE 2. ANTARQUIRE, half chick, half knight. Colours, eyes, ice, bill and blades come from ice_03.py, the down from ice_01.py.
Power: the sun at his throat has come half out of the down, and where the down has fallen the light of the night already shines through him.
ONE IDEA: he is moulting into a knight. Above he is already smooth and dark, below he still wears the trousers of a child, and he holds his new blades away from him as if they were borrowed.
THE MARK that goes through all three stages: the low sun at the throat and the ring it draws. Antarchick hides the sun in his down, here it is half out and draws half a ring, tilted and broken off; Antarchon wears both whole.
WHAT IS HALF GROWN: thin neck, big feet, blades too long for the arms, two plumes instead of a crest, one plate on each shoulder that will not sit straight.
SHAPE MOTIF: the long shield, just begun, against the round of the down. OUTLINE: a thin T on a round ball of fluff."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader
use, cat, kid = reader('ice_03'), reader('ice_01'), reader('ice_03_s1')
exec(use('import sys', 'K = Night(', ("['#0b3444', '#b0506e', '#ff8f86', '#ffb04a', '#ffe08a']", "['#0b3444', '#14485a', '#7a6a4a', '#f0a24a', '#ffcf7a']")))
FURV = []; WHITE = X_('#fbfcff'); exec(cat('def soft_normals', 'class Snow')); exec(kid('class Chick', 'K = Chick('))
K = Chick('ice_03_s2'); b = K.b; B = b.bone; K.alive = .30; K.shade = (.44, .48, .80)
exec(use('def pal(', '# ================= body')); pal('down', 'down'); K.pals['down']['fur'] = 'coat'
# ================= body: y, z, half width, half depth
ST = np.array([(.085, -.015, .062, .068), (.150, -.015, .104, .108), (.250, -.012, .168, .172), (.380, -.004, .198, .200), (.520, .008, .192, .194), (.660, .022, .176, .176), (.790, .034, .204, .190), (.885, .032, .196, .174), (.955, .018, .158, .146), (1.015, .006, .118, .122), (1.075, .010, .098, .108), (1.150, .026, .094, .108)])
q_ = np.linspace(0, len(ST) - 1, 500); SY, SZ, SW, SD = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; aty = lambda y, A_: np.interp(y, SY, A_)
K.H = H = .84; HC = K.hc = V(0, 1.240, .040); K.S, K.L, K.G, K.leg = .85, .2, .2, .3; K.nk = [V(0, .985, .010), V(0, 1.090, .012)]; K.nb = K.nk[0]; h = K.h
TP = catmull([V(0, .24, -.15), V(0, .15, -.25), V(0, .105, -.36), V(0, .10, -.47)], 41); K.tail = [TP[0], TP[-1]]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .30, .0]); B('spine', 'hips', [0, .52, .01]); B('chest', 'spine', [0, .73, .025]); B('neck', 'chest', K.nk[0]); B('head', 'neck', V(0, 1.130, .015)); B('jaw', 'head', V(0, 1.190, .10)); B('tail0', 'hips', TP[0]); B('tail1', 'tail0', TP[20])
FA = [V(.180, .860, .015), V(.330, .690, .015), V(.430, .500, .040)]; LG = [V(.066, .180, -.003), V(.084, .110, .024), V(.090, .048, .004)]
for q, par, j in zip('abc', ('chest', 'wa', 'wb'), FA): K.pair('w' + q, par, j)
for q, par, j in zip('abc', ('hips', 'ba', 'bb'), LG): K.pair('b' + q, par, j)
g_ = np.linspace(0, 499, 40).astype(int)
for a, c in zip(g_[:-1], g_[1:]): y = (SY[a] + SY[c]) / 2; bn = 'hips' if y < .42 else 'spine' if y < .63 else 'chest' if y < .97 else 'neck'; b.slab(bn, V(0, SY[a], SZ[a]), V(0, SY[c], SZ[c]), SW[a], SW[c], V(0, 0, 1), float((SD[a] + SD[c]) / (SW[a] + SW[c])), .035)
b.ell('chest', (.130, .860, .010), (.085, .080, .092), .06); b.cap('waR', FA[0], lerp(FA[0], FA[1], .35), .066, .048, .06); b.cap('hips', TP[0], TP[-1], .055, .010, .05)
exec(kid("b.cap('baR'", '# ================= head'))
# ================= head: the chick's cheeks under the first smooth feathers of the knight
c_, e_ = K._c, K._e; K.nz = .42
e_('head', (0, .022, -.016), (.166, .162, .184), .05); e_('head', (0, .058, .080), (.112, .098, .110), .06); e_('head', (.080, -.056, .060), (.080, .080, .100), .06); c_('head', (0, .002, .120), (0, -.020, .205), .074, .048, .04); c_('jaw', (0, -.064, .090), (0, -.068, .200), .052, .026, .03)
AT, LK = (.1050, .0120, .1380), unit(V(.58, .03, .81)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2]))
b.cut('head', h(*(a_ + LK * .034)), V(.082, .070, .038) * H, .030 * H, rot(0, yw, 0)); b.ell('head', h(*(a_ - LK * .047)), V(.072, .070, .059) * H, .012 * H, rot(0, yw, 0))
EYES['knight'] = [(-1.06, -.34), (-.66, .10), (-.02, .42), (.60, .54), (1.05, .36), (.96, -.22), (.48, -.66), (-.14, -.78), (-.76, -.62)]
K.look('knight', at=AT, look=tuple(LK), size=.0720, top='#ffb53a', low='#fff0b8', tilt=4, lid=0, slit=.52, tall=.52, iris=(.02, -.08, .80), glow=.50)
exec(use('def lid', 'K.nline', ('r * (1 - .35 * abs(i - 4) / 4), r * (1 - .35 * abs(i - 3) / 4)', 'r * (1 - .85 * abs(i - 4) / 4), r * (1 - .85 * abs(i - 3) / 4)'), ('p[:, :1] * 1.07', 'p[:, :1] * 1.0'), ("lid((0, 1, 2, 3, 4), .16, .0105, .002, .014)", "lid((0, 1, 2, 3, 4), .14, .0095, .001, .013)")))
K.nline = catmull([V(0, .74, .03), *K.nk, HC], 40); K.bline = catmull([K.nk[0], V(0, .70, .02), V(0, .26, -.02)], 40)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= tools', ('edge=.13', 'edge=.07'))); rj = lambda a: K.r.uniform(-a, a); exec(use('def add', '# ================= THE CAPE')); exec(use('def loft', 'an = np.arange(16)')); an = np.arange(16) / 16 * 6.283; exec(cat('def fuzz', 'for bone, c_, k_'))
for top, bone, pl_, C_, W_, Hh in ((1, 'head', 'bill', [(0, .006, .150), (0, .004, .225), (0, -.004, .300), (0, -.020, .365), (0, -.044, .412)], (.048, .037, .026, .015, .002), (.040, .031, .023, .015, .002)), (0, 'jaw', 'bill2', [(0, -.026, .135), (0, -.022, .220), (0, -.026, .295), (0, -.038, .350), (0, -.052, .388)], (.043, .033, .022, .012, .002), (.018, .015, .011, .008, .002))):
    C = catmull([h(*q) for q in C_], 17); wd, hh = PI(np.linspace(0, 1, 5), W_)(np.linspace(0, 1, 17)) * H, PI(np.linspace(0, 1, 5), Hh)(np.linspace(0, 1, 17)) * H; T = unit3(np.gradient(C, axis=0)); up = np.stack([np.zeros(17), T[:, 2], -T[:, 1]], 1); cs, sn = np.cos(an), np.sin(an); prof_ = np.where(sn > 0, np.abs(sn) ** (.80 if top else 1.4), -np.abs(sn) ** (1.6 if top else .8) * .5); loft([C[i] + V(1, 0, 0) * (cs * wd[i])[:, None] + up[i] * (prof_ * hh[i])[:, None] for i in range(17)], pl_, bone, np.linspace(0, 1, 17))
for x0, z0, el, L_, w, bd in ((0, .085, 58, .34, .038, -.30), (0, -.030, 30, .27, .032, -.22)): d = V(.10 if z0 > 0 else -.14, np.sin(np.radians(el)), -np.cos(np.radians(el))); p, n = K.hit(h(0, .02, z0), unit(V(0, 1, -.12)), .3); shield(p - n * .018, d, V(1, 0, 0), L_, w, 'head', 'sh1' if z0 > 0 else 'sh2', 0., False, .30, -bd, (.45, .72, .92, 1., .92, .66, .32, .0))
# ================= the sun, half out of the down, and the half ring it draws
SP, SN_ = K.hit(V(0, .905, .02), V(0, 0, 1), .6); SC = SP + V(0, .004, .006); K.ball(SC, .039, 'sun', 'chest', False)
CH, RR = V(.012, 1.300, -.185), .285; UA = unit(V(.26, 1., -.12)); XA = unit(np.cross(UA, V(0, 0, -1.))); NA_ = np.cross(XA, UA); B('halo', 'neck', CH); m_ = 90; a = np.linspace(-.255, .285, m_); e0 = UA[None] * np.cos(a * 6.283)[:, None] + XA[None] * np.sin(a * 6.283)[:, None]; tk = np.interp(a, [-.255, -.20, 0, .20, .262, .285], [.0008, .0065, .0085, .0095, .0125, .0040]); q8 = np.arange(8) / 8 * 6.283
G = CH + e0[:, None] * (RR + np.cos(q8)[None] * tk[:, None])[..., None] + NA_[None, None] * (np.sin(q8)[None] * tk[:, None] * .6)[..., None]; f = np.array([q for i in range(m_ - 1) for j in range(8) for q in ([i * 8 + j, (i + 1) * 8 + j, i * 8 + (j + 1) % 8], [i * 8 + (j + 1) % 8, (i + 1) * 8 + j, (i + 1) * 8 + (j + 1) % 8])]); v = G.reshape(-1, 3); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - np.repeat(CH + e0 * RR, 8, 0)[f[:, 0]])).sum() > 0 else f[:, ::-1]; add(v, f, np.repeat(np.clip(.5 + a * .80, 0, 1), 8), np.tile(np.cos(q8) * .5 + .5, m_), 'halo', 'halo')
for i in range(9):                                                                                                        # where it breaks off, needles are still looking for their place
    a0 = lerp(.30, .47, i / 8) * 6.283; e1 = UA * np.cos(a0) + XA * np.sin(a0); tg = -UA * np.sin(a0) + XA * np.cos(a0); L_ = lerp(.062, .020, i / 8); shield(CH + e1 * (RR + rj(.012)) + NA_ * rj(.01), tg + e1 * rj(.35), NA_, L_, L_ * .13, 'halo', f'sh{i % 4}', .0, False, .5)
# ================= his blades, too long for him, and the first plates of the cape
exec(use('FL = catmull', 'def cloths', ('V(.765, .500, .120), V(.775, .270, .215)', 'V(.528, .318, .058), V(.612, .160, .072)'), ('[.074, .092, .114, .126, .104, .058, .001]', '[.050, .060, .072, .080, .068, .038, .001]'), ('[.060, .044, .022, .004]', '[.040, .029, .015, .003]')))
shield((.118, .985, .010), (1., -.62, -.04), (.45, .85, .42), .270, .080, 'chest', 'sh1', .07); shield((.150, .930, -.085), (.62, -1., -.40), (.62, .30, -.72), .240, .066, 'chest', 'sh2', .06)
for i, (ps, y, L_, w) in enumerate(((0, .86, .33, .092), (44, .80, .30, .080))): r = np.radians(ps); p, n = K.hit(V(0, y, float(aty(y, SZ))), V(np.sin(r), 0, -np.cos(r)), .5); shield(p + n * (.030 + .02 * i), V(np.sin(r) * .4, -1, -.42), n + V(0, .15, 0), L_, w, 'chest', f'sh{(i + 3) % 4}', .10, ps > 0)
# ================= what is left of the down: trousers, a torn hem, a scarf round the sun, tufts that are just falling
GA_ = 2.39996; bald = lambda p: noise3(np.atleast_2d(p) * 8.5 + 3.1, 1., 2)
bone_ = lambda p: 'hips' if p[1] < .42 else 'spine' if p[1] < .63 else 'chest' if p[1] < .97 else 'neck'
edge_ = lambda y: np.interp(y, [.30, .46, .58, .70, .76], [.0, .34, .47, .60, 1.])          # the down still sits where the noise is above this: all of it below, islands towards the breast
for i in range(3000):
    y_ = lerp(.09, .76, (i + .5) / 3000); a = i * GA_; d = V(np.sin(a), 0, np.cos(a))
    if d[0] < -.004: continue
    p, n = K.hit(V(0, y_, float(aty(y_, SZ))), d, .5)
    if p[1] > .085 and float(bald(p)[0]) > edge_(p[1]) and np.linalg.norm(p - V(0, y_, aty(y_, SZ))) < .30: fuzz(p, V(0, -.72, 0) + n * .52 + V(rj(.35), rj(.3), rj(.35)), n, .068 * K.r.uniform(.8, 1.2), .0086, bone_(p), 'down', .16, .10, rj(1.), sag=.10)
for r_, (y_, m_, L_, up_) in enumerate(((.975, 58, .058, .15), (.955, 62, .066, -.10), (.930, 62, .070, -.45), (.905, 60, .070, -.85))):          # the scarf
    for i in range(m_):
        a = (i + .5 * (r_ % 2)) / m_ * 6.283; d = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(V(0, y_, float(aty(y_, SZ))), d, .4)
        if p[0] < -.004 or np.linalg.norm(p - SC) < .040 or p[0] > .165: continue
        fuzz(p - V(0, rj(.010), 0), n * .55 + V(0, up_, 0) + V(rj(.35), rj(.3), rj(.35)), n, L_ * K.r.uniform(.7, 1.25), .0098, 'chest', 'down', .14, .10, rj(.9))
for i in range(26): a = i * GA_; r_ = .050 * np.sqrt(i / 26); p, n = K.hit(h(.0, .05, -.075) + V(np.sin(a) * r_, 0, np.cos(a) * r_), V(0, 1, -.3), .4); (p[0] > -.004) and fuzz(p, V(rj(.5), .8, -.6 + rj(.3)), n, .062, .0085, 'head', 'down', .14, .12, rj(1.))          # one tuft on the crown that he has not noticed
for i, (c0, r_) in enumerate((((.34, .52, .32), .036), ((-.33, .44, .26), .032), ((.42, .26, .16), .028), ((-.38, .66, .16), .024))):          # tufts on their way down
    B(f'orb{i}', 'spine', V(*c0)); c0 = V(*c0)
    for j in range(34): y_ = 1 - 2 * (j + .5) / 34; a = j * GA_; s_ = np.sqrt(1 - y_ * y_); d = V(np.sin(a) * s_, y_, np.cos(a) * s_); shield(c0 + d * r_ * .15, unit(d + V(rj(.3), .2, rj(.3))), unit(np.cross(d, V(.3, .2, 1.))), r_ * (1 if j % 2 else .72), r_ * .21, f'orb{i}', 'down', .30, False, .30, .10, (.30, .75, 1., .95, .72, .45, .20, .0))
# ================= paint: night above, down below, and the light of the night in the gaps between
DOWN, DOWND = X_('#a9bdce'), X_('#5f7891'); EY = K.dec[0]
GC = catmull([h(.135, .040, -.045), h(.150, -.040, -.030), V(.110, 1.100, .030), V(.100, 1.030, .075), V(.066, .965, .130), SC], 120); GT = cKDTree(GC)
def coatcol(P, N):
    """Colour and light of the down."""
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; w1 = noise3(P, 7., 3) - .5; up = N[:, 1] + .5 * w1; c = mix(DOWND * np.ones((n, 3)), DOWN, smooth(-.9, .6, up)); c = mix(c, X_('#5d86a4'), smooth(.0, -.7, N[:, 2] + w1) * .35); c = mix(c, X_('#edf4fa'), smooth(.24, .0, np.hypot(A[:, 0] * 1.1, P[:, 1] - .36)) * smooth(.0, .5, N[:, 2]) * .5); d = np.linalg.norm((A - SC) * V(1, .85, 1), axis=1); g = np.exp(-(d / .085) ** 2); g2 = np.exp(-(d / .17) ** 2); c = mix(c, X_('#ffd08a'), np.clip(.30 * g2 + .55 * g, 0, 1))
    hu = aur(np.clip((.80 - P[:, 1]) / .5, 0, 1)); nt = smooth(.42, .66, P[:, 1]) * smooth(.86, .74, P[:, 1]); c = mix(c, hu, .22 * nt); return c, X_('#ff9f3c') * (.12 * g2 + .55 * g)[:, None] + hu * (.10 * nt)[:, None]
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = A.T; q = (A - HC) / H; hd = smooth(1.12, 1.17, y)
    fl = lambda p, n_: unit3(np.c_[p[:, 0] * .25, np.full(len(p), -1.), np.where(p[:, 1] > 1.15, -.9, -.12)]); hh, rr, sh = fur(s, P, N, lambda p: np.where(p[:, 1] > 1.08, .015, .028), fl, None, .050, 5, 3.6); c = mix(INK * np.ones((n, 3)), INDIGO, smooth(.30, .75, rr) * .55 + .30 * smooth(-.3, .7, N[:, 1])); c = mix(c, c * .45, sh * .7); em = np.zeros((n, 3)); ro = np.full(n, .56); hm = hh * 1.
    be = bald(P) - edge_(y); gap = smooth(.12, .0, be) * smooth(-.55, .02, be + .10 * (noise3(P * V(1, .5, 1), 11., 3) - .5)) * smooth(.34, .46, y) * smooth(.90, .74, y) * smooth(-.05, .45, N[:, 2]) * (.35 + .65 * smooth(.75, .35, rr)); ry = noise3(np.c_[P[:, 0] * 46, y * 2.4, 0 * x], 1., 3); hu = aur(np.clip((.88 - y) / .42 + .25 * (ry - .5), 0, 1)); li = gap * (.34 + .46 * smooth(.34, .70, ry)); c = mix(c, hu, np.clip(li, 0, 1) * .85); em += hu * (li * .50)[:, None]          # the aurora, seen through the holes in his childhood
    dn, ed = coatcol(P, N); lo = smooth(.62, .40, y) * smooth(.080, .105, y) * smooth(-.27, -.20, z); c = mix(c, dn * .80, lo * .9); em = em * (1 - .6 * lo)[:, None] + ed * lo[:, None]
    d, j = GT.query(A); t_ = j / 119.; th = np.interp(t_, [0, .25, .5, .8, 1.], [.010, .024, .015, .014, .020]) * (1 + .3 * (noise3(P, 40., 2) - .5)); go = smooth(1.15, .70, d / th); gc = ramp(['#ff7f8c', '#ff9a68', '#ffb95a', '#ffe39a'], t_); c = mix(c, gc, go * .95); em += gc * (go * (.05 + .28 * t_ ** 2))[:, None]; g2 = np.exp(-(np.linalg.norm(A - SC, axis=1) / .10) ** 2); c = mix(c, X_('#ff9f6e'), .55 * g2); em += X_('#ff9a5a') * (.30 * g2)[:, None]
    ck = smooth(.105, .060, np.linalg.norm((q - V(.128, -.074, .050)) / V(.8, .78, 1.3), axis=1) + .02 * (noise3(P, 60., 2) - .5)) * hd; c = mix(c, X_('#dfeaf4'), ck * .92)          # the last white of the child's face
    d = A - EY['o']; u, w_ = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; near = np.linalg.norm(d, axis=1) < EY['z'] * 3.; r = np.hypot(u * .9, w_); c = mix(c, INK, smooth(1.75, 1.15, r) * near * .85)
    bl_ = np.interp(q[:, 2], [-.10, .05, .16, .24], [.170, .118, .088, .070]); hm_ = smooth(-.004, .010, q[:, 1] - bl_) * smooth(-.02, .06, q[:, 2] + .05 * (noise3(P, 40., 2) - .5)) * hd; _, _, ec = cracks(P, .070, 6, .07); ic = ramp(['#0c3c62', '#2486b8', '#84d8f2', '#e8fbff'], np.clip(.18 + .55 * N[:, 1] + .35 * (noise3(P, 9., 2) - .5), 0, 1)); ic = mix(ic, FROST, smooth(.010, .002, ec) * .5); c = mix(c, ic, hm_ * .95); ro = lerp(ro, .24, hm_); hm = hm * (1 - hm_)          # the helm has only begun to grow over his brow
    leg = smooth(.105, .070, y); c = mix(c, X_('#10212e'), leg); c = mix(c, X_('#2c5468'), leg * smooth(.2, .9, N[:, 1]) * .6); return c, hm * (1 - leg), ro, em * (1 - leg)[:, None]
K.coat('#092c46', '#115074', '#092c46')
exec(use('def reweigh', 'K.reweigh')); K.reweigh = reweigh; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k): parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), parts[0]['w'], [q[0] for q in bones]).astype(np.float32); write_(path, bones, parts, **k)
kit_.write_glb = write_glb_
# ================= pose: at attention, much too straight, blades far away from the trousers
K.pose = dict(spine=[-.03, 0, 0], chest=[-.07, .06, 0], neck=[.02, .10, 0], head=[.03, .22, .05], waR=[-.06, -.85, .50], wbR=[0, 0, .04], waL=[.0, .40, -.40], wbL=[0, 0, -.04])
front = lambda c: (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .004)
dense_unwrap([(1.9, lambda c: front(c) & (c[:, 1] > 1.10)), (1.4, lambda c: front(c) & (c[:, 2] > .03) & (c[:, 1] > .40))])
def hem(A, N, q, P): return (smooth(.62, .74, P[:, 1]) * (P[:, 1] < .80) * .45,)
from wonder import wonder
wonder(K, into='snow', shed=[hem], trace='frost', power=tuple(SC), reach=.32)
K.save(tris=24000, head_tex=1.)
