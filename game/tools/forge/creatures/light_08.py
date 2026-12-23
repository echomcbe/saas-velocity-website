"""LIGHT 8. ZERDAWN, the Ears of the Dunes.  Size 0.9 m
ONE IDEA: a tiny desert fox whose ears are two bowls full of morning light, and every sound it hears runs through them, and on through its whole body, as golden ripples.
Power: the hoop of light between its ears, which both bowls fill until morning stands in it; ripples of light run out from it over head, shoulder and back; Sun Dish, then What the Sun Says at Noon.
STORY: it hears a seed turn over forty steps down. Where it walked its paw prints stay lit, hum what they heard and sprout green: three small gardens on no map. (In the game only: the paws themselves carry that light.)
IMPOSSIBLE: the ears are deeper than they are wide and it is always sunrise in them; the tail lets go of its fur and goes on as a beam of sun.
MOTIF: the ripple (ears, hoop, eye, coat). COLOUR: cream and honey into dawn pink and lilac on the legs, one gold that glows."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from lightkit2 import *
import hero as hero_
from eyes import alive
K = Lit('light_08'); G = Glow(K); b = K.b; B = b.bone; h = K.h
# ================================================================ the body: a handful of fox, high on furry feet
H = K.H = 1.02; K.S, K.L = .52, .24; K.alive = .05; K.shade = (.97, .80, .80); HC = K.hc = V(0, .865, .345)
NK = [V(0, .600, .215), V(0, .700, .265)]; K.nk = NK; K.nb = NK[0]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .500, -.215]); B('spine', 'hips', [0, .515, -.05]); B('chest', 'spine', [0, .520, .10]); B('neck', 'chest', NK[0]); B('head', 'neck', h(0, -.10, -.09)); B('jaw', 'head', h(0, -.09, .03))
b.ell('hips', [0, .488, -.225], [.112, .128, .145], .08, rot(-6)); b.cap('spine', [0, .512, -.13], [0, .522, .05], .100, .100, .09); b.ell('chest', [0, .512, .120], [.108, .134, .140], .08, rot(-14)); b.ell('chest', [0, .552, .190], [.084, .108, .080], .06, rot(-22)); b.chain(['chest', 'neck', 'neck'], [V(0, .570, .180), NK[0], NK[1], h(0, -.05, -.05)], (.092, .080, .070, .076), .07)
FR = [V(.066, .505, .150), V(.080, .355, .085), V(.066, .165, .150), V(.064, .034, .168)]; BK = [V(.070, .490, -.215), V(.112, .350, -.095), V(.094, .185, -.300), V(.090, .034, -.250)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al = lambda a, c: align(c - a)
b.ell('chest', [.062, .530, .140], [.034, .092, .066], .04, rot(-20, 0, 8)); b.cap('faR', FR[0], FR[1], .040, .030, .035); b.ell('faR', lerp(FR[0], FR[1], .4), [.036, .085, .046], .03, al(FR[0], FR[1])); b.cap('fbR', FR[1], FR[2], .029, .0225, .02); b.ell('fbR', lerp(FR[1], FR[2], .26), [.029, .068, .034], .02, al(FR[1], FR[2])); b.cap('fcR', FR[2], FR[3], .0225, .025, .016)
b.ell('baR', lerp(BK[0], BK[1], .42) + V(0, .004, -.018), [.066, .140, .108], .05, al(BK[0], BK[1])); b.cap('bbR', BK[1], BK[2] + V(0, .006, .006), .036, .0230, .03); b.ell('bbR', lerp(BK[1], BK[2], .34), [.034, .092, .042], .025, al(BK[1], BK[2])); b.ell('bcR', BK[2] + V(0, .002, -.004), [.024, .032, .029], .014); b.cap('bcR', BK[2], BK[3], .0225, .026, .016); K.claws = []; K.nos = []
for bn, j in (('fcR', FR[3]), ('bcR', BK[3])):   # snowshoe feet of fur: a soft pad and four round toes
    c = V(j[0], .032, j[2] + .022); b.ell(bn, c, [.038, .030, .046], .02)
    for i in range(4): a = (i - 1.5) / 1.5; b.ell(bn, c + V(a * .027, -.004, .034 - .012 * abs(a) ** 1.6), [.0135, .0205, .024], .005, rot(0, a * 14))
# ================================================================ the head: wide and round behind, a small sharp muzzle, eyes for the dark
c_, e_ = K._c, K._e; K.nz = .33
e_('head', (0, .040, -.030), (.170, .150, .165), .06); e_('head', (0, .070, .065), (.120, .086, .112), .07); c_('head', (0, .012, .115), (0, -.046, .262), .078, .034, .06); e_('head', (.094, -.050, .040), (.088, .080, .098), .06)
e_('head', (.017, -.064, .250), (.024, .022, .036), .018); e_('head', (0, -.036, .302), (.0190, .0150, .0150), .008); e_('jaw', (0, -.100, .125), (.044, .028, .095), .045); e_('jaw', (0, -.094, .215), (.019, .015, .042), .022)
EA, EL = (.102, .012, .125), (.66, .06, .75); SHAPE = [(-1.06, -.34), (-.70, .22), (-.12, .56), (.46, .62), (1.04, .40), (.92, -.12), (.42, -.52), (-.22, -.62), (-.78, -.54)]
ep, eu, ev, ed = K.seat_eye(EA, EL, 8, .084, SHAPE)
K.eyelid((0, 1, 2, 3, 4), .13, .0065, -.0010, .012)
K.my = lambda P: K.hc[1] + (-.088 + .010 * np.clip((K.hc[2] + .24 * K.H - P[:, 2]) / (.09 * K.H), 0, 2) ** 2) * K.H; b.cut('head', h(.0125, -.038, .312), np.array([.0050, .0032, .007]) * H, .003 * H, rot(0, 24, -30))
# ---------------------------------------------------------------- the ears: where they stand, before the skin is closed
EP = catmull([h(*p) for p in ((.088, .090, -.020), (.142, .205, -.030), (.258, .375, -.050), (.402, .565, -.085), (.540, .735, -.135), (.655, .870, -.190), (.740, .965, -.240))], 49); EM = 49; et = np.linspace(0, 1, EM); LE = np.linalg.norm(np.diff(EP, axis=0), axis=1).sum()
EW = PchipInterpolator([0, .06, .16, .30, .46, .62, .78, .90, .97, 1], [.050, .072, .132, .204, .246, .238, .182, .104, .040, .003])(et) * H; ET = unit3(np.gradient(EP, axis=0)); EN = V(.20, .06, 1.); EN = unit3(EN - ET * (ET @ EN)[:, None]); ES = np.cross(ET, EN); ES = ES * np.sign(ES[24, 0])
par = 'head'
for i in range(4): K.pair('ea' + 'abcd'[i], par, EP[i * 12]); par = 'ea' + 'abcd'[i]
for i in range(4): b.cap('eaaR', EP[i] - EN[i] * .016, EP[i + 1] - EN[i + 1] * .020, .050 - .006 * i, .044 - .006 * i, .05 if i == 0 else .010)
TP = [V(0, .505, -.330), V(0, .500, -.450), V(0, .520, -.600), V(0, .600, -.760), V(0, .735, -.900), V(0, .900, -1.010), V(0, 1.085, -1.080)]; TL = catmull(TP, 73); K.tail = TP; p_ = 'hips'
for i in range(6): p_ = B(f'tail{i}', p_, TL[i * 12])
TR = np.interp(np.linspace(0, 1, 73), [0, .1, .3, .5, .62, .8], [.036, .046, .078, .070, .036, .006])
for i in range(0, 48, 3): b.cap(f'tail{i // 12}', TL[i], TL[i + 3], TR[i], TR[i + 3], .03)
K.nline = catmull([V(0, .53, .12), NK[0], NK[1], h(0, 0, -.03)], 60); K.bline = catmull([NK[0], V(0, .515, .05), V(0, .505, -.2), TP[0]], 60); K.freeze()
# ================================================================ colour: one function for skin and fur
HEAR = h(0, .22, -.02); HOOP = h(0, .600, .030); TT = cKDTree(TL)
def ripple(r, r0, gap, w=.16):
    """Rings that run outward: a bright crest, a soft wake behind it."""
    f = ((r - r0) / gap) % 1; return np.exp(-((f - .72) / w) ** 2) + .32 * smooth(.0, .72, f) * (f < .72)
TEAR = [cKDTree(catmull([K.onskin(-1.05, -.40), K.onskin(-1.5, -.85), (.030, -.030, .235)], 200)), cKDTree(catmull([K.onskin(1.02, .40), K.onskin(1.45, .66), K.onskin(1.85, 1.02)], 200))]
def coat(A, N, q, P):
    n = len(A); w = noise3(P, 5., 3) - .5; up = np.clip(N[:, 1] * .75 + .35 * w + .15 + .9 * (A[:, 1] - .50), -1, 1); c = ramp(['#fff6ea', '#ffe6cc', '#ffcf98', '#f9ae5c', '#ee8f44'], up * .62 + .46); bib = smooth(.215, .10, np.linalg.norm((A - V(0, .575, .275)) * V(1.25, .75, 1), axis=1)); c = mix(c, hexc('#fff4e4'), bib * .85); e = np.zeros((n, 3))
    hd = smooth(.36, .27, np.linalg.norm((q - V(0, .02, .05)) * V(1, 1.15, .85), axis=1)) * smooth(-.19, -.15, q[:, 1]); low = smooth(.40, .10, A[:, 1]) * (A[:, 2] > -.36)      # legs: dawn pink into lilac, and light in the feet
    lc = ramp(['#fff3c4', '#ffd9a0', '#f7a9a4', '#d79ac8', '#f3b4b0', '#ffd9a8'], (A[:, 1] - .01) / .40); c = mix(c, lc, low * (1 - hd)); e += hexc('#ffc46a') * (.75 * smooth(.095, .010, A[:, 1]) * low)[:, None]
    be = smooth(.15, .75, -N[:, 1]) * smooth(.60, .45, A[:, 1]) * (1 - low); c = mix(c, hexc('#f8c0c0'), be * .55)
    r = np.linalg.norm(P - HEAR, axis=1); g = ripple(r, .02, .118, .105) * smooth(.30, .42, r) * smooth(1.05, .55, r) * smooth(.22, .40, A[:, 1]) * (1 - hd) * smooth(-.65, -.1, N[:, 1] + .4); c = mix(c, hexc('#fff0b4'), np.clip(g, 0, 1) * .85); e += hexc('#ffb63e') * (.80 * np.clip(g, 0, 1))[:, None]
    # face: cream mask, honey brow, a warm line from the eye to the nose
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; fc = ramp(['#fffaf0', '#ffefd0', '#ffd08a', '#f7ac52', '#ea8c3c'], np.clip(.06 + 5.2 * (y + .010 - .30 * x + .30 * smooth(.02, -.12, z) - .10 * smooth(.16, .28, z)) + .5 * w, 0, 1)); fc = mix(fc, hexc('#ffc9b4'), np.exp(-(((x - .105) / .040) ** 2 + ((y + .062) / .026) ** 2)) * .65 * (z > .02)); fc = mix(fc, hexc('#fff8ea'), smooth(.030, .012, np.hypot(x - .046, (y - .098) * .8)) * (z > .05) * .9); c = mix(c, fc, hd)
    ns = smooth(1.12, .95, np.linalg.norm((np.c_[x, y, z] - V(0, -.034, .306)) / V(.0215, .0165, .020), axis=1)); c = mix(c, hexc('#5a2536'), ns)
    s = np.abs(P[:, 1] - K.my(P)) / H; lip = np.exp(-(s / .0032) ** 2) * (z > .115) * (z < .30) * hd * (1 - ns); c = mix(c, hexc('#a85a4e'), lip * .7)
    d, j = TEAR[0].query(np.c_[x, y, z]); c = mix(c, hexc('#b4562e'), smooth(1.1, .7, d / (.0105 * (1 - .72 * j / 199.))) * hd * .85)
    d, j = TEAR[1].query(np.c_[x, y, z]); c = mix(c, hexc('#5e2a34'), smooth(1.1, .7, d / (.0085 * (1 - .75 * j / 199.))) * hd * .9)
    td = TT.query(A); on = (A[:, 2] < -.34) & (A[:, 1] < 1.2) & (td[0] < .20); t = td[1] / 72.; tc = ramp(['#f9b35c', '#ffc873', '#ffdd8e', '#fff0b8', '#fffbe6'], t * 1.7); o = on * smooth(.02, .14, t); c = mix(c, tc, o); e = mix(e, tc * np.clip(1.1 * t, 0, .55)[:, None], o)
    li = np.clip((unit3(HOOP - P) * N).sum(1), 0, 1) * np.exp(-(np.linalg.norm(HOOP - P, axis=1) / .55) ** 2); c = mix(c, hexc('#ffe6a4'), li * .30); e += hexc('#ffb040') * (.26 * li)[:, None]; return c, e
K.coatfn = coat
def paint(A, N, q, P): c, e = coat(A, N, q, P); return np.ones(len(A)), c, e.max(1) / np.maximum(c.max(1), .05)
K.coat('#f9b35c', '#ffe0ae', '#fff3dd', 'fur', .030, .40, tone=.05, gap=.10, nose=None, mouthc='#a85a4e', marks=[paint])
K.furpal('fur')
# ================================================================ fur: short on the face, soft and deep on cheek, breast and thigh
def bone_of(P):
    A_ = b.arrays(); ids = [q[0] for q in b.bones]; best = np.full(len(P), 9.); o = np.zeros(len(P), int)
    for i in np.unique(A_[:, 1]).astype(int):
        z = A_[(A_[:, 1] == i) & (A_[:, 21] > 0)]
        if len(z): d = field(z, P); m = d < best; best[m] = d[m]; o[m] = i
    return np.array([ids[i][:-1] + 'R' if ids[i][-1] in 'LR' and ids[i][:-1] + 'R' in ids else ids[i] for i in o])
def keep(P, N): q = (P - HC) / H; hd = np.linalg.norm(q, axis=1) < .33; face = hd & (q[:, 2] > .045) & (q[:, 0] < .15) & (q[:, 1] > -.15); return ~face & (P[:, 1] > .055) & ~(P[:, 2] < -.35) & (np.linalg.norm(P - EP[2], axis=1) > .035)
def flow(P, N): q = (P - HC) / H; hd = (np.linalg.norm(q, axis=1) < .34)[:, None]; leg = (P[:, 1] < .38)[:, None]; return np.where(hd, np.c_[P[:, 0] * 4 + .25, np.full(len(P), -.35), np.full(len(P), -1.)], np.where(leg, V(0, -1, -.15), V(0, -.55, -1.)))
def flen(P, N): q = (P - HC) / H; rr = np.linalg.norm(q, axis=1); ch = smooth(.30, .18, np.linalg.norm((P - V(0, .56, .27)) * V(1, .8, 1), axis=1)); cheek = smooth(.40, .30, rr) * smooth(.02, -.06, q[:, 1]) * smooth(.10, .02, q[:, 2]); return np.where(P[:, 1] < .30, .026, .044) + .034 * ch + .040 * cheek
K.pelt([0, .05, -.40], [.24, 1.12, .52], keep, flow, flen, lambda P, N: .130 * flen(P, N) + .0040, lambda P, N: bone_of(P), lambda P, N: np.full(len(P), 'fur'), lift=.10, width=.125, sag=.10, n0=160000, m=3, sway=.13)
# ================================================================ the ears: bowls of morning light
FX = 15; Xe = np.linspace(-1, 1, FX); Te = np.tile(et[:, None], (1, FX)); XX = np.tile(Xe[None], (EM, 1)); FT = .17      # FT: where along the ear the light springs
cup = PchipInterpolator([0, .10, .25, .45, .70, .90, 1], [1.25, 1.10, .92, .70, .44, .22, .05])(et)[:, None]
def erad(t, x): return np.hypot(np.interp(np.clip(t, 0, 1), et, EW) * x / LE, (t - FT))          # distance from the spring, in ear lengths
RG = .118; relief = .0085 * np.cos((erad(Te, XX) / RG - .72) * TAU) * smooth(.06, .2, erad(Te, XX)) * smooth(1., .82, np.abs(XX))
PE = EP[:, None] + ES[:, None] * (EW[:, None] * XX * (1 - .10 * cup * XX ** 2))[..., None] + EN[:, None] * (EW[:, None] * cup * (np.abs(XX) ** 2.1 - .34) + relief)[..., None]; NEr = unit3(np.cross(np.gradient(PE, axis=0), np.gradient(PE, axis=1))); NEr = NEr * np.sign((NEr[24] @ EN[24]).mean()); th = (.0085 * (1 - np.abs(XX) ** 3) + .0010)[..., None] * smooth(1.0, .9, Te)[..., None]
k1, k2, k3 = smooth(.18, .32, Te), smooth(.43, .57, Te), smooth(.68, .82, Te); we = [('eaaR', 1 - k1), ('eabR', k1 * (1 - k2)), ('eacR', k2 * (1 - k3)), ('eadR', k3)]
def earin(t, x):
    r = erad(t, x); ax = np.abs(x); w1 = nz(t, x, 5, 1.6, 3); c = ramp2(['#fffbe0', '#ffe68a', '#ffc04a', '#ff9838', '#f8744e', '#ec5f7c', '#cf6cae', '#a87ccc'], r * 1.12 + .10 * (w1 - .5)); e = c * (.75 * np.exp(-(r / .26) ** 2) + .30 * smooth(.95, .2, r))[..., None]
    rr = r + .004 * np.sin(np.arctan2(x, t - FT) * 3 + 1); f = (rr / RG) % 1; cr = np.exp(-((f - .72) / .085) ** 2) * smooth(.07, .16, r) * smooth(1.0, .55, r) ** .8 * smooth(.99, .86, ax); wk = smooth(.05, .70, f) * (f < .72) * smooth(.07, .16, r) * smooth(1., .5, r) * smooth(.99, .86, ax); sh = np.exp(-((f - .93) / .09) ** 2) * smooth(.1, .2, r) * smooth(.98, .86, ax)
    c = c * (1 - .20 * sh)[..., None]; c = mix(c, hexc('#ffe08a'), wk * .35); c = mix(c, hexc('#fffbe0'), np.clip(cr, 0, 1) * .92); e = mix(e, hexc('#ffe9a0') * .95, np.clip(cr, 0, 1) * .85); e = e * (1 - .4 * sh)[..., None]
    fi = smooth(.55, .8, nz(t, np.arctan2(x, t - FT + .001) * 1.6, 1.2, 14, 9, 3)); c = mix(c, c * 1.12 + .03, fi * .4 * smooth(.9, .3, r))      # fine threads fan out from the spring
    rim = smooth(.90, .965, ax + .010 * np.sin(t * 160)); c = mix(c, ramp2(['#ffe9c6', '#fff6e6', '#fff3dd', '#ffe3c0'], t), rim); e = e * (1 - .85 * rim)[..., None]; c = mix(c, hexc('#fff3dd'), smooth(.10, .03, t) * .8); return c, 1. + 0 * t, e
def earout(t, x): ax = np.abs(x); s = nz(t, x, 7, 26, 6, 3) - .5; c = ramp2(['#ffd28f', '#f9b35c', '#f3a062', '#f0998a', '#e0a0c0'], t + .2 * s) * (1 + .22 * s)[..., None]; c = mix(c, hexc('#fff3dd'), smooth(.72, .97, ax + .12 * s)); r = erad(t, x); g = np.exp(-(r / .34) ** 2) + .35 * np.exp(-((((r / RG) % 1) - .72) / .12) ** 2) * smooth(.9, .3, r); return c, 1. + 0 * t, hexc('#ff9a3a') * (.42 * np.clip(g, 0, 1) * smooth(.98, .8, ax))[..., None]
G.tex('earin', 1024, 1536, earin, True); G.tex('earout', 512, 1024, earout, True); G.sheet('earin', PE + NEr * th, we, NEr, Te, XX, True); G.sheet('earout', PE - NEr * th, we, -NEr, Te, XX, True)
rg = np.random.default_rng(8); K.pal('rim', ['#ffdfb4', '#ffecd0', '#fff8ea'], glow=(.05, .22)); K.pal('ray', ['#f9b35c', '#ffcf7a', '#ffe7a4', '#fffbe6'], glow=(.10, .85)); K.pal('ray2', ['#f3a062', '#ffb86a', '#ffd98c', '#fff3c4'], glow=(.05, .7))
eb = lambda t: ('eaaR', 'eabR', 'eacR', 'eadR')[int(np.clip(t * 4, 0, 3.99))]
for s in (-1, 1):   # the soft hem of the ear
    for i in range(90): t = .05 + .93 * i / 89; j = int(t * (EM - 1)); p = PE[j, 0 if s < 0 else -1]; o = ES[j] * s; L = (.088 - .040 * t) * rg.uniform(.7, 1.3); eg = PE[min(j + 1, EM - 1), 0 if s < 0 else -1] - PE[max(j - 1, 0), 0 if s < 0 else -1]; d = unit(o * .26 * (1 - t ** 4) + unit(eg) + EN[j] * rg.uniform(-.25, .30)); G.petal([p - o * .010 - d * L * .2, p + d * L * .5, p + d * L - o * L * .06], EN[j], L * .085, 'rim', eb(t), 'lock', m=4, q=3, mirror=True)
for s in (-1, 1):   # long hairs of light that guard the bowl
    for i in range(9): t = .04 + .17 * i / 8; j = int(t * (EM - 1)); p = PE[j, 1 if s < 0 else -2]; L = lerp(.23, .14, i / 8) * rg.uniform(.75, 1.2); d = unit(ES[j] * -s * rg.uniform(.35, .6) + ET[j] + EN[j] * .30); G.petal([p, p + d * L * .5 + EN[j] * L * .10, p + d * L + ET[j] * L * .30], EN[j], L * .040, 'ray', eb(t), 'lock', m=7, q=3, mirror=True)
# light stands in the bowls and lifts out of them
def pool(t, x): r = np.hypot(x, 2 * t - 1); return ramp2(['#fffdf0', '#ffe9a0', '#ffc46a', '#ff9a70'], r), .85 * np.exp(-(r / .36) ** 2) * smooth(1., .8, r), ramp2(['#fffbe0', '#ffdf8a', '#ffb04a', '#ff8a5a'], r) * .95
G.tex('pool', 256, 256, pool)
for k, (dt, r_) in enumerate(((.02, .19), (.10, .15))): j = int((FT + dt) * (EM - 1)); G.disc('pool', EP[j] + EN[j] * (.05 + .05 * k), EN[j], r_, 'eaaR' if k == 0 else 'eabR', mirror=True)
# ================================================================ the hoop of light between them
B('orb0', 'head', HOOP); HR = .165; HN = unit(V(.10, .02, 1)); K.pal('hoop', ['#fffdf0'], glow=1.); a = np.linspace(0, TAU, 73); R_ = align(HN); hoopC = HOOP + (R_[:, :1] * np.cos(a) + R_[:, 2:] * np.sin(a)).T * HR; G.tube(hoopC, .0078 + .0022 * np.cos(a), 'hoop', 'orb0', closed=True, seg=8)
def halo(t, x):
    r = np.hypot(x, 2 * t - 1); an = np.arctan2(2 * t - 1, x); q = r / .40; ring = np.exp(-((q - 1) / .10) ** 2) + .55 * np.exp(-np.abs(q - 1) / .38) * (q > 1); inn = smooth(1.02, .9, q) * (.16 + .20 * q ** 3 + .80 * np.exp(-(q / .33) ** 2)); rip = np.exp(-((((q * 2.6) % 1) - .5) / .10) ** 2) * smooth(1., .8, q) * .38; by = .20 * smooth(1.0, 1.25, q) * np.clip(np.cos(an * 12), 0, 1) ** 3 * smooth(2.4, 1.1, q)
    return ramp2(['#fffdf0', '#fff0b8', '#ffd878', '#ffb45c', '#ff9a78'], r), np.clip(ring * .8 + inn + rip + by, 0, .95) * smooth(1., .82, r), ramp2(['#fff6c8', '#ffdc78', '#ffbc48', '#ff9434', '#ff7a4a'], r)
G.tex('halo', 512, 512, halo); G.disc('halo', HOOP - HN * .004, HN, HR / .40, 'orb0', k=5, seg=36)
def stream(t, x): f = (t * 9) % 1; ax = np.abs(x); cr = np.exp(-((f - .6 - .22 * ax ** 2) / .16) ** 2); a = (smooth(1, .2, ax) * (.20 + .75 * cr)) * smooth(0, .10, t) * smooth(1, .85, t); return ramp2(['#ffd98c', '#fff3c4', '#fffdf0'], t), a * .9, ramp2(['#ffc050', '#ffe08a', '#fff3c4'], t)
G.tex('stream', 128, 512, stream)
for k, (tt, drop) in enumerate(((.30, .05), (.44, .02))):   # what the ears hear is carried to it as arcs of light
    j = int(tt * (EM - 1)); p0 = EP[j] + EN[j] * .05; a0 = lerp(-.5, .35, k); e0 = HOOP + (R_[:, 0] * np.cos(a0) + V(0, 1, 0) * np.sin(a0)) * HR; G.band('stream', [p0, lerp(p0, e0, .5) + V(0, -drop, .09), e0], [.085, .055, .020], V(.35, .9, 0), 'eabR', m=16, mirror=True)
def star(t, x): g = rays(x, 2 * t - 1, .95); c = ramp2(['#ffd070', '#fff6d0'], g * 1.4); return c, g * smooth(1, .85, np.hypot(x, 2 * t - 1)), c
G.tex('star', 192, 192, star); G.sprite('star', HOOP + HN * .01, .11, 'orb0')
for i in range(12): a_ = i * 2.4; r_ = .06 + .16 * ((i * 5) % 9) / 9; G.sprite('star', HOOP + V(np.cos(a_) * r_, .10 + .035 * i, .02 * np.sin(a_ * 2)), (.020, .030, .024, .038)[i % 4], 'orb0')
# ================================================================ the tail: fur, then sunbeam
TT_ = unit3(np.gradient(TL, axis=0)); TU = unit3(np.cross(TT_, X_)); TU = TU * np.sign(TU[:, 1:2] + 1e-6)
for r_ in range(15):
    t = .06 + .60 * r_ / 14; j = int(t * 72); T = TT_[j]; rad = np.interp(t, np.linspace(0, 1, 73), TR); m_ = 11
    for i in range(m_):
        a_ = (i + .5 * (r_ % 2)) / m_ * TAU; o = X_ * np.sin(a_) + TU[j] * np.cos(a_); L = np.interp(t, [0, .15, .4, .7], [.11, .21, .34, .42]) * rg.uniform(.85, 1.2); p = TL[j] + o * rad * .75; T2 = TT_[min(72, j + 14)]; bend = np.interp(t, [0, .4, .7], [.36, .30, .20]); G.petal([p, p + (T + o * bend) * L * .35, p + (lerp(T, T2, .6) + o * bend * .9) * L * .7, p + (T2 + o * bend * .55) * L], o, L * .135, 'ray2' if r_ < 5 else 'ray', f'tail{min(5, j // 12)}', 'lock', m=8, q=3, cup=.35)
def beam(t, x): ax = np.abs(x); s = nz(t, x, .9, 5, 21, 3); core = np.exp(-(x / .38) ** 2); al_ = 1.25 * (.60 * core + .40 * smooth(.42, .68, s)) * smooth(1, .45, ax) * smooth(0, .10, t) * smooth(1., .18, t) ** 1.15; return ramp2(['#ffd070', '#ffe7a4', '#fff6d0', '#ffe6d8', '#ffd0d8'], t), al_, ramp2(['#ffb844', '#ffd978', '#fff0b8', '#ffd8b8', '#ffb8b8'], t) * .95
G.tex('beam', 256, 768, beam); DB = unit(V(0, .62, -.60))
for i in range(22):
    a_ = (i + .5) / 22 * TAU * 3.0; k = np.sqrt((i + .5) / 22); o = X_ * np.sin(a_) + unit(np.cross(DB, X_)) * np.cos(a_); j = 40 + (i * 3) % 18; p = TL[j] + o * .045 * k; d = unit(DB + o * .46 * k); L = lerp(1.05, .72, k) * rg.uniform(.9, 1.1); q = unit(np.cross(d, V(.5, .2, .85))); G.band('beam', [p - d * .04, p + d * L * .5, p + d * L], [.040, .085, .140], q, f'tail{min(5, j // 12)}', m=8, n=5)
for i in range(16): k = rg.uniform(.1, 1.); a_ = rg.uniform(0, TAU); p = TL[58] + DB * k * .62 + (X_ * np.sin(a_) + V(0, np.cos(a_), np.cos(a_) * .5)) * (.05 + .16 * k); G.sprite('star', p, rg.choice([.018, .026, .036]), 'tail5')
# ================================================================ the eye: a still dark pool with the same ripples in it
def eye(x, y, shape, **k):
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, ir = .02, .0, .64; r = np.hypot(x - ix, y - iy) / ir; dy = (y - iy) / ir
    c = ramp2(['#ffd66a', '#f79a3a', '#b8502e', '#6a2440', '#3a1438'], .5 + .56 * dy + .05); rp = np.exp(-((((r - .50) / .17) % 1 - .5) / .20) ** 2) * smooth(.48, .56, r) * smooth(1.02, .92, r) * smooth(.75, -.35, dy); c = mix(c, hexc('#ffe9a0'), rp * .70); c = mix(c, hexc('#3a1430'), smooth(.93, 1.02, r) * .85); e = c * (.35 * smooth(.4, -.9, dy) + .30 * rp)[..., None] * smooth(1., .92, r)[..., None]
    p = smooth(1.06, .94, r / .50); c = mix(c, hexc('#1c0a1e'), p); e = e * (1 - p)[..., None]; inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(hexc('#4a1c30'), c.shape), c, inn); e = e * inn[..., None]; up = .035 + .075 * smooth(-.10, .34, y); return alive(np.dstack([c, smooth(.012, -.012, d - up)]), e, x, y, iris=(ix, iy, ir), pupil=(.50, .50), calm=.6, edge=.08, glow=.8)
hero_.eye_paint = eye
for y, z, L, dy in ((-.060, .235, .17, .12), (-.072, .228, .15, -.12)): p, n = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .05)); K.hard2([p - d * .006, p + d * L * .5 + V(0, .010, 0), p + d * L + V(0, -.004, -.05)], [.0014, .0010, .0003], 'rim', 'head', n=10, seg=5)
# ================================================================ the pose: one paw stopped in the air, the head tipped, one ear still turning
K.pose = dict(spine=[D(-1), .04, 0], chest=[D(-2), .06, 0], neck=[D(-3), .02, D(4)], head=[D(4), -.08, D(11)], eaaR=[D(2), .16, D(-4)], eabR=[D(3), .06, D(-2)], eaaL=[D(-3), .20, D(3)], eabL=[D(-3), .10, D(2)], orb0=[0, 0, D(-6)], tail0=[D(4), -.55, 0], tail1=[0, -.28, 0], tail2=[0, -.12, 0])
CH = [('spine', b.bones[b.names['spine']][2]), ('chest', b.bones[b.names['chest']][2])]
plant(K, 'f', FR, (-.060, .034, .180), -1, CH); _, Gc = world(K, CH, V(0, 0, 0)); aim(K, 'f', FR, [(.16, -.30, .94), (.06, -.96, .16), (0, -.62, -.78)], 1, Gc)
plant(K, 'b', BK, (.094, .034, -.205), 1, (), (0, -1, .33)); plant(K, 'b', BK, (-.096, .034, -.320), -1, (), (0, -1, .33))
from wonder import wonder
wonder(K, flow=['ray'], trace='light', power='orb0', reach=.22)
G.install(); K.save(res=.0060, tris=30000)
