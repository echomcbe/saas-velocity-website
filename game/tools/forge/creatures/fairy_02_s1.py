"""FAIRY 2, stage 1. CHRYSALIE, whom everything surprises.
ONE IDEA: a loose pane of coloured glass has come alive, has sat down on her feeler and is bigger than her own wings. She has never seen anything like it.
CLEAR MARK of the family: the rose window. Chrysalie has two of its panes on each side and calls them wings; in Chrysabel the window is there but only its middle has any colour yet; in Chrysalora it is whole.
Power: a drop of warm light in her breast, and the glass butterfly that came because of it.
SHAPE MOTIF: beads on a string, big, small, smaller. COLOUR: cream and rose fur, lilac in the folds, one pane of apricot and one of turquoise."""
import os; os.environ['STAGE'] = '1'
import sys, json, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit as kit_, hero as hero_
from PIL import Image
from scipy.ndimage import gaussian_filter
from eyes import alive
from fairykit import borrow, stretch, pelt
G_ = globals(); stretch(G_, 'fairy_02', 'TAU = 2 * np.pi', "K = Queen('fairy_02')")
K = Queen('fairy_02_s1'); b = K.b; B = b.bone
stretch(G_, 'fairy_02', "K.pal('fur', [", '# ====')
# ================================================================ the body: a ball, and a caterpillar's tummy that still curls up under it
K.S, K.L, K.H = .5, .2, 1.0; H = K.H; h = K.h; K.alive = .05; K.shade = (1., .84, .92); HC = K.hc = V(0, .505, .100); TC = V(0, .318, .000); K.nb = V(0, .42, .04); K.nk = [K.nb]; K.lift = .04
B('root', None, [0, 0, 0]); B('chest', 'root', TC); B('head', 'chest', h(0, -.10, -.06)); B('jaw', 'head', h(0, -.09, .06))
b.ell('chest', TC, [.158, .148, .148], .05); b.ell('chest', TC + V(0, .030, .050), [.120, .105, .100], .05)
AB = catmull([V(0, .270, -.004), V(0, .195, -.012), V(0, .122, .010), V(0, .072, .066), V(0, .068, .140), V(0, .100, .196)], 41); AT = unit3(np.gradient(AB, axis=0)); AI = np.cross(V(1, 0, 0) * np.ones((41, 1)), AT); AI = AI * np.sign(AI[0, 2]); par = 'chest'; BD = ((6, .146), (15, .134), (24, .114), (32, .088), (39, .058))      # five beads
for i in range(4): B(f'tail{i}', par, AB[(0, 11, 20, 29)[i]]); par = f'tail{i}'
for k, (j, r) in enumerate(BD): b.ell('chest' if k == 0 else f'tail{k - 1}', AB[j], [r * 1.04, r * .80, r], .014, align(AT[j]))
for k, (j, r) in enumerate(BD[1:4]):      # small soft feet on the inside of the curl
    p = AB[j] + V(r * .42, 0, 0) + AI[j] * r * .86; q = p + V(.008, 0, 0) + AI[j] * .026; K.pair(f'p{k}', f'tail{k}', p); b.cap(f'p{k}R', p - AI[j] * .02, q, .0215, .0150, .010)
LG = [[V(.108, .362, .080), V(.160, .322, .150), V(.124, .336, .214), V(.096, .356, .238)], [V(.116, .290, .070), V(.166, .240, .126), V(.136, .234, .184), V(.112, .244, .206)]]; ARM = ('hold', 'b')
for i, l in enumerate(LG):
    pr = 'chest'
    for q, p in zip('abc', l): K.pair(f'{ARM[i]}{q}', pr, p); pr = f'{ARM[i]}{q}'
    a, k_, w_, t_ = l; n_ = ARM[i]; b.cap(n_ + 'aR', a, k_, .034, .027, .03); b.cap(n_ + 'bR', k_, w_, .027, .0200, .016); b.cap(n_ + 'cR', w_, t_, .0190, .0125, .010)
