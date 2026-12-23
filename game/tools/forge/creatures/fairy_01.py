"""FAIRY 1, leader. LAPELUNE, the Midsummer Dancer (lapin = rabbit, lune = moon).
ONE IDEA: people everywhere have seen a hare in the moon. At dusk she sits tall in the meadow and listens, and her own tail rises behind her as that moon. Calm, clever, not quite of this world.
REAL ANIMAL: a white hare on four legs, wearing nothing but fur: haunches folded under a round hip, long hind feet flat, slender straight forelegs, long arched neck, spoon ears as long as her body is high
(the exaggerated feature), eyes at the side of a narrow face, split lip, white scut. The built shape is the neutral stance the game leaps from; the sitting pose is solved with leg IK.
WHY FAIRY: hares really dance in dusk meadows, on the grass where fairy rings of toadstools and midsummer blossom grow.
HER RING: a mane of petals starts small behind the ears, runs over the shoulders and down the back, and leaves the body as a veil that sweeps up like a waxing crescent, thins out to a twig of blossoms and tiny
glowing toadstools and passes behind her neck: her own back closes the moon.
SHAPE MOTIF: the crescent (moon mark, ears, petals, veil). FLOW: one S-line, ears, neck, back, veil. COLOUR: white and pearl first, rose to violet only toward the ends, a little gold light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
GLOW = '#ffb3d0'; TAU = 2 * np.pi; D = np.radians
class Moon(Beast):
    def _pal(s, p, t, x, P, N, wob=0.):
        """Petals: thin silk. Fine veins run from root to tip, the edge is paler where the light comes through."""
        c, hm, ro, em = super()._pal(p, t, x, P, N, wob)
        if p.get('silk'):
            v = np.abs(((x * (4.6 - 1.6 * t) + .5) % 1) - .5) * 2; v = smooth(.80, 1., v) * smooth(.02, .20, t) * smooth(1., .72, t) * smooth(.05, .16, x); c = mix(c, c * .5 + .5 * hexc('#ffffff'), v * p['silk']); hm = hm + .0007 * v; em = em * (1 + .5 * x)[:, None]
        return c, hm, ro, em
K = Moon('fairy_01'); b = K.b; B = b.bone
hx = lambda c: '#%02x%02x%02x' % tuple(int(round(q)) for q in np.clip(c, 0, 255)); rgb_ = lambda c: V(*[int(c[i:i + 2], 16) for i in (1, 3, 5)])
def steps(name, n, stops, **k):
    """n palettes that fade from the first stop to the last. A stop is (root, middle, tip)."""
    for i in range(n): q = i / (n - 1) * (len(stops) - 1); j = min(len(stops) - 2, int(q)); K.pal(f'{name}{i}', [hx(lerp(rgb_(u), rgb_(v), q - j)) for u, v in zip(stops[j], stops[j + 1])], **k); K.pals[f'{name}{i}']['silk'] = .45
steps('m', 9, [('#ffffff', '#fff6fa', '#fbd6e5'), ('#fff7fb', '#fde3ee', '#f0a9cb'), ('#ffeaf3', '#f5bcd7', '#c181cc')], rim='#ffffff', rimw=.05, glow=(.02, .10))
steps('v', 9, [('#fff3f8', '#f6c0d8', '#b672c8'), ('#fbd9e8', '#dd96cb', '#7d4fb8'), ('#f7cfe2', '#e7a6cd', '#a06ccc')], rim='#fff2fa', rimw=.045, glow=(.04, .22))
K.pal('fur', ['#f7f1f8', '#ffffff', '#ffffff']); K.pal('claw', ['#b98aa4', '#ecd3dd']); K.pal('whisk', ['#ffffff', '#efe2f0']); K.pal('twig', ['#fbe9f1', '#e9c4de', '#c79bd6', '#ecd6ea'], glow=.05)
K.pal('stem', ['#efdcec', '#fff8ee'], glow=(.0, .25)); K.pal('cap', ['#ffd27a', '#ffe2a0', '#fff6e8', '#f6b9d2', '#e58ab8', '#c56aae'], glow=(.80, .04)); K.pal('wart', ['#fffaf2'], glow=.12)
K.pal('bloom', ['#f7a8cb', '#ffdfea', '#ffffff'], rib='#f7a0c6', rimw=.08, glow=(.30, .14)); K.pal('heart', ['#ffc14e', '#ffe9a8'], glow=.75)
# ================================================================ the hare, neutral stance: long arched back, tucked waist, folded hind legs
K.S, K.L, K.H = .95, .45, .84; H = K.H; h = K.h; K.alive = .05; K.shade = (.80, .68, .84); HC = K.hc = V(0, 1.350, .690)
NK = [V(0, .990, .400), V(0, 1.120, .490), V(0, 1.235, .565)]; K.nk = NK; K.nb = NK[0]; PH = V(0, .70, -.40)
B('root', None, [0, 0, 0]); B('hips', 'root', PH); B('spine', 'hips', [0, .78, -.10]); B('chest', 'spine', [0, .80, .14]); B('neck', 'chest', NK[0]); B('neck1', 'neck', NK[1]); B('head', 'neck1', h(0, -.06, -.12)); B('jaw', 'head', h(0, -.10, .04))
b.ell('hips', [0, .665, -.450], [.180, .215, .255], .08); b.cap('spine', [0, .735, -.30], [0, .755, .05], .168, .160, .12); b.ell('chest', [0, .770, .225], [.166, .232, .250], .08, rot(-14)); b.ell('chest', [0, .835, .385], [.118, .170, .130], .08, rot(-20))
b.chain(['chest', 'neck', 'neck1', 'neck1'], [V(0, .880, .330), NK[0], NK[1], NK[2], h(0, -.03, -.11)], (.162, .134, .108, .096, .094), .10)
FR = [V(.105, .790, .320), V(.140, .462, .140), V(.116, .150, .290), V(.116, .045, .320)]; BK = [V(.112, .690, -.420), V(.208, .440, -.060), V(.172, .075, -.500), V(.182, .036, -.150)]; K.fr, K.bk = FR, BK
for n, J, par in (('f', FR, 'chest'), ('b', BK, 'hips')):
    p_ = par
    for q, j in zip('abc', J): K.pair(n + q, p_, j); p_ = n + q
al_ = lambda a, c: align(c - a)
# foreleg: flat shoulder blade, slim upper arm, long thin forearm, small neat paw
b.ell('chest', [.098, .850, .300], [.052, .165, .110], .06, rot(-22, 0, 8)); b.cap('faR', FR[0], FR[1], .066, .043, .05); b.ell('faR', lerp(FR[0], FR[1], .40) + V(.004, 0, -.012), [.054, .160, .078], .045, al_(FR[0], FR[1])); b.cap('fbR', FR[1], FR[2], .042, .0265, .035); b.ell('fbR', lerp(FR[1], FR[2], .24) + V(.002, 0, .004), [.040, .110, .047], .03, al_(FR[1], FR[2])); b.ell('fcR', FR[2] + V(0, .0, .004), [.0285, .040, .031], .02); b.cap('fcR', FR[2], FR[3] + V(0, .004, -.008), .0265, .029, .025); b.ell('fcR', FR[3] + V(0, -.006, .022), [.036, .034, .054], .025)
# hind leg: the round haunch, thin shank, sharp hock, the long flat foot
b.ell('baR', lerp(BK[0], BK[1], .44) + V(-.004, .010, -.020), [.106, .292, .205], .07, al_(BK[0], BK[1])); b.ell('baR', [.108, .600, -.500], [.098, .200, .160], .07); b.ell('bbR', BK[1] + V(-.004, -.010, -.004), [.062, .070, .066], .05); b.cap('bbR', BK[1], BK[2] + V(0, .012, .010), .064, .029, .04); b.ell('bbR', lerp(BK[1], BK[2], .30) + V(-.004, .0, -.010), [.052, .145, .068], .04, al_(BK[1], BK[2]))
b.ell('bcR', BK[2] + V(0, .002, -.006), [.033, .044, .040], .02); b.cap('bcR', BK[2] + V(0, -.024, 0), BK[3], .036, .033, .035); b.ell('bcR', lerp(BK[2], BK[3], .62) + V(0, -.012, 0), [.047, .038, .160], .03); b.ell('bcR', BK[3] + V(0, .002, -.01), [.052, .036, .070], .03); K.claws = []
for bone, c, w, L_, k in (('fcR', FR[3] + V(0, -.012, .030), .0210, .040, .72), ('bcR', BK[3] + V(0, -.004, .020), .0255, .062, .92)):
    for i in range(4): a = (i - 1.5) / 1.5; q = c + V(a * w * 1.35, -.001, L_ * (1 - .26 * a * a)); b.cap(bone, c + V(a * w * .95, .004, -.010), q, .0205 * k ** .5, .0165 * k ** .5, .005); K.claws.append((bone, q + V(a * .002, -.003, .012 * k), V(a * .16, -.18, 1.), k * .74))
# ================================================================ head: a long narrow wedge, arched nose, eyes at the side, small split muzzle
c_, e_ = K._c, K._e; K.nz = .39
e_('head', (0, .035, -.045), (.148, .150, .205), .06); e_('head', (0, .058, .085), (.106, .090, .150), .07); c_('head', (0, .046, .13), (0, -.012, .315), .086, .062, .07); e_('head', (0, .004, .235), (.060, .062, .125), .05, rot(14)); e_('head', (.090, -.062, .050), (.078, .092, .128), .07)
e_('head', (.030, -.058, .325), (.044, .046, .060), .030); e_('head', (0, -.020, .372), (.027, .019, .019), .014); e_('jaw', (0, -.112, .150), (.062, .044, .140), .06); e_('jaw', (0, -.112, .290), (.036, .028, .044), .030)
c_('head', (.066, .098, .165), (.128, .092, .035), .020, .026, .045)      # the calm brow
EA, EL = (.120, .034, .118), (.80, .08, .59); b.cut('head', h(.172, .030, .160), np.array([.040, .046, .078]) * H, .060 * H, rot(0, 38, 0))
b.cut('head', h(0, -.062, .388), np.array([.0024, .024, .018]) * H, .010 * H); b.cut('head', h(.019, -.022, .388), np.array([.0095, .0040, .010]) * H, .005 * H, rot(0, 24, -30)); K.mouth(-.101, .27, .39, .0022, .040, 2., bow=.004); K.nos = []
# ================================================================ ears: long, full spoons with real thickness, rolled at the root, a gentle S
EP = [(.066, .125, -.070), (.088, .300, -.100), (.138, .560, -.158), (.198, .850, -.210), (.244, 1.110, -.212), (.264, 1.340, -.150)]; NE = 4; EC = catmull([h(*p) for p in EP], 25); et = np.linspace(0, 1, 25)
ER = PchipInterpolator([0, .10, .28, .52, .72, .88, .96, 1], [.050, .058, .094, .124, .108, .062, .030, .006])(et) * H; ET = unit3(np.gradient(EC, axis=0)); EN = V(.42, .10, 1.); EN = unit3(EN - ET * (ET @ EN)[:, None]); EF = np.interp(et, [0, .10, .3, .7, 1], [.90, .70, .36, .30, .40]); par = 'head'
for i in range(NE): K.pair('ea' + 'abcd'[i], par, EC[i * 6]); par = 'ea' + 'abcd'[i]
eb = lambda i: 'ea' + 'abcd'[min(NE - 1, i // 6)] + 'R'
for i in range(24): b.slab(eb(i), EC[i], EC[i + 1], ER[i], ER[i + 1], EN[i], EF[i], .030 if i == 0 else .012)
cu = smooth(.03, .16, et) * smooth(.98, .80, et); O_ = EC + EN * (ER * EF * (1.02 + .5 * (1 - cu)))[:, None]
for i in range(2, 23):
    if min(cu[i], cu[i + 1]) > .10: b.slab(eb(i), O_[i], O_[i + 1], ER[i] * .78 * cu[i], ER[i + 1] * .78 * cu[i + 1], EN[i], .52, .012, -1)
# ================================================================ eyes: almond, violet, a quiet upper lid, one soft light
EYES['hare'] = [(-1.10, -.20), (-.66, .16), (-.06, .36), (.55, .36), (1.10, .16), (.74, -.16), (.22, -.34), (-.32, -.40), (-.80, -.34)]
K.look('hare', at=EA, look=EL, size=.086, top='#3c1c78', low='#c79cf6', tilt=6, slit=.54, tall=.60, lid=.0085, iris=(.02, .02, .60), lash='#3b2350', pupil='#150b26', glow=.22); K.dec[-1]['paint']['edge'] = .075; K.freeze()
def face(pts):
    """Head points dropped onto the skin, for painted lines."""
    o = []
    for x, y, z in pts: p, n = K.hit(h(0, y * .2, z * .6), V(x, y * .8, z * .4), .6 * H); o.append(tuple((p - K.hc) / H))
    return o
for y, z, L, dy in ((-.046, .325, .22, .12), (-.060, .315, .25, -.08), (-.074, .305, .20, -.30)): p, n = K.hit(h(0, y, z), V(1, 0, .25), .2); d = unit(V(1, dy, .02)); L *= H; K.hard2([p - d * .006, p + d * L * .4 + V(0, .010, 0), p + d * L * .8 + V(0, .002, -.02), p + d * L + V(0, -.014, -.04)], [.0017, .0014, .0009, .0003], 'whisk', 'head', n=12, seg=5)
K.claw(.7)
# ================================================================ petals
def grid(P, N, t, x, pal, bone, th=.0035, mirror=False):
    """Closed two-sided sheet from a grid of points [along, across]."""
    m, n = t.shape; o = N * (th * (1.08 - np.abs(x)))[..., None]; v = np.concatenate([(P + o).reshape(-1, 3), (P - o).reshape(-1, 3)]); i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing='ij')]; a = i * n + j; f = np.concatenate([np.c_[a, a + n, a + 1], np.c_[a + 1, a + n, a + n + 1]]); k = len(f) // 4; c = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if c @ N[i[k], j[k]] > 0 else f[:, ::-1]; f = np.concatenate([f, f[:, ::-1] + m * n])
    K.parts.append(((v, f, np.c_[np.tile(t.ravel(), 2) + 2 * K.T(pal), np.tile(np.abs(x).ravel(), 2)]), 8, bone, mirror))
PW = dict(long=([0, .12, .40, .68, .88, .96, 1], [.34, .56, .92, 1., .58, .24, .0]), round=([0, .20, .55, .82, .95, 1], [.30, .62, 1., .92, .52, .0]))
def petal(C, n, w, pal, bone, shape='long', cup=.28, twist=0., wave=0., ph=0., m=14, q=7, mirror=False, th=.003):
    """Curved petal along the points C (or a ready line with m points), facing n (one normal or one per point). wave: silk ripples toward the tip."""
    C = catmull([V(*p) for p in C], m) if len(C) != m else np.asarray(C); T = unit3(np.gradient(C, axis=0)); t = np.linspace(0, 1, m); n = np.asarray(n, float); n = np.tile(n, (m, 1)) if n.ndim == 1 else n; nn = unit3(n - T * (T * n).sum(1)[:, None]); sd = np.cross(T, nn); a = (twist * t)[:, None]; nn, sd = nn * np.cos(a) + sd * np.sin(a), sd * np.cos(a) - nn * np.sin(a)
    W = PchipInterpolator(*PW[shape])(t) * w; X = np.linspace(-1, 1, q); rp = wave * w * (smooth(.15, 1., t) * smooth(1.02, .85, t))[:, None] * np.sin(ph + 9 * t[:, None] + 1.3 * X[None]) * np.abs(X)[None] ** 1.5
    P = C[:, None] + sd[:, None] * (W[:, None] * X[None])[..., None] + nn[:, None] * ((cup * W)[:, None] * (X ** 2 - .35)[None] - .07 * W[:, None] * np.exp(-(X / .16) ** 2)[None] + rp)[..., None]; N = nn[:, None] - sd[:, None] * (2 * cup * X)[None, :, None]; grid(P, unit3(N), np.tile(t[:, None], (1, q)), np.tile(X, (m, 1)), pal, bone, th, mirror)
def blossom(c, n, r, bone, k=0., tilt=.26):
    """Midsummer blossom: five round petals, a heart of gold light."""
    R = align(unit(V(*n))); c = V(*c); up = R[:, 1]
    for j in range(5): a = j / 5 * TAU + k; d = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); petal([c - up * r * .05, c + d * r * .45 + up * r * tilt * .7, c + d * r + up * r * tilt], up - d * .2, r * .40, 'bloom', bone, 'round', cup=.35, m=7, q=5, th=.0018)
    lathe(c, R, [(r * .20, 0), (r * .20, r * .10), (r * .11, r * .19), (.0004, r * .21)], [0, .4, .8, 1], 'heart', bone, 8)
def tube(C, r, t, pal, bones, fw, seg=8):
    n = len(C); T = unit3(np.gradient(C, axis=0)); O = unit3(np.cross(T, np.tile(fw, (n, 1)))); X = np.cross(T, O); a = np.arange(seg) / seg * TAU; v = C[:, None] + (O[:, None] * np.cos(a)[None, :, None] + X[:, None] * np.sin(a)[None, :, None]) * np.asarray(r).reshape(-1, 1, 1)
    for bn in dict.fromkeys(bones):  # one piece per bone, the pieces share their end rings
        z = [i for i in range(n) if bones[i] == bn]; z = list(range(z[0], min(n, z[-1] + 2))); m = len(z)
        if m < 2: continue
        i, j = [q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(seg), indexing='ij')]; p, q, s, u = i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg; f = np.concatenate([np.c_[p, q, s], np.c_[q, u, s]]); vv = v[z].reshape(-1, 3); c = np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]]); f = f if c @ (vv[f[0]].mean(0) - C[z[0]]) > 0 else f[:, ::-1]; K.parts.append(((vv, f, np.c_[np.repeat(np.asarray(t)[z], seg) + 2 * K.T(pal), np.zeros(m * seg)]), 8, bn, False))
def lathe(p, R, prof, ts, pal, bone, seg=16):
    n = len(prof); a = np.arange(seg) / seg * TAU; v = np.concatenate([p + (R[:, :1] * np.cos(a) * r + R[:, 1:2] * y + R[:, 2:] * np.sin(a) * r).T for r, y in prof]); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(seg), indexing='ij')]; k = (j + 1) % seg; A, Bq, C_, D_ = i * seg + j, i * seg + k, (i + 1) * seg + j, (i + 1) * seg + k; f = np.concatenate([np.c_[A, Bq, C_], np.c_[Bq, D_, C_]]); m = (n - 2) * seg; c = np.cross(v[f[m, 1]] - v[f[m, 0]], v[f[m, 2]] - v[f[m, 0]]); f = f if c @ R[:, 1] > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(ts, seg) + 2 * K.T(pal), np.zeros(n * seg)]), 8, bone, False))
def mushroom(p, d, s, bone, seed=0):
    R = align(unit(d)); up = R[:, 1]; lathe(p - up * .15 * s, R, [(.26 * s, 0), (.16 * s, .35 * s), (.12 * s, .90 * s), (.14 * s, 1.40 * s)], [0, .3, .7, 1.], 'stem', bone, 9); c = p + up * 1.12 * s
    prof = [(.12, .05), (.60, -.02), (.92, -.16), (1.00, -.12), (.95, .10), (.76, .38), (.50, .60), (.24, .73), (.001, .78)]; lathe(c, R, [(r * .72 * s, y * .95 * s) for r, y in prof], [0, .14, .33, .42, .56, .68, .8, .92, 1.], 'cap', bone, 16)
    for r, y, n, o in ((.84, .28, 5, seed), (.44, .64, 3, seed + .5)):
        for i in range(n): a = i / n * TAU + o; q = R[:, 0] * np.cos(a) + R[:, 2] * np.sin(a); nn = unit(q * r * 1.1 + up * (.35 + y)); w = .085 * s * (1 + .2 * np.sin(i * 2.4 + seed)); lathe(c + (q * r * .70 + up * y * .93) * s, align(nn), [(w, -.02 * s), (w * .8, .035 * s), (.0005, .055 * s)], [0, .5, 1], 'wart', bone, 7)
# ================================================================ how she sits: hips low, chest up, both pairs of feet flat (leg IK), and the way back from sitting space to the built shape
HS = .405; PI = dict(hips=-18., spine=-10., chest=-8.); W_ = dict(hips=PI['hips'], spine=PI['hips'] + PI['spine'], chest=sum(PI.values())); yz = lambda p: V(p[1], p[2]); R2 = lambda a: np.array([[np.cos(D(a)), -np.sin(D(a))], [np.sin(D(a)), np.cos(D(a))]])
JP = {q[0]: q[2] for q in b.bones}; SP = {'hips': V(0, HS, PH[2])}
for q, par in (('spine', 'hips'), ('chest', 'spine')): d = R2(W_[par]) @ yz(JP[q] - JP[par]); SP[q] = SP[par] + V(0, *d)
def ik(n, par, J, z, knee):
    """Pitch of the three leg bones that puts the last joint at depth z, foot flat on the ground."""
    o = yz(SP[par]) + R2(W_[par]) @ yz(J[0] - JP[par]); a0, c0 = yz(J[1] - J[0]), yz(J[2] - J[1]); la, lc = np.linalg.norm(a0), np.linalg.norm(c0); g = V(J[2][1], z) - o; lg = min(np.linalg.norm(g), (la + lc) * .9995); k = np.arccos(np.clip((la ** 2 + lg ** 2 - lc ** 2) / (2 * la * lg), -1, 1)); an = lambda q: np.arctan2(q[1], q[0]); A = an(g) + knee * k; e = V(np.cos(A), np.sin(A)) * la; C = an(g - e); wr = lambda x: (x + np.pi) % TAU - np.pi; a, c = wr(A - an(a0)), wr(C - an(c0)); print(n, 'reach', round(np.linalg.norm(g) / (la + lc), 3), 'turn', np.degrees([a, c]).round(1)); return a - D(W_[par]), c - a, -c
def built(p, par='hips'): p = np.asarray(p, float); q = p - SP[par]; yz_ = q[..., 1:] @ R2(W_[par]); return np.concatenate([q[..., :1], yz_], -1) + JP[par]      # sitting space -> built shape
bvec = lambda v, par='hips': np.concatenate([np.asarray(v)[..., :1], np.asarray(v)[..., 1:] @ R2(W_[par])], -1)
# ================================================================ the veil: her moon
PHI, RR = D(66), .90; E1, E3 = V(np.cos(PHI), 0, -np.sin(PHI)), V(np.sin(PHI), 0, np.cos(PHI)); E2 = unit(V(0, 1, 0) - E3 * .10); E3 = np.cross(E1, E2) * (1 if np.cross(E1, E2) @ E3 > 0 else -1); CC = V(-.36, 1.17, .10) + E1 * (RR + .13)
circ = lambda a, r=RR: CC + E1 * r * np.cos(D(a)) + E2 * r * np.sin(D(a))
VC = catmull([V(0, .500, -.600), V(.03, .390, -.800), V(.11, .350, -1.010)] + [circ(a) for a in range(-42, 200, 16)], 400); vs = np.r_[0, np.cumsum(np.linalg.norm(np.diff(VC, axis=0), axis=1))]; VL = vs[-1]; VC = np.stack([np.interp(np.linspace(0, VL, 400), vs, VC[:, i]) for i in range(3)], 1); VT = unit3(np.gradient(VC, axis=0)); VO = unit3(np.cross(VT, np.tile(E3, (400, 1)))); VO = VO * np.sign((VO[250] @ (VC[250] - CC))); NT = 8
def at(s, A=VC): j = np.clip(np.asarray(s) * 399, 0, 399); i = np.minimum(j.astype(int), 398); return A[i] + (A[i + 1] - A[i]) * (j - i)[..., None]
par = 'hips'
for i in range(NT): B(f'tail{i}', par, built(at(i / NT))); par = f'tail{i}'
tb = lambda s: f'tail{int(np.clip(s * NT, 0, NT - 1))}'
def stream(s0, L, o0, o1, w, pal, dep=0., rise=0., wave=.12, ph=0., m=16, q=7, bone=None):
    """A long petal that swims along the ring: it starts at s0, offset o0 from the core, and drifts outward to o1."""
    u = np.linspace(0, 1, m); s = s0 + u * L / VL; over = np.clip(s - 1, 0, None) * VL; C = at(np.clip(s, 0, 1)) + at(np.clip(s, 0, 1), VT) * over[:, None] + at(np.clip(s, 0, 1), VO) * (o0 + (o1 - o0) * u ** 1.55)[:, None] + E3 * (dep + rise * u ** 1.4)[:, None]; C[:, 1] = np.maximum(C[:, 1], .035); petal(built(C), bvec(E3 + VO[int(np.clip(s0, 0, 1) * 399)] * .25), w, pal, bone or tb(s0), 'long', cup=.22, wave=wave, ph=ph, m=m, q=q)
rn = np.random.default_rng(4)
for lay, (n, s0, s1, dep, k) in enumerate(((11, .02, .46, -.045, 1.), (10, .00, .50, .000, .80), (8, .00, .44, .042, .60))):  # behind long and violet, in front short and pale: a crescent, broad below, thin above
    for i in range(n):
        u = i / (n - 1); s = lerp(s0, s1, u); big = np.sin(np.pi * np.clip(.30 + .70 * u, 0, 1)) ** .8; L = lerp(.34, .98, big) * (.72 + .28 * k); side = (.46 * k * big + .04) * (1 if i % 3 else .55); stream(s, L, .0 + .012 * (i % 2), side, lerp(.034, .078, big) * (.8 + .2 * k), f'v{int(np.clip(round(8 * (.5 * (1 - lay / 2) + .5 * u)), 0, 8))}', dep, .05 * (1 - lay), .16, i * 1.7 + lay)
for i in range(9): u = i / 8; s = .04 + .50 * u; stream(s, lerp(.46, .20, u), -.01, -.085 * (1 - .5 * u), lerp(.042, .024, u), f'm{int(6 + 2 * (i % 2))}', .02, .02, .10, i * 2.1, m=13)  # the inner edge stays close
tt = np.linspace(0, 1, 160); tube(built(at(tt)), np.interp(tt, [0, .10, .35, .60, .92, 1], [.040, .036, .024, .015, .008, .002]), tt, 'twig', [tb(x) for x in tt], bvec(E3))
for i, s in enumerate(np.linspace(.56, .97, 8)):  # the twig: blossoms and tiny toadstools take turns, smaller and smaller toward the tip
    k = lerp(1.05, .55, i / 7); p, o, t_ = at(s), at(s, VO), at(s, VT)
    if i % 2 == 0: blossom(built(p + E3 * .016), bvec(E3 + o * .45), .088 * k, tb(s), i)
    else: mushroom(built(p), bvec(o * .85 + V(0, .45, 0) + E3 * .15), .076 * k, tb(s), i)
    for da, sg in ((.018, 1), (.040, -1)):
        if s + da < .99: L = .15 * k; q = at(s + da); petal([built(q), built(q + at(s + da, VT) * L * .5 + o * sg * L * .25 + E3 * .015), built(q + at(s + da, VT) * L + o * sg * L * .55)], bvec(E3), L * .17, f'm{7 + (i % 2)}', tb(s + da), 'long', m=8, q=5)
# ================================================================ the mane: petals from behind the ears, over the shoulders, along the back into the veil
ML = catmull([h(0, .070, -.13), lerp(NK[1], NK[2], .75), NK[1], NK[0] + V(0, -.01, -.02), V(0, .860, .180), V(0, .770, -.05), V(0, .745, -.300), V(0, .700, -.500), built(at(0.)), built(at(.05)), built(at(.12)), built(at(.20))], 260); ms = np.r_[0, np.cumsum(np.linalg.norm(np.diff(ML, axis=0), axis=1))]; MLn = ms[-1]; ML = np.stack([np.interp(np.linspace(0, MLn, 260), ms, ML[:, i]) for i in range(3)], 1); TE = np.nonzero(field(K.base, ML) < -.045)[0][-1] / 259; print('body line ends at', round(TE, 3), 'length', round(MLn, 2))
def mbone(z): z = ML[int(z * 259)]; return min(('neck1', 'neck', 'chest', 'spine', 'hips'), key=lambda q: np.linalg.norm(z - lerp(JP[q], JP[dict(neck1='head', neck='neck1', chest='neck', spine='chest', hips='spine')[q]], .4)))
def lie(t, a, L, w, pal, lift, da=0., wave=.06, ph=0., m=12, q=7):
    """A petal that lies along the body: it follows the skin from (t, a) toward the tail and lifts at the tip."""
    P, Nn = [], []
    for u, l in ((0, -.45), (.25, .55), (.60, 1.), (1., 2.1)):
        tt_ = min(t + u * L / MLn, 1.); aa = a + da * u; j = int(tt_ * 259)
        if tt_ < TE: p, T, n = K.aim(ML, tt_, aa)
        else: q0, T, n0 = K.aim(ML, TE - .01, aa); T = unit(ML[min(259, j + 1)] - ML[j - 1]); up = unit(np.cross(T, V(1, 0, 0))); up = up if up[1] > 0 else -up; n = unit(up * np.cos(aa) + V(np.sin(aa), 0, 0)); p = ML[j] + n * lerp(np.linalg.norm(q0 - ML[int(TE * 259) - 2]), .03, min(1, (tt_ - TE) / .10))
        P.append(p + n * (lift * l)); Nn.append(n)
    Nn = catmull(Nn, m); petal(catmull(P, m), Nn, w, pal, mbone(t), cup=.20, wave=wave, ph=ph, m=m, q=q, mirror=a >= .03)
NR = 16
for i in range(NR):
    u = i / (NR - 1); t = lerp(.02, .97 * TE, u ** .94); L = np.interp(u, [0, .2, .45, .75, 1], [.15, .24, .42, .54, .60]); w = np.interp(u, [0, .2, .45, .75, 1], [.026, .040, .062, .070, .066]); am = np.interp(u, [0, .2, .42, .7, 1], [.60, .90, 1.15, .75, .60])
    for a in ((0., .55, 1.) if i % 2 == 0 else (.28, .80)): lie(t, a * am, L * (1 - .25 * a), w * (1 - .12 * a), f'm{int(np.clip(round(8 * (u ** 1.1) + (1 if a > .7 else 0)), 0, 8))}', lerp(.016, .030, u), .12 * a, wave=.10, ph=i * 1.3 + a)
p, n = K.hit(h(.02, .06, -.03), V(.62, .72, .34), .4); blossom(p + n * .006, n * .7 + V(.45, .1, .55), .064, 'head', .3)      # one blossom at the root of one ear
# ================================================================ the coat
D_ = catmull(EC, 400); DN = unit3(np.array([np.interp(np.linspace(0, 1, 400), et, EN[:, i]) for i in range(3)]).T); DX = np.cross(unit3(np.gradient(D_, axis=0)), DN); DW = np.interp(np.linspace(0, 1, 400), et, ER); DT = cKDTree(D_)
def m_ear(A, N, q, P):
    """Outside white with a violet tip (hares have dark ear tips), inside rose to violet with one fine petal vein."""
    d, j = DT.query(A, workers=-1); t = j / 399.; on = smooth(1.35, 1.1, d / (DW[j] + .004)) * smooth(.04, .10, t); ins = smooth(-.05, .35, (N * np.c_[np.sign(P[:, 0]), np.ones((len(P), 2))] * DN[j]).sum(1)); x = np.abs(((A - D_[j]) * DX[j]).sum(1)) / (DW[j] + 1e-4); ins = ins * smooth(.92, .80, x)
    o_ = ramp(['#fdf9fc', '#fdf8fb', '#fbf4f9', '#f3e2f0', '#c7a2d8', '#7b52ab'], t); i_ = ramp(['#ffe9f0', '#fbc6d9', '#f3a4c6', '#dc8cca', '#a873cc', '#7b52ab'], t); fr = np.abs(((t * 9 - x * .95) % 1) - .5); vein = smooth(.045, .012, fr) * smooth(.05, .16, x) * smooth(.80, .55, x) * .55 + np.exp(-(x / .035) ** 2); i_ = mix(i_, hexc('#fff0f6'), np.clip(vein, 0, 1) * .60 * smooth(.10, .20, t) * smooth(.92, .70, t)); i_ = mix(i_, hexc('#ffffff'), smooth(.24, .10, t)); return on, mix(o_, i_, ins), 0.
def moonmark(A, N, q, P):
    """A thin crescent, horns up, high on the forehead; it glows softly."""
    d1, d2 = np.hypot(q[:, 0], (q[:, 1] - .118) * 1.), np.hypot(q[:, 0], q[:, 1] - .134); return smooth(.0360, .0325, d1) * smooth(.0290, .0325, d2) * (q[:, 2] > .05), '#ffd27a', .7
ed = K.dec[0]; 
def eyering(A, N, q, P):
    """The thin pale ring a hare really has around the eye."""
    X = A - ed['o']; x, y = X @ ed['u'] / ed['z'], X @ ed['v'] / ed['z']; d = poly(x, y, np.array(ed['shape'])); return smooth(.42, .34, d) * (np.abs(X @ ed['d']) < .10 * H), '#ffffff', .04
K.coat('#eee4f0', '#fbf6fa', '#fffdfd', 'fur', .034, .7, tone=.06, gap=.14, nose=None, mouthc='#e2bccb', marks=[
    K.m_below('#f1cfe0', .085, .05), K.m_below('#cf9fd2', .022, .03), m_ear,
    K.m_head('#ecdcea', (0, .070, .16), (.075, .060, .22), .8), K.m_head('#e9cfe2', (.118, .030, .120), (.095, .070, .110), .55), K.m_head('#f7cfde', (.060, -.075, .180), (.060, .035, .090), .8), eyering,
    K.m_line('#e6c6de', face([(.150, .050, .030), (.150, .070, -.030), (.140, .100, -.090)]), .012, head=True), K.m_head('#ea9ab6', (0, -.020, .385), (.030, .021, .024), .15), K.m_line('#d58aa8', [(0, -.040, .392), (0, -.062, .392), (0, -.092, .380)], .0042, head=True, taper=False), moonmark])
bR, bL = ik('hind R', 'hips', BK, -.470, -1), ik('hind L', 'hips', BK, -.410, -1); fR, fL = ik('fore R', 'chest', FR, .165, 1), ik('fore L', 'chest', FR, .245, 1)
K.pose = {k: [D(v), 0, 0] for k, v in PI.items()}
for n, r, l in (('b', bR, bL), ('f', fR, fL)):
    for i, q in enumerate('abc'): K.pose[f'{n}{q}R'] = [r[i], 0, 0]; K.pose[f'{n}{q}L'] = [l[i], 0, 0]
K.pose.update(neck=[D(0), .10, 0], neck1=[D(8), .10, 0], head=[D(33), .24, .03], eaaR=[.06, .34, -.05], eabR=[.05, .10, -.03], eaaL=[-.10, -.10, .06], eabL=[-.04, -.06, .02], eacL=[-.05, 0, .04])
K.save(tris=60000)
