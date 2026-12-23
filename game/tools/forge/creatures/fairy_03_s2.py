"""FAIRY 3, stage 2. VELVASQUIRE, who falls forward whenever he salutes.
ONE IDEA: the lance has arrived before the strength to carry it. He holds it with both hands, it is longer than he is, and the point has just found the grass again.
CLEAR MARK of the family: the clover with its pale chevron and the pollen that wants to become a lance. Velvabee has the leaf as a shield and three round grains; here the leaves sit crooked on his shoulders and the pollen has become one long lance with a bend in it; in Velvalier both obey.
Power: the blossom in his breast has opened halfway, golden dust runs from it along the lance, and only the last bit of the point is already light.
SHAPE MOTIF: round body on long thin legs against one long line. COLOUR: moss green, gold and cream."""
import os; os.environ['STAGE'] = '2'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from scipy.ndimage import gaussian_filter
from eyes import alive
from fairykit import borrow, stretch, pelt, gleam
G_ = globals(); stretch(G_, 'fairy_03', 'TAU = 2 * np.pi', "K = Knight('fairy_03')")
K = Knight('fairy_03_s2'); b = K.b; B = b.bone
stretch(G_, 'fairy_03', "K.pal('leaf',", '# ====')
# ================================================================ the body: a small ball in front, an egg behind, and legs that have grown first
K.S, K.L, K.H = .85, .35, 1.04; H = K.H; h = K.h; K.alive = .05; K.shade = (.88, .84, .66); HC = K.hc = V(0, .880, .235); TC = V(0, .640, .030); K.nb = V(0, .76, .14); K.nk = [K.nb]
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.08, -.08)); B('jaw', 'head', h(0, -.10, .04)); B('tail0', 'chest', V(0, .590, -.130)); B('tail1', 'tail0', V(0, .500, -.330))
b.ell('chest', TC, [.190, .195, .190], .06, rot(-18)); b.ell('chest', TC + V(0, .050, .090), [.140, .145, .110], .07); b.cap('chest', TC + V(0, .08, .06), h(0, -.05, -.05), .105, .100, .07)
b.cap('tail0', V(0, .595, -.110), V(0, .560, -.200), .125, .190, .06); b.ell('tail0', [0, .535, -.260], [.205, .200, .190], .05, rot(20)); b.ell('tail1', [0, .455, -.410], [.135, .130, .130], .07); b.ell('tail1', [0, .405, -.500], [.050, .050, .050], .05)
LG = [[V(.110, .665, .130), V(.215, .580, .230), V(.175, .565, .355), V(.150, .580, .410)], [V(.125, .520, .040), V(.330, .600, .120), V(.355, .235, .190), V(.385, .020, .250)], [V(.120, .500, -.080), V(.360, .610, -.230), V(.430, .235, -.350), V(.475, .020, -.375)]]; LN = ('b', 'l1', 'l2')
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'{LN[i]}{q}', pr, p); pr = f'{LN[i]}{q}'
    a, k_, w_, t_ = l; z = .85 if i == 0 else 1.; n_ = LN[i]; b.cap(n_ + 'aR', a, lerp(a, k_, .5), .042 * z, .035 * z, .03); b.cap(n_ + 'aR', lerp(a, k_, .5), k_, .035 * z, .0180 * z, .02); b.ell(n_ + 'bR', k_, V(1, 1, 1) * .0225 * z, .010); md = lerp(k_, w_, .55); b.cap(n_ + 'bR', k_, md, .0170 * z, .0215 * z, .010); b.cap(n_ + 'bR', md, w_, .0215 * z, .0125 * z, .010); b.ell(n_ + 'cR', w_, V(1, 1, 1) * .0170 * z, .008)
    for j in range(3): b.cap(n_ + 'cR', lerp(w_, t_, .10 + .28 * j), lerp(w_, t_, .30 + .28 * j), .0120 * z, .0155 * z, .006)
    b.ell(n_ + 'cR', t_ + V(0, .004, .003), V(.021, .017, .025) * z, .010)
    if i:
        d_ = unit((t_ - w_) * V(1, .10, 1) + V(0, 0, .02)); sd_ = unit(np.cross(d_, V(0, 1, 0)))      # two hooks on every foot
        for g in (-1, 1): K.hard2([t_ + V(0, .004, 0), t_ + d_ * .018 + sd_ * g * .012 + V(0, .006, 0), t_ + d_ * .034 + sd_ * g * .016 - V(0, .010, 0)], [.0080, .0056, .0008], 'claw', n_ + 'cR', n=8, seg=7)