K.claws = []; K.nos = []; K.nz = .26
# ================================================================ the head: bigger than all the rest, eyes that have just opened wide
c_, e_ = K._c, K._e
e_('head', (0, .028, -.014), (.200, .182, .176), .07); e_('head', (.082, -.048, .040), (.090, .076, .086), .07); c_('head', (0, -.030, .100), (0, -.050, .150), .054, .036, .05); e_('head', (0, -.030, .188), (.0150, .0110, .0100), .008); e_('jaw', (0, -.084, .108), (.030, .020, .042), .035)
stretch(G_, 'fairy_02', "EYES['queen'] = [", "K.look('queen'"); EYES['big'] = EYES['queen']
EA, EL = (.126, .004, .106), (.72, .05, .69); ed = unit(V(*EL)); eu = unit(np.cross(V(0, 1, 0), ed)); ev = np.cross(ed, eu); t6 = D(4); eu, ev = eu * np.cos(t6) + ev * np.sin(t6), ev * np.cos(t6) - eu * np.sin(t6); ER_ = np.stack([eu, ev, ed], 1); ep = K.drop(b.arrays(), [h(*EA)], ed)[0]
b.ell('head', ep + (ed * .030 + ev * .002) * H, V(.121, .106, .028) * H, .042 * H, ER_, -1); b.ell('head', ep - ed * .0600 * H, V(.1170, .1040, .0640) * H, .010 * H, ER_)
K.my = lambda P: K.hc[1] + (-.079 + .008 * np.clip((K.hc[2] + .17 * K.H - P[:, 2]) / (.06 * K.H), 0, 2) ** 2) * K.H
K.look('queen', at=EA, look=EL, size=.0780, top='#0a3a5a', low='#4fe0d4', tilt=4, lid=0, iris=(.02, -.02, .60), lash='#2a0d3a')
borrow(G_, 'fairy_02', 'rose_eye', change={'rose_eye': [('pupil=(.40, .47)', 'pupil=(.46, .54)'), ("dy * .94) / .47)", "dy * .94) / .54)")]}); hero_.eye_paint = rose_eye; K.freeze()
# ================================================================ thin things
stretch(G_, 'fairy_02', '# ================================================================ thin things', '# ================================================================ the four wings'); RECT = {k: (m_, *[c // 2 for c in q]) if m_ == 'glass' else (m_, *q) for k, (m_, *q) in RECT.items()}; SZ['glass'] = 1024      # her panes are small, half the picture is enough
borrow(G_, 'fairy_02', 'FO', 'HO', 'SC', 'OUT', 'rope', 'down', 'tuft', 'fly')
def pane(nm, bone, o, d, s, L, w, bend, m=13, n=7):
    """One pane of the window as a wing: a petal of glass, softly cupped."""
    d = unit(d); s = unit(s - d * (s @ d)); nn = np.cross(d, s); t, x = np.mgrid[0:m, 0:n] / V(m - 1, n - 1)[:, None, None]; X_ = x * 2 - 1; P = o + d * (L * t)[..., None] + s * (w * (.45 + .55 * smooth(0, .5, t)) * X_)[..., None] + nn * (bend * L * t ** 2 + .16 * w * X_ ** 2 + .05 * w * np.sin(7 * t + 2 * X_))[..., None]
    N = unit3(np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))); sheet(nm, P, N, t, x, [(bone, np.ones_like(t))], True)
WR = V(.086, .400, -.098); K.pair('wa', 'chest', WR); K.pair('wb', 'chest', WR + V(.004, -.040, -.012)); pane('gowna', 'waR', WR, V(.74, .60, -.30), V(-.55, .80, .0), .235, .070, .10); pane('gownb', 'wbR', WR + V(.004, -.040, -.012), V(.90, -.12, -.36), V(.10, .95, .1), .165, .052, .10)
# ================================================================ fur: long on breast and head, short on the tummy, darker in the folds
KU, KV, KZ = K.dec[0]['u'], K.dec[0]['v'], K.dec[0]['z']; eyexy = lambda A: (((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KU) / KZ, ((np.c_[np.abs(A[:, 0]), A[:, 1:]] - ep) @ KV) / KZ)
LQ = [cKDTree(np.vstack([lerp(l[k], l[k + 1], np.linspace(0, 1, 20)[:, None]) for k in range(3)])) for l in LG]; AQ = cKDTree(AB); BJ, BR = np.array([q[0] for q in BD]), np.array([q[1] for q in BD])
def zone(P):
    """1 body, 2 head, 3 arm; which arm; place on it; place on the string of beads."""
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = (P - K.hc) / H; ld = np.array([z.query(A)[0] for z in LQ]); lj = np.array([z.query(A)[1] for z in LQ]); wh = ld.argmin(0); j = np.choose(wh, list(lj)); hd = np.linalg.norm(q / V(1.04, .95, 1.), axis=1) < .222; return np.where((ld.min(0) < .038) & (j > 8), 3, np.where(hd, 2, 1)), wh, j, AQ.query(P)[1]
def tone(P):
    z, wh, j, u = zone(P); q = (P - K.hc) / H; f = np.abs(u[:, None] - BJ[None]).min(1) / 5.; back = np.clip(-((P - AB[u]) * AI[u]).sum(1) / .12, -1, 1); n1 = noise3(P, 14., 3) - .5
    return np.clip(np.where(z == 2, .04 + 2.2 * np.clip(-.02 - q[:, 2], 0, 1) + .35 * smooth(-.030, -.120, q[:, 1]), np.where(z == 3, .42, .18 + .34 * back + .42 * f ** 2 * (P[:, 1] < .27) + .30 * smooth(.0, -.12, P[:, 2]))) + .26 * n1, 0, 1)
def fur():
    HT = h(0, -.045, .175); ht = lambda P: np.linalg.norm(P - HT, axis=1) / H; z_ = lambda P: zone(P)[0]
    def keep(P, N):
        z, wh, j, u = zone(P); q = (P - K.hc) / H; x, y = eyexy(P); inner = ((P - AB[u]) * AI[u]).sum(1) / np.interp(u, BJ, BR); return ~((z == 2) & ((np.hypot((x - .05) / 1.42, (y - .05) / 1.26) < 1.) | (ht(P) < .034))) & ~((z == 3) & (j > 42)) & ~((z == 1) & (P[:, 1] < .24) & (inner > .62) & (np.abs(P[:, 0]) < .085))
    def flow(P, N):
        z, wh, j, u = zone(P); q = (P - K.hc) / H; f = q - V(0, -.045, .20); f = f / (np.linalg.norm(f, axis=1, keepdims=True) + 1e-9) + V(0, -.20, 0) * smooth(.02, -.10, q[:, 1])[:, None] + V(0, .20, -.2) * smooth(.04, .12, q[:, 1])[:, None] + V(0, -.25, -.60) * smooth(.05, .11, np.abs(q[:, 0]))[:, None]
        lg = np.where((j < 20)[:, None], np.array([unit(l[1] - l[0]) for l in LG])[wh], np.array([unit(l[2] - l[1]) for l in LG])[wh]); return np.where((z == 2)[:, None], f, np.where((z == 3)[:, None], lg + V(0, -.3, 0), AT[u]))
    s_ = lambda P: np.where(np.linalg.norm(P - HP, axis=1) < .062, 'pg', np.array(['pa', 'pb', 'pc', 'pd'])[np.clip((tone(P) * 4).astype(int), 0, 3)])
    pelt(K, (0, .0, -.18), (.26, .74, .32), keep, flow, lambda P, N: np.where(z_(P) == 2, lerp(.011, .040, smooth(.03, .22, ht(P))), np.where(z_(P) == 3, .026, lerp(.030, .058, smooth(.14, .30, P[:, 1])))), lambda P, N: np.where(z_(P) == 2, lerp(.0062, .0124, smooth(.03, .20, ht(P))), np.where(z_(P) == 3, .0112, lerp(.0108, .0168, smooth(.14, .30, P[:, 1])))),
         lambda P, N: ['head' if z == 2 else ARM[w] + ('aR' if j < 20 else 'bR') if z == 3 else 'chest' if y > .25 else f'tail{min(3, max(0, int((u - 10) // 9)))}' for z, w, j, u, y in zip(*zone(P), P[:, 1])], lambda P, N: s_(P), lift=lambda P, N: np.where(z_(P) == 2, .11, .20), width=.125, sway=.11, n0=130000)
HP, HN = K.hit(V(0, .322, .02), V(0, .06, 1.), .4); HP = HP + HN * .030; fur()
for k, (y, z, As, L, w, nm, li) in enumerate(((.425, .020, (0, 30, 60, 90, 120), .120, .036, 'downc', .50), (.385, .010, (14, 44, 74, 104), .110, .036, 'downb', .42))):
    for a in As: q, _ = K.hit(V(0, y, z), V(np.sin(D(a)), -.05, np.cos(D(a))), .5); down(q, V(.35 * np.sin(D(a)), -1, .10), L * (1 - .25 * (a < 20)), w, 'chest', li, a > 1, m=9, n=4, name=nm)
for x_, z_, L, nm in ((0, -.060, .130, 'downc'), (.036, -.060, .115, 'downc'), (.016, -.030, .120, 'down'), (0, .010, .100, 'down'), (.034, .000, .090, 'down')): q, n0 = K.hit(h(x_, .03, z_), V(x_ * 2, 1, .05), .4); tuft(q - n0 * .012, V(x_ * 6, 1, .10), V(x_ * 11, .70, -.55), L, .027, 'head', nm, x_ > 0)
# ================================================================ her heart, a drop of light
K.hard2([HP - HN * .010 + V(0, .034, 0), HP + V(0, .015, 0) + HN * .007, HP - V(0, .005, 0) + HN * .009, HP - HN * .005 - V(0, .030, 0)], [.0015, .0140, .0145, .0013], 'heartl', 'chest', mirror=False, n=18, seg=6); sprite(HP + HN * .020, .080, 'chest', 'light')
# ================================================================ feelers: two short ferns. On one of them somebody sits
AN = catmull([h(.050, .165, .062), h(.092, .250, .104), h(.150, .300, .120), h(.206, .300, .094), h(.232, .264, .066)], 28); K.pair('ana', 'head', AN[0]); K.pair('anb', 'ana', AN[12]); u = np.linspace(0, 1, 28); r_ = np.interp(u, [0, .1, 1], [.0088, .0068, .0030]); rope(AN[:14], r_[:14], u[:14], 'feel', 'anaR', V(1, 0, 0), 6); rope(AN[12:], r_[12:], u[12:], 'feel', 'anbR', V(1, 0, 0), 6)
Ta = unit3(np.gradient(AN, axis=0)); Np = np.tile(V(.12, .10, 1.), (28, 1)); Np = unit3(Np - Ta * (Ta * Np).sum(1)[:, None]); Sa = np.cross(Ta, Np); wa_ = PchipInterpolator([0, .12, .40, .74, .93, 1], [.004, .020, .036, .030, .014, .003])(u) * H; X_ = np.tile(np.linspace(-1, 1, 5)[None], (28, 1)); U_ = np.tile(u[:, None], (1, 5))
sheet('plume', AN[:, None] + Sa[:, None] * (wa_[:, None] * X_)[..., None] + Np[:, None] * (.38 * wa_[:, None] * X_ ** 2)[..., None], unit3(Np[:, None] - Sa[:, None] * (.5 * X_)[..., None]), U_, X_ * .5 + .5, hats(['anaR', 'anbR'], U_, [0, .42]), True)
p = AN[16] * V(-1, 1, 1); fly(p + V(0, .018, .006), V(.55, .20, -.10), V(.10, .85, .60), .150, D(38), 'flyc', 'anbL'); sprite(p + V(0, .03, .01), .110, 'anbL', 'light')
for k, (p, s_, nm) in enumerate(((V(.330, .640, .060), .062, 'flya'), (V(-.320, .300, .160), .050, 'flyb'), (V(.250, .120, .170), .044, 'flya'))): B(f'orb{k}', 'root', p); fly(p, V(-.4 + .5 * k, .6, .3), V(.2, .6, .7), s_, D(30 + 9 * k), nm, f'orb{k}')      # three splinters have not decided yet
# ================================================================ a small tongue, still rolled up
TG = np.linspace(0, 1, 34); TT_ = D(80) - TG * D(480); tr = (.0100 - .0074 * TG) * H; TC0 = h(0, -.092, .172); rope(TC0 + V(.80, 0, -.30) * (tr * np.cos(TT_))[:, None] + V(0, 1, 0) * (tr * np.sin(TT_))[:, None], np.linspace(.0036, .0016, 34), np.linspace(.1, .9, 34), 'tongp', 'jaw', V(.35, 0, .94), 6)
stretch(G_, 'fairy_02', '# ================================================================ painting: the rose window', '# ================================================================ the coat')
# ================================================================ the coat
def m_velvet(A, N, q, P): return np.ones(len(A)), ramp(['#fff0e2', '#ffdbe0', '#f2bfe0', '#c698e0', '#9a6cc4'], tone(P)), .08
def m_tummy(A, N, q, P): u = AQ.query(P)[1]; f = np.abs(u[:, None] - BJ[None]).min(1) / 5.; inner = ((P - AB[u]) * AI[u]).sum(1) / np.interp(u, BJ, BR); return smooth(.50, .72, inner) * (P[:, 1] < .27) * smooth(.120, .080, np.abs(P[:, 0])), ramp(['#fff4e4', '#ffe0d2', '#f6b8cc'], f), .06
def m_toes(A, N, q, P): z, wh, j, u = zone(P); return ((z == 3) * smooth(38, 44, j)), '#4a2470', .02
def m_glow(A, N, q, P): d = HP + HN * .04 - P; r = np.linalg.norm(d, axis=1); return smooth(.13, .02, r) ** 1.3 * np.clip((N * d).sum(1) / r + .35, 0, 1) * .6, '#ffc890', .45
borrow(G_, 'fairy_02', 'm_eye', 'eq')
def m_rim(A, N, q, P): return smooth(.30, -.25, N @ V(.10, .10, .98)) * .7, '#ffd2f0', .6
K.coat('#7a4a96', '#9a64b0', '#b884c4', 'fur', .022, .22, tone=.06, gap=.06, nose=None, mouthc='#f3cfd8', marks=[m_velvet, m_tummy, m_toes, K.m_head('#ffa6c0', (.108, -.078, .110), (.036, .024, .050), .8), m_eye, K.m_dots('#ffd07a', [eq(.10, -1.02), eq(.42, -.96)], [.0036, .0030], .8, head=True),
    K.m_head('#7a3a9a', (0, -.028, .1930), (.0170, .0120, .0150), .10), K.m_line('#8a3a86', [(0, -.042, .192), (0, -.054, .190), (0, -.066, .186)], .0028, head=True, taper=False), K.m_line('#a83a7a', [(0, -.0660, .188), (.012, -.0700, .184), (.026, -.0670, .172), (.038, -.0600, .156)], .0030, head=True), m_glow, m_rim])
# ================================================================ the pose: she looks up at the thing on her feeler
K.pose = dict(chest=[D(-4), 0, D(3)], head=[D(-9), D(-4), D(-10)], anaR=[0, .05, D(-4)], anaL=[D(10), 0, D(-16)], anbL=[D(8), 0, D(-8)], waR=[0, 0, D(9)], waL=[0, 0, D(-3)], wbL=[0, 0, D(6)], tail2=[D(-6), .10, 0], tail3=[D(-10), .16, 0], holdaL=[D(-16), 0, D(-6)], holdaR=[D(4), 0, 0])
from wonder import wonder
wonder(K, sky='facets', colors=['#4a1a6e', '#d8329b', '#ffd9a0'], heart=tuple(HP), trace='light', power=tuple(HP + HN * .04), reach=.10)
K.save(tris=26000)
