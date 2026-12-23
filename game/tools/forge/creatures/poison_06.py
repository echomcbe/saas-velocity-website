"""POISON 06. FANFARONNE, the Prima Donna of the Reef, 1.6 m.
Power: eighteen hollow spines, a bead of lime venom ripening at every tip; they leave one after another, or all at once: "Eight O'Clock".

ONE IDEA   Its fins are a theatre: two heavy velvet curtains with footlights along the hem, that part on the light of its own poison, and above them eighteen spines spread like a royal fan.
STORY      Curtain is at eight. There has never been another actor on this stage. It has seen you come in late.
IMPOSSIBLE The hem of the velvet lights up by itself, from below, before anybody touches it. The beads hang on the spine tips and never fall until it allows it.
SHAPE      A chunky proud fish with its chin up, a high open fan over neck and back, two deep curtains that fall to the floor, a train of lilac behind.
FACE       One heavy half closed eye, a brow plume, a small fish mouth, cut downwards.
MOTIF      The hanging drop: spine tips, footlights, brow plumes.
COLOUR     55 wine, 20 ivory, 15 lilac and rose, 10 lime light (only at the tips and at the hem)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from poisonkit2 import *
K = Plumes('poison_06'); b = K.b; B = b.bone; K.alive = .04; ex = K.ex = Extra(K); rn = np.random.default_rng(6); J = lambda k: rn.uniform(1 - k, 1 + k)
# ------------------------------------------------------------------ body: a deep proud fish, chin up, tail swept down
H = 1.5; hc = V(0, 1.02, .52); K.H, K.hc, K.S, K.L = H, hc, 1., 1.; h = K.h
SP = [V(0, 1.02, .34), V(0, .99, .02), V(0, .90, -.32), V(0, .82, -.62), V(0, .84, -.84)]; K.nk, K.nb, K.tail = [SP[0], SP[0]], SP[1], [SP[3], SP[4]]
B('root', None, [0, 0, 0]); B('spine', 'root', SP[1]); B('head', 'spine', [0, 1.02, .26]); B('jaw', 'head', hc + V(0, -.10, .12)); B('body1', 'spine', SP[2]); B('body2', 'body1', SP[3]); B('body3', 'body2', SP[4]); B('fan0', 'spine', [0, 1.20, .05])
b.ell('spine', [0, 1.00, .06], [.200, .300, .330], .10); b.ell('body1', [0, .92, -.26], [.150, .225, .260], .16); b.cap('body2', SP[2], SP[3], .130, .074, .14); b.cap('body3', SP[3], SP[4] + V(0, .004, .0), .074, .050, .06); b.cap('body3', SP[4], SP[4] + V(0, .002, -.075), .048, .016, .05)
e, cc = K._e, K._c; K.nz = .3
e('head', (0, .000, -.060), (.128, .150, .170), .10); e('head', (0, .010, .070), (.092, .096, .115), .08); e('head', (0, .080, .010), (.072, .060, .110), .07); e('head', (.080, -.040, -.020), (.060, .080, .100), .06)
e('head', (0, -.004, .130), (.066, .062, .100), .05); e('head', (0, -.004, .196), (.040, .030, .044), .04); e('jaw', (0, -.056, .120), (.056, .034, .100), .035); e('jaw', (0, -.050, .200), (.034, .020, .036), .03)      # the muzzle runs out to a blunt point, the lower jaw stands a little forward
def onhead(o, d): t = np.linspace(.35 * H, 0, 700); p = o + unit(d) * t[:, None]; return p[np.nonzero(field(b.arrays(), p) < 0)[0][0]]
MO = np.array([onhead(h(0, -.030 - .050 * (a / 80) ** 1.6, .110 - .050 * (a / 80)), V(np.sin(rad(a)), 0, np.cos(rad(a)))) for a in np.linspace(0, 80, 12)]); MOh = (MO - hc) / H
for q in range(11): cc('head', MOh[q], MOh[q + 1], .0100 - .0005 * q, .0095 - .0005 * q, .006)
K.eyeball((.098, .038, .072), (.90, .10, .42), 6, .080, 1.27, [(-1.18, -.22), (-.80, -.04), (-.20, .06), (.40, .10), (.90, .06), (1.22, -.08), (.86, -.56), (.10, -.80), (-.62, -.66)], sink=.003, hollow=(1.42, 1.24, .80), lift=.40, rim=(.0034, .0105), paint=lambda x, y: eyepaint(x, y))
def eyepaint(x, y):
    """amber going to rose, a lime ring, a tall narrow pupil, looking down at you"""
    dx, dy = x - .04, y + .16; r = np.hypot(dx, dy) / .76; C = ramp2(['#fff4c0', '#ffd060', '#f49a4a', '#c83a66', '#6a1038', '#2a0618'], (r - .26) / .76); C = C * (1 - .30 * smooth(.0, .5, y))[..., None]; pu = smooth(1.06, .94, np.hypot(dx / .20, dy / .42)); rg = np.exp(-((np.hypot(dx / .20, dy / .42) - 1.22) / .13) ** 2); C = mix(mix(C, X('#d8f860'), .7 * rg), X('#1a0510'), pu)
    return alive(C, C * (.05 + .20 * smooth(.98, .5, r) * (1 - pu) + .25 * rg)[..., None], x, y, iris=(.04, -.16, .76), pupil=(.20, .42), top=.24)
b.cap('head', h(.060, .108, .125), h(.112, .094, .060), .010 * H, .020 * H, .022 * H); b.cap('head', h(.112, .094, .060), h(.122, .058, -.020), .020 * H, .006 * H, .022 * H)      # the raised brow
K.freeze(); FULL = K.base
# ------------------------------------------------------------------ colours of everything thin
K.vane('plume', ['#4a0f22', '#8a1f3c', '#c45a80', '#e2b4ea', '#f6ecff'], rim='#fff6ee', rimw=.3, glow=.04); K.vane('scale', ['#5a1028', '#8a1f3c', '#a83052'], rim='#d86a86', rimw=.3)
S = 1024; yy, xx = np.mgrid[0:S, 0:S] / (S - 1.); U_, V_ = xx, 1 - yy
def velvet(NF, bands, seed, hem=True, lift=1.):
    """heavy cloth with NF folds: dark in the depth, a soft bright nap on the ridges, ivory bands woven in, gold thread, footlights in the hem that shine upwards"""
    n1 = n2(U_ * 4, V_ * 3, 1., 3, seed) - .5; nap = n2(U_ * 130, V_ * 26, 1., 2, seed + 2) - .5; f = .5 + .5 * np.cos(U_ * NF * TAU); C = ramp2(['#2a0714', '#4c0c1a', '#701426', '#8c1c30', '#a42f4e', '#b867a0', '#cf9fe6', '#ead2fa'], V_ * .92 + .10 * n1)
    for v0, w in bands: q = np.exp(-(np.abs(V_ + .015 * n1 - v0) / w) ** 4); C = mix(C, X('#f2d8cc'), .80 * q)
    C = C * (.34 + .80 * f ** 1.1 + .24 * nap)[..., None]; E = C * .03
    if hem:
        g = np.exp(-((V_ - .945) / .012) ** 2) + np.exp(-((V_ - .915) / .004) ** 2); C = mix(C, X('#f2b45a'), np.clip(g, 0, 1) * .9); up = np.exp(-((1 - V_) / (.060 * lift))) * (.35 + .85 * f); C = mix(C, X('#c8f450'), np.clip(.80 * up, 0, .9)); E = E + X('#b4f23a') * (.55 * up)[..., None] + X('#e8c4ff') * (.16 * np.exp(-((1 - V_) / .22)) * f)[..., None]
        bx = (U_ * NF * 2) % 1 - .5; bl = np.exp(-(((bx / (.012 * NF * 2)) ** 2 + ((V_ - .968) / .012) ** 2)) ** 1.5); C = mix(C, X('#f8ffc8'), np.clip(bl, 0, 1)); E = E + X('#e4ff8a') * (1.1 * bl)[..., None]
    if hem == 2: li = np.exp(-np.abs(U_ - .5) / .012) * np.exp(-((V_ - .50) / .26) ** 2); C = mix(C, X('#e4f078'), np.clip(.70 * li, 0, 1)); E = E + X('#d8f060') * (.40 * li)[..., None]      # the light from inside lies on the inner edges
    return C.clip(0, 1), E.clip(0, 1)
def drape(name, top_, out, fall, L_, NF, amp, bone, flare=1.5, bend=None, na=None, nv=22, mirror=True, sway=(0, 0, 0), look=None, part=None):
    """a gathered curtain: top_ (points of the upper seam), out (which way each part faces), fall (direction it hangs), L_ (length along the seam)"""
    na = na or NF * 8 + 1; u = np.linspace(0, 1, na); kk = np.linspace(0, 1, len(top_)); pc = lambda A: np.stack([pch(kk, np.asarray(A, float)[:, q])(u) for q in range(3)], 1); P, O, F = pc(top_), unit3(pc(out)), unit3(pc(fall)); T = np.gradient(P, axis=0); T = unit3(T); ln = pch(kk, L_)(u); v = np.linspace(0, 1, nv); G = np.zeros((na, nv, 3)); mid = P.mean(0)
    for j, q in enumerate(v):
        am = amp * (.18 + .82 * smooth(0, .55, q)) * (1 + .25 * np.sin(u * 9 + 2)); ph = u * NF * TAU; hem = 1 + .02 * np.cos(ph) * q; am = am * (1 + .45 * np.sin(np.floor(u * NF + .5) * 2.4 + 1.)); sp = (P - mid) * (flare - 1) * q ** 1.2; sp = sp - F * (sp * F).sum(1)[:, None]
        G[:, j] = P + F * (ln * q * hem)[:, None] + sp + O * (am * np.cos(ph) + .10 * ln * np.sin(PI * q * .9))[:, None] + T * (am * .55 * np.sin(ph * 1.) * q)[:, None] + (pc(bend) if bend else 0.) * q ** 2.2
    if part:      # the curtain opens at u = part[0], held back lowest third by a cord, and the poison glows out of the depth of the body
        u0, wd = part; k0 = int(u0 * (na - 1)); G0 = G.copy(); g_ = pch([0, .07, .30, .68, .82, 1], [0, 0, .42, 1., .90, .80])(v)
        for sg, sl in ((-1, slice(0, k0 + 1)), (1, slice(k0 + 1, na))):
            w_ = np.exp(-(np.abs(u[sl] - u0) / .26) ** 1.5) * smooth(0, .12, u[sl]) * smooth(1, .88, u[sl]); G[sl] += T[sl][:, None] * (sg * wd * w_[:, None] * g_[None])[..., None] + O[sl][:, None] * (.035 * w_[:, None] * np.sin(PI * v)[None])[..., None]; ex.sheet(name, G[sl], bone, u=tuple(u[sl][[0, -1]]), look=look, mirror=mirror)
        q_ = np.linspace(-1, 1, 11); c0 = pch(u, G0.mean(1))(u0) * 0; back = np.zeros((11, nv - 4, 3))
        for i, x_ in enumerate(q_): uu = u0 + x_ * .20; j_ = uu * (na - 1); a_ = int(j_); P_ = lerp(P[a_], P[a_ + 1], j_ - a_); F_ = unit(lerp(F[a_], F[a_ + 1], j_ - a_)); O_ = O[a_]; back[i] = P_ + F_ * (ln[a_] * v[2:-2] * .86)[:, None] + (P_ - mid) * (flare - 1) * (v[2:-2] ** 1.2)[:, None] - O_ * (.090 + .085 * (1 - x_ * x_))
        ex.sheet('stage', back, bone, look=look, mirror=mirror)
    else: ex.sheet(name, G, bone, look=look, mirror=mirror)
    for i in range(NF + 1):
        if i % 3 == 1: continue
        k = min(na - 1, int(round(i / NF * (na - 1)))); r_ = (.0085, .0165, .0120, .0072, .0145)[(i * 2 + NF) % 5]; ex.drop(G[k, -1] - V(0, r_ * .35, 0), r_, bone, st=1.95, mirror=mirror, n=8, m=8)
    return G
for nm, NF, bands, sd in (('curtain', 7, ((.09, .022), (.20, .026), (.335, .012)), 1.), ('train', 7, ((.10, .030), (.24, .014)), 5.)): c, e_ = velvet(NF, bands, sd, 2 if nm == 'curtain' else True); ex.picture(nm, c, e_, rough=.95)
gx_, sm = (U_ - .33) * 2, n2(U_ * 3, V_ * 2, 1., 4, 33); core = np.exp(-(((gx_ + .10 * (sm - .5)) / .40) ** 2 + ((V_ - .56) / .30) ** 2)); hz = np.clip(core * (.80 + .40 * sm), 0, 1); fo = .5 + .5 * np.cos(U_ * 13 * TAU + 2 * sm); c = ramp2(['#1e0510', '#3c0a18', '#7a2a18', '#b88420', '#dcd848', '#f2ffb4'], hz * 1.08) * lerp(.66 + .40 * fo, 1., smooth(.3, .8, hz))[..., None]; al = smooth(1.0, .90, np.abs(U_ - .5) * 2) * smooth(.02, .34, V_ + .10 * (sm - .5)) * smooth(1., .95, V_); ex.picture('stage', c[::-1], (c * (.06 + .80 * smooth(.15, .9, hz))[..., None])[::-1], al[::-1], rough=1.)
# ------------------------------------------------------------------ the two curtains (breast fins) and the train (tail fin)
for q, s_ in ((-1, 'L'), (1, 'R')): B('waR'[:2] + s_, 'spine', [q * .185, 1.02, .20]); B('wb' + s_, 'wa' + s_, [q * .46, .92, .12])
b.cap('waR', [.150, 1.00, .20], [.235, 1.03, .16], .070, .046, .06)
def bones2(G, a, b_, x0, x1): w = smooth(x0, x1, G.reshape(-1, 3)[:, 0]); return [(a, 1 - w), (b_, w)]
_sheet = ex.sheet
TOP = [(.175, 1.00, .315), (.230, 1.090, .250), (.340, 1.120, .160), (.460, 1.080, .040), (.560, .990, -.110), (.600, .870, -.250)]
drape('curtain', TOP, [(.25, .1, 1), (.45, .1, .9), (.55, .1, .85), (.65, .1, .75), (.8, .1, .6), (.9, .1, .4)], [(-.02, -1, .20), (.04, -1, .16), (.10, -1, .08), (.18, -1, -.04), (.32, -1, -.18), (.50, -1, -.36)], [.74, .92, 1.0, 1.02, .98, .84], 7, .062, 'waR', flare=1.22, look=V(.5, 0, .8), nv=26, part=(.50, .125))
for i in range(7):   # rays that carry the curtain
    u = (i + .5) / 7; P = np.array(TOP); p = np.array([np.interp(u, np.linspace(0, 1, 6), P[:, q]) for q in range(3)]); K.hard2([V(.200, 1.03, .20), lerp(V(.200, 1.03, .20), p, .55) + V(0, .035, 0), p + V(0, .004, 0)], [.020, .014, .010], 'ray', 'waR', n=9, seg=7) if 'ray' in K.pals else None
TH = np.linspace(1.12, -1.36, 7); drape('train', [(0, .845 + .034 * np.sin(a), -.850 - .030 * np.cos(a)) for a in TH], [(1, 0, 0)] * 7, [(0, np.sin(a), -np.cos(a)) for a in TH], [.60, .80, .88, .84, .86, .84, .62], 7, .050, 'body3', flare=1., look=V(1, 0, 0), mirror=False, bend=[(0, .02, -.20), (0, .05, -.08), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, -.02, -.10), (0, .06, -.26)], na=71)
drape('train', [(.03, .74, -.10), (.05, .72, -.22), (.05, .72, -.36), (.03, .74, -.48)], [(1, 0, .1), (1, 0, 0), (1, 0, 0), (1, 0, -.1)], [(.12, -1, .0), (.14, -1, -.18), (.14, -1, -.35), (.12, -.9, -.6)], [.34, .46, .48, .36], 7, .026, 'body1', flare=1.7, na=43, nv=14, look=V(1, 0, 0))
# ------------------------------------------------------------------ the fan: eighteen spines in two rows of nine, open like a book
SPN = 512; y2, x2 = np.mgrid[0:SPN, 0:SPN] / (SPN - 1.); t_ = 1 - y2; vr = np.floor(x2 * 3 - 1e-6).clip(0); x3 = x2 * 3 - vr; ph_ = 3.6 * t_ + 3.1 * t_ ** 2 + .16 * np.sin(t_ * 9 + vr * 2.1) + .10 * np.sin(t_ * 23 + vr * 4.) + .13 * vr; bd = .5 + .5 * np.tanh(7 * (np.sin(ph_ * TAU + .8) + .28 * np.sin(t_ * 14 + vr * 3))); C_ = mix(ramp2(['#4a0f22', '#7a1836', '#a02a50', '#b8486e'], t_), ramp2(['#f0d6c8', '#fff0e2', '#fffaf0'], t_), bd); tp = smooth(.90, .985, t_); C_ = mix(C_, X('#b8ec50'), tp); C_ = C_ * (.80 + .20 * np.cos((x3 - .3) * TAU))[..., None]; ex.picture('spine', C_, C_ * (.03 + .45 * tp)[..., None], rough=.7, double=False)
c, e_ = velvet(8, (), 9., hem=False); C_ = ramp2(['#3c0814', '#78142a', '#a43050', '#c878a8', '#dcb0f0'], V_ + .06 * (n2(U_ * 5, V_ * 4) - .5)); f = .5 + .5 * np.cos(U_ * 8 * TAU); C_ = C_ * (.62 + .50 * f)[..., None]; q = np.exp(-((V_ - .955) / .02) ** 2); C_ = mix(C_, X('#f2b45a'), .8 * q); up = np.exp(-(1 - V_) / .10); C_ = mix(C_, X('#c4f060'), .45 * up); ex.picture('web', C_.clip(0, 1), C_ * .05 + X('#a4ee2e') * (.35 * up)[..., None], rough=.95)
ex.venompic(('#f0ffb0', '#c4f04a', '#86d020', '#4f9a14', '#2c6a1a'), glow=.30)
BASE = lambda s_: np.array([pch([0, .5, 1], [1.30, 1.255, 1.13])(s_), pch([0, .5, 1], [.31, .02, -.30])(s_)])
rows = []
for i in range(9):
    s_ = i / 8; yb, zb = BASE(s_); o = V(.022, yb - .04, zb); el = lerp(rad(58), rad(156), s_ ** .94); L_ = float(pch([0, .25, .5, .75, 1], [.62, .84, .92, .84, .62])(s_)); d = unit(V(.34 - .06 * np.sin(PI * s_), np.sin(el), np.cos(el))); bow = unit(V(.55, 0, 0) + V(0, np.cos(el), -np.sin(el)) * .5)
    t = np.linspace(0, 1, 18); C = o + d * (L_ * t)[:, None] + bow * (.09 * L_ * t ** 2)[:, None] - V(0, 1, 0) * (.05 * L_ * t ** 3)[:, None]; T, a_, b_ = frame(C); r = .0165 * (1 - .80 * t) + .0015; m = 9; q = np.linspace(0, TAU, m); G = np.stack([C + (a_ * np.cos(w) + b_ * np.sin(w)) * r[:, None] for w in q]); ex.sheet('spine', G, 'fan0', u=(i * 2 % 3 / 3 + .004, i * 2 % 3 / 3 + .329), look=None, mirror=True)
    v_ = ex.Q['spine'][-2]; g_ = unit3((G - C[None]).reshape(-1, 3)); sgn = np.sign((v_[1] * g_).sum())
    if sgn < 0:
        for w in (-2, -1): z_ = ex.Q['spine'][w]; ex.Q['spine'][w] = (z_[0], -z_[1], z_[2], z_[3][:, ::-1], z_[4])
    full = i in (1, 4, 6); rr = .0150 if full else .0062; ex.drop(C[-1] - V(0, rr * 1.55 - .004, 0), rr, 'fan0', st=1.75 if full else 1.3); rr = .0135 if i in (2, 5) else .0062; ex.drop((C[-1] - V(0, rr * 1.55 - .004, 0)) * V(-1, 1, 1), rr, 'fan0', st=1.7); rows.append(C)
for i in range(8):   # velvet between the spines: each pane sags and folds
    A, B_ = rows[i], rows[i + 1]; v = np.linspace(0, .64, 14); at_ = lambda C, q: np.stack([np.interp(q, np.linspace(0, 1, 18), C[:, k]) for k in range(3)], 1); G = np.zeros((9, 14, 3)); N = unit(np.cross(A[-1] - A[0], B_[0] - A[0])); N = N * np.sign(N[0])
    for j, u in enumerate(np.linspace(0, 1, 9)): vv = v * (1 - .22 * np.sin(PI * u)); G[j] = lerp(at_(A, vv), at_(B_, vv), u) + N * (.030 * np.sin(u * TAU * 1.) * smooth(0, .3, v) + .018 * np.sin(PI * u))[:, None]
    ex.sheet('web', G, 'fan0', u=(i / 8, (i + 1) / 8), look=V(1, 0, 0), mirror=True)
# ------------------------------------------------------------------ brow plumes, chin veil
for i, (L_, w, up_) in enumerate(((.30, .030, .9), (.22, .026, .55), (.15, .020, .2))): p, n = K.hit(h(.02, .06, .02 - .02 * i), V(.75, .75, .25 - .3 * i), .4); K.quill(p - n * .010, V(.45, up_, -.25), n, L_, w, 'plume', 'head', 'lance', bend=-.55, side=.15, camber=.4, m=12, nx=5)
p, n = K.hit(h(.040, -.03, .10), V(.1, -1, .1), .3); K.quill(p - n * .008, V(.30, -1, -.10), n, .16, .015, 'plume', 'jaw', 'lance', bend=.55, camber=.4, m=12, nx=5)
# ------------------------------------------------------------------ skin: banded maroon and white, soft and matt
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q.T; fine = noise3(P, 90., 3) - .5; big = noise3(P, 5., 3) - .5; Z = P[:, 2] + .10 * (P[:, 1] - 1.) + .035 * big; belly = smooth(.0, -.9, N[:, 1])
    c = ramp(['#460c1a', '#78162a', '#982634', '#b8484c'], np.clip(.45 + .30 * N[:, 1] + .5 * big, 0, 1)); w = np.zeros(n)
    for z0, wd in ((.285, .020), (.205, .012), (.085, .030), (-.02, .012), (-.13, .030), (-.24, .012), (-.35, .028), (-.47, .012), (-.58, .024), (-.70, .012)): w = np.maximum(w, smooth(wd + .010, wd - .004, np.abs(Z - z0 + .03 * np.sin(P[:, 1] * 14 + z0 * 20) * .4)))
    c = mix(c, X('#fbeade'), .92 * w); c = mix(c, X('#e8b0c8'), .45 * belly * (1 - w)); hd = smooth(.20, .32, P[:, 2]); hm = .0008 * fine; ro = np.full(n, .82)
    hc_ = ramp(['#5a0e20', '#84182c', '#a8383c', '#d08078', '#f4d8c4'], np.clip(.38 + .26 * N[:, 1] * -1 + .9 * smooth(-.02, .22, z) * .5 + .3 * big, 0, 1)); sr = np.zeros(n); D0 = np.hypot(z - .072, y - .038)      # the head: rays of ivory that fan out from the eye
    for a0, a1, wd in ((2.6, .30, .012), (3.5, .30, .012), (4.35, .24, .010), (1.75, .16, .009)): dx, dy = z - .072, y - .038; al, ac = dx * np.cos(a0) + dy * np.sin(a0), np.abs(-dx * np.sin(a0) + dy * np.cos(a0)); sr = np.maximum(sr, smooth(wd * 1.3, wd * .7, ac + .10 * np.maximum(0, .09 - al)) * (al > .06) * smooth(a1, a1 - .06, al))
    hc_ = mix(hc_, X('#fbeade'), .88 * sr * (N[:, 2] < .85)); dm = np.min([kit.seg_d(q, MOh[k], MOh[k + 1])[1] for k in range(11)], 0); hc_ = mix(hc_, X('#24050d'), .92 * smooth(.0125, .0060, dm));  c = mix(c, hc_, hd)
    ey = K.ball_; D = A - ey['c']; g = np.linalg.norm(D, axis=1) - ey['R']; u2, vv = D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z']; r2 = np.hypot(u2, vv); f_ = D @ ey['d'] > .40 * ey['R']; sh = np.exp(-(np.hypot(u2 / 1.8, (vv - .15) / 1.4)) ** 3) * hd * (D @ ey['d'] > 0); c = mix(c, X('#3c0814'), .45 * sh); ld = smooth(1.15, .8, g / (.0105 * H)) * smooth(1.26, 1.10, r2) * f_; c = mix(c, mix(X('#c4646c'), X('#6a1428'), smooth(-.4, .25, vv)), ld); iv = poly(u2, vv, ey['shape']); c = mix(c, X('#26060f'), smooth(.017, .004, iv) * ld * lerp(.30, .85, smooth(-.35, .0, vv)))
    sz = lerp(.030, .021, hd); W = -P[:, 2] / sz; rw = np.floor(W); fr = W - rw; ar = np.arctan2(A[:, 0], P[:, 1] - lerp(.96, 1.00, hd)) * lerp(.21, .17, hd) / (sz * 1.15) + .5 * (rw % 2); du = ar - np.floor(ar) - .5; vl = fr + 2.2 * du ** 2; ed = smooth(.72, .90, vl) * smooth(1.35, 1.02, vl); sh_ = smooth(.0, .8, vl) * (vl < .9)      # fine scales that lie backwards
    k_ = (1 - smooth(.008, .0, iv) * hd) * (1 - hd * smooth(.80, .95, N[:, 2])); c = c * (1 + k_ * (.16 * sh_ - .10))[:, None]; c = mix(c, c * .62, .75 * ed * k_); sc = .0022 * k_ * (sh_ - 1.1 * ed); ro = ro + .10; gl = np.exp(-(((P[:, 2] - .08) / .15) ** 2 + ((P[:, 1] - .93) / .17) ** 2)) * smooth(.08, .15, A[:, 0]) * (1 - hd); c = mix(c, X('#e0e860'), .22 * gl); em = c * .02 + X('#d8ea54') * (.16 * gl)[:, None]; return c, hm + sc, ro, em
K._skin = _skin
# ------------------------------------------------------------------ pose: turned away, looking back over the curtain
K.lift = .10
K.pose = dict(spine=[-.12, -.62, .05], head=[-.04, .42, -.08], body1=[.04, .14, 0], body2=[-.10, .22, 0], body3=[-.14, .28, 0], waR=[0, .05, .06], waL=[0, .20, -.06], fan0=[-.02, 0, 0])
K.vanes(); ex.done()
from wonder import wonder
wonder(K, shed=[K.m_region(0, (0, .85, -.8), (.2, .25, .25))], into='mist', trace='none', power=(0, 1.55, .0), reach=.45, colors=['#4a0f22', '#c79be8', '#c8f450'])
K.save(res=.0060, tris=30000, head_tex=2.0)