K.claws = []; K.nos = []; K.nz = .25
# ================================================================ the head: as big as the rest of him, eyes like two drops of dark honey
c_, e_ = K._c, K._e
e_('head', (0, .024, -.016), (.200, .172, .168), .07); e_('head', (.082, -.044, .036), (.094, .080, .090), .07); c_('head', (0, -.030, .100), (0, -.052, .166), .060, .037, .05); e_('jaw', (0, -.084, .112), (.030, .019, .042), .035)
EYES['knight'] = [(-.80, -.28), (-.84, .22), (-.54, .68), (-.02, .90), (.50, .76), (.80, .28), (.78, -.28), (.46, -.74), (-.04, -.90), (-.54, -.72)]; EYES['big'] = EYES['knight']
EA, EL = (.128, -.002, .108), (.72, .03, .70); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(-5); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + ed * .034 * H, V(.096, .106, .028) * H, .040 * H, ER_, -1); b.ell('head', ep - ed * .0560 * H, V(.0900, .1000, .0610) * H, .009 * H, ER_)
K.my = lambda P: K.hc[1] + (-.076 + .010 * np.clip((K.hc[2] + .18 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
K.look('knight', at=EA, look=EL, size=.0880, top='#22300f', low='#ffd45e', tilt=-5, lid=0, iris=(.0, .0, 1.02), lash='#141c0a')
borrow(G_, 'fairy_03', 'cells', 'clover_eye'); hero_.eye_paint = clover_eye; K.freeze()
stretch(G_, 'fairy_03', '# ================================================================ helpers', '# ================================================================ four clear wings')
borrow(G_, 'fairy_03', 'wing', 'leaf', 'bloom', change={'wing': [('.0125 - .0088 * u', '.0082 - .0056 * u'), ('np.sin(9 * x + 5 * t) * t', 'np.sin(11 * x + 7 * t) * t * .9')]})
# ================================================================ half-grown wings, still a little creased
SM = dict(L=WL * .46, lead=lambda t: FORE['lead'](t) * .50, trail=lambda t: FORE['trail'](t) * .52); S2 = dict(L=WH * .46, lead=lambda t: HIND['lead'](t) * .50, trail=lambda t: HIND['trail'](t) * .52); WR = V(.105, .785, -.030); K.pair('wa', 'chest', WR); K.pair('wb', 'chest', WR + V(.005, -.030, -.055)); wing(SM, 'fore', WR, V(.70, .56, -.46), V(.12, -.55, -.80), 'waR', .16); wing(S2, 'hind', WR + V(.005, -.030, -.055), V(.80, .12, -.58), V(0, -.75, -.55), 'wbR', .14)
# ================================================================ fur, long and loose, in bands
KQ = K.dec[0]; LP = [np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 20)[:, None]) for k in range(3)]) for l in LG]; LQ = [cKDTree(q) for q in LP]; BC = dict(fd='#5a7a36', fg='#87a24e', fa='#df9826', fb='#f6c044', fc='#f9e8c0')
def zone(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; ld = np.array([z.query(A)[0] for z in LQ]); lj = np.array([z.query(A)[1] for z in LQ]); wh = ld.argmin(0); hd = np.linalg.norm(q / V(1.04, .95, 1.), axis=1) < .222; return np.where((ld.min(0) < .046) & (np.choose(wh, list(lj)) > 6), 3, np.where(hd, 2, 1)), wh, np.choose(wh, list(lj))
def bands(P):
    z, wh, j = zone(P); q = (P - K.hc) / H; x = np.abs(q[:, 0]); w = .016 * (noise3(P, 26., 2) - .5); y = -P[:, 2] - .45 * (P[:, 1] - .56) + w; bd = np.array(['fb', 'fd', 'fg', 'fc', 'fb', 'fd', 'fg', 'fc'])[np.searchsorted([-.080, .010, .085, .150, .235, .310, .370], y)]
    v = 5.2 * np.maximum(x - .012, 0) + 5.0 * np.clip(q[:, 1] + .010, 0, 1) + 4.0 * np.clip(.105 - q[:, 2], 0, 1) + 6 * w; return np.where(z == 1, bd, np.where(z == 2, np.array(['fc', 'fb', 'fg'])[np.searchsorted([.30, .66], v)], np.where(j < 24, 'fg', 'fd')))
def fur():
    HT = h(0, -.050, .185); ht = lambda P: np.linalg.norm(P - HT, axis=1) / H; z_ = lambda P: zone(P)[0]
    def keep(P, N):
        z, wh, j = zone(P); q = P - ep; x, y = q @ KQ['u'] / KQ['z'], q @ KQ['v'] / KQ['z']; return ~((z == 2) & (((np.hypot(x / .92, y / 1.02) < 1.) & (P[:, 0] > .04)) | ((np.abs(P[:, 1] - K.my(P)) < .007) & (P[:, 2] - K.hc[2] > .12)))) & ~((z == 3) & (j > 33 + 5 * (noise3(P, 90., 1) - .5))) & ~((P[:, 1] < .20) & (z == 1))
    def flow(P, N):
        z, wh, j = zone(P); q = (P - K.hc) / H; f = q - V(0, -.045, .20); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, -.20, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .20, -.2) * smooth(.04, .12, q[:, 1])[:, None]; lg = np.where((j < 20)[:, None], np.array([unit(l[1] - l[0]) for l in LG])[wh], np.array([unit(l[2] - l[1]) for l in LG])[wh]); return np.where((z == 2)[:, None], f, np.where((z == 3)[:, None], lg, V(0, -.45, -1.) * np.ones((len(P), 1))))
    pelt(K, (0, .28, -.56), (.42, 1.12, .50), keep, flow, lambda P, N: np.where(z_(P) == 2, lerp(.012, .050, smooth(.03, .22, ht(P))), np.where(z_(P) == 3, .032, .062 + .036 * smooth(.640, .710, P[:, 1]) * smooth(.0, .08, P[:, 2]))), lambda P, N: np.where(z_(P) == 2, lerp(.0072, .0150, smooth(.03, .20, ht(P))), np.where(z_(P) == 3, .0135, .0205)),
         lambda P, N: ['head' if z == 2 else LN[w] + ('aR' if j < 20 else 'bR') if z == 3 else 'tail1' if y < -.34 else 'tail0' if y < -.13 else 'chest' for z, w, j, y in zip(*zone(P), P[:, 2])], lambda P, N: bands(P), lift=lambda P, N: np.where(z_(P) == 2, .13, .24), width=.125, sway=.14, n0=120000)
fur()
# ================================================================ long fluff at throat and tail
for k, (y, z, As, L, w, nm, li) in enumerate(()):
    for a in As: q, _ = K.hit(V(0, y, z), V(np.sin(D(a)), -.05, np.cos(D(a))), .5); down(q, V(.35 * np.sin(D(a)), -1, .10), L, w, 'chest', li, a > 1, m=9, n=4, name=nm)
for e_l, As in ((40, (0, 60, 120, 180)), (0, (30, 90, 150)), (-35, (60, 120))):
    for a in As: q, _ = K.hit(V(0, .440, -.42), V(np.sin(D(a)) * np.cos(D(e_l)), np.sin(D(e_l)), -np.abs(np.cos(D(a))) * np.cos(D(e_l)) - .2), .4); down(q, V(.3 * np.sin(D(a)), -.3, -1), .085, .026, 'tail1', .40, np.sin(D(a)) > .06, m=8, n=4, name='cream')
# ================================================================ a bud of pollen in his breast
SP, SN = K.hit(V(0, .640, .06), V(.0, .0, 1.), .5); SP = SP + SN * .030; bloom(SP, SN + V(0, .10, 0), .064, 'chest', False, 'floret', ((12, 5), (34, 9), (58, 12), (80, 13))); sprite(SP + SN * .050, .115, 'chest', 'light')
# ================================================================ feelers: long already, the plume at their ends only half open
AN = catmull([h(.050, .155, .080), h(.088, .262, .140), h(.140, .335, .130), h(.196, .365, .050), h(.232, .350, -.040)], 24); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[12]); u = np.linspace(0, 1, 24); r_ = np.interp(u, [0, 1], [.0088, .0036]); rope(AN[:13], r_[:13], u[:13], 'feel', 'anaR', V(1, 0, 0), 6); rope(AN[11:], r_[11:], u[11:], 'feel', 'anbR', V(1, 0, 0), 6)
Ta = unit3(np.gradient(AN, axis=0)); up_ = V(.25, .9, .30); Sa = unit3(up_ - Ta * (Ta @ up_)[:, None]); s_ = slice(12, 24); m = 12; U_ = np.tile(np.linspace(0, 1, m)[:, None], (1, 5)); X_ = np.tile(np.linspace(-1, 1, 5)[None], (m, 1)); wd = PchipInterpolator([0, .2, .55, .85, 1], [.20, .70, 1., .70, .15])(U_[:, 0]) * .026; Na = np.cross(Ta, Sa)[s_]; sheet('plume', AN[s_][:, None] + Sa[s_][:, None] * (wd[:, None] * X_)[..., None] + Na[:, None] * (.25 * wd[:, None] * np.abs(X_))[..., None], np.tile(Na[:, None], (1, 5, 1)), U_, X_ * .5 + .5, [('anbR', np.ones_like(U_))], True)
CR = h(.012, .148, -.024); CA = unit(V(-.24, 1, -.18)); CX = unit(np.cross(CA, V(0, 0, 1))); CZ = np.cross(CX, CA); CZ = CZ * np.sign(CZ[2]); RC = .150 * H; circ = lambda a, r=RC, y=0.: CR + (CX * np.sin(D(a)) + CZ * np.cos(D(a))) * r + CA * y; a = np.linspace(0, 360, 73)
for ph in (0, np.pi): rope(np.stack([circ(q, RC + .0095 * np.cos(D(q) * 9 + ph), .0095 * np.sin(D(q) * 9 + ph)) for q in a]), .0062 + 0 * a, a / 360., 'stem', 'head', CA, 6)
for a_, r, pl in ((18, .050, 'floretc'), (150, .036, 'floret'), (-96, .042, 'floretc')): d = unit(circ(a_, 1.) - CR + CA * 1.10); bloom(circ(a_, RC + .004, .014), d, r, 'head', False, pl)
for i, (a_, r) in enumerate(((-14, .044), (48, .048), (100, .042), (-60, .046), (-140, .044), (200, .042))): d = unit(circ(a_, 1.) - CR); leaf(circ(a_, RC + .010, .004), unit(CA * .55 + d * .8), CA * .7 + d * .5, r, 'head', False, i, .1)
# ================================================================ shoulder leaves: too big, and never both straight
borrow(G_, 'fairy_03', 'trefoil', change={'trefoil': [("bone, 'lobe', cup=-.16, m=14, q=9, mirror=True", "bone, 'lobe', cup=-.16, m=14, q=9, mirror=False")]}); PW['lobe'] = ([0, .12, .34, .60, .80, .93, 1], [.12, .34, .72, .98, 1., .78, .40])
for s_, d_, L_ in ((1, V(.62, -.70, .52), .185), (-1, V(-.20, -1., -.25), .175)): P, N = skin_rays(np.array([TC + V(.02 * s_, .04, .03)]), unit3(np.array([V(s_, .75 if s_ > 0 else .55, .18)])), .4); trefoil(P[0] + N[0] * .030, N[0], d_, L_, 'chest', .10)
# ================================================================ the lance: longer than he is, with a bend in it. Both hands hold it, the point has found the grass
HL, HR = LG[0][3] * V(-1, 1, 1), LG[0][3]; GF = unit(V(-.16, -.60, .92)); GP = lerp(HL, HR, .5) + V(0, -.018, .016); B('joust', 'chest', GP); sl_ = np.linspace(-.62, .80, 60); sd_ = unit(np.cross(GF, V(0, 1, 0))); LC = GP + GF * sl_[:, None] + sd_ * (.030 * np.sin(sl_ * 4.2))[:, None] + V(0, 1, 0) * (.038 * np.sin(sl_ * 3.1 + .4))[:, None]; LC[:, 1] = np.maximum(LC[:, 1], .012)
K.pal('spear', ['#7a4616', '#b87420', '#e0a234', '#f7cf62', '#fff2c0'], rough=.75, glow=(.0, .34)); rope(LC, np.interp(sl_, [-.62, -.58, -.50, -.10, .08, .16, .50, .80], [.004, .022, .015, .0155, .016, .036, .020, .0020]), np.linspace(0, 1, 60), 'spear', 'joust', V(0, 1, 0), 10)
sp_ = np.linspace(.18, .74, 80); Lc = np.stack([np.interp(sp_, sl_, LC[:, k]) for k in range(3)], 1); rs_ = np.interp(sp_, [.16, .50, .80], [.036, .020, .002]) + .0015; Qg = align(GF); gs_ = (sp_ - .18) * 38; rope(Lc + (Qg[:, 0] * np.cos(gs_)[:, None] + Qg[:, 2] * np.sin(gs_)[:, None]) * rs_[:, None], np.interp(sp_, [.18, .74], [.0060, .0022]), np.linspace(.0, .7, 80), 'stem', 'joust', GF, 5); sprite(LC[-1] + V(0, .012, 0), .090, 'joust', 'light')
for k in range(3): g = (k + .2) / 5 * TAU + .8; e = Qg[:, 0] * np.cos(g) + Qg[:, 2] * np.sin(g); q = GP + GF * .125; petal([q + e * .020, q + e * .056 - GF * .004, q + e * .088 - GF * .028, q + e * .104 - GF * .064], GF + e * .3, .046, 'leaf', 'joust', 'lobe', cup=.22, m=11, q=7, th=.003)
for s_, z_ in ((1, .035), (-1, -.045)):      # two hands, three small claws each
    t_ = LG[0][3] * V(s_, 1, 1); c0 = GP + GF * z_; e0 = unit((t_ - c0) - GF * ((t_ - c0) @ GF)); f0 = np.cross(GF, e0)
    for j in (-1, 0, 1): K.hard2([t_] + [c0 + GF * j * .016 + (e0 * np.cos(a) + f0 * np.sin(a) * (1 if j else -1)) * r for a, r in ((.5, .026), (1.4, .026), (2.4, .023))], [.0100, .0088, .0070, .0012], 'claw', 'joust', mirror=False, n=10, seg=6)
for i in range(16): u = (i + .5) / 16; j = int(8 + u * 50); q = LC[j]; sprite(q + V(rg.uniform(-.05, .05), rg.uniform(.02, .09), rg.uniform(-.05, .05)), (.011, .017, .013, .024)[i % 4], 'joust')
# ================================================================ the mouth
K.pal('tong', ['#2c1a10', '#5a3a1a', '#8a5a22']); K.hard2([h(.0195, -.060, .170), h(.0240, -.077, .184), h(.0215, -.095, .190), h(.0145, -.110, .188)], [.0058, .0056, .0040, .0008], 'tong', 'jaw', n=12, seg=8)
# ================================================================ painting
stretch(G_, 'fairy_03', 'def put(M, name', 'def m_bands(', change=[("z = mix(z, hexc('#eefab8'), np.clip(ch, 0, 1) * .88)", "z = mix(z, hexc('#c4da92'), np.clip(ch, 0, 1) * (.40 + .45 * nz(X * .5 + .5, Y, 16, 16, seed + 5, 3)))"), ('np.clip(ch, 0, 1) * .26 + .05', 'np.clip(ch, 0, 1) * .02 + .05'), ("rough=.25 if mat == 'wingm' else .7", "rough=.25 if mat == 'wingm' else .95")])
def m_bands(A, N, q, P): z = bands(P); ks = ('fd', 'fg', 'fa', 'fb', 'fc'); c = np.array([hexc(BC[k]) for k in ks]); return np.ones(len(A)), c[np.array([ks.index(k) for k in z])], .04
LS = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 40)[:, None]) for k in range(3)])) for l in LG]
borrow(G_, 'fairy_03', 'm_legs', 'm_sun', change={'m_legs': [('smooth(.070, .055, d) * smooth(32, 40, j)', 'smooth(.050, .040, d) * smooth(58, 66, j)'), ("'#35401a'", "'#4a4a22'")], 'm_sun': [('smooth(.42, .05, r)', 'smooth(.20, .03, r)')]})
def m_cheek(A, N, q, P): d = np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(.112, -.092, .110)) / V(.044, .030, .050), axis=1); return smooth(1.1, .3, d) * .8, '#ffb86a', .08
K.coat('#7ea03a', '#6f9234', '#b4c85e', 'fur', .026, .6, tone=.08, gap=.10, nose=None, mouthc='#a8642a', marks=[m_bands, m_legs, m_sun])
# ================================================================ the pose: the salute has begun, and he is already tipping over
K.pose = dict(head=[D(10), .16, D(-7)], anaR=[0, .05, D(-6)], anaL=[.10, 0, D(10)], anbL=[D(-20), 0, D(40)], waR=[0, 0, D(6)], waL=[0, 0, D(-12)], tail0=[D(-10), 0, 0], tail1=[D(-8), 0, 0])
borrow(G_, 'fairy_03', 'euler', 'turn', 'aimleg')
aimleg('l2', LG[2], [(.72, .52, -.45), (.30, -.72, -.62), (.12, -.55, -.82)], 'L')      # one hind leg has left the ground
from wonder import wonder
wonder(K, trace='blossoms', power=tuple(SP + SN * .03), reach=.16)
K.save(tris=30000)
