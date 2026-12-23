"""EARTH 4. STELLURROW, the Star Below. Star-nosed mole: a small miner who cannot see and reads the world with a star.
It swims through wet soil, so everything points forward and everything that does not dig is folded away: a barrel of plum velvet without a neck, eyes like
two beads of jet, no ears. Only two things are large: the hands (broad pink spades turned outward, the middle claw grown into a fluted drill like an auger
shell) and the nose, twenty-two ruby feelers round two nostrils, opened like a flower and glowing softly at the tips: the lamp that came up through the
floor. Curious: it has just come out, one hand is lifted to feel you, the star is spread and turned a little to the left of where you are.
Habitat: the crust of clay it broke through still lies over its shoulders like a miner's cloth, dried into tiles that curl at the edge; wet soil on hands and feet;
the thick ringed tail in which these moles store their winter fat. Famous feature, twice life size: the star. Motif: the ray (feeler, drill, claw, tail).
Ring: the star is a ring of rays round the nose. 60 plum velvet / 30 clay and pink skin / 10 ruby, the only light."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from scipy.optimize import least_squares
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.ndimage import gaussian_filter1d
from skimage.measure import marching_cubes
GLOW = '#d63a5a'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
# ================================================================ tools: crusts that grow on the skin
def facet(P, f, seed):
    """Random heights joined by flat triangles: a chiselled surface. Continuous, -.5 .. .5"""
    Q = (P @ rot(31, 47, 13).T) * f + 100; b = np.floor(Q).astype(np.int64); u = Q - b; o = np.argsort(-u, 1); q = np.arange(len(P)); val = lambda c: (((c[:, 0] * 73856093) ^ (c[:, 1] * 19349663) ^ (c[:, 2] * 83492791) ^ (seed * 7919)) * 1103 % 100003) / 100003. - .5
    s = [u[q, o[:, i]] for i in range(3)]; c = b.copy(); h = val(c) * (1 - s[0]); w = [s[0] - s[1], s[1] - s[2], s[2]]
    for i in range(3): c = c.copy(); c[q, o[:, i]] += 1; h = h + val(c) * w[i]
    return h
def harden(v, f, ang=24.):
    """Splits the mesh along sharp edges, so flat faces stay flat and edges stay crisp."""
    n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; F = len(f); e = np.concatenate([np.c_[f[:, i], f[:, (i + 1) % 3]] for i in range(3)]); c0 = np.concatenate([np.arange(F) * 3 + i for i in range(3)]); c1 = np.concatenate([np.arange(F) * 3 + (i + 1) % 3 for i in range(3)]); fl = e[:, 0] > e[:, 1]; a, b = np.where(fl, e[:, 1], e[:, 0]), np.where(fl, e[:, 0], e[:, 1]); ca, cb = np.where(fl, c1, c0), np.where(fl, c0, c1)
    k = a.astype(np.int64) * len(v) + b; o = np.argsort(k, kind='stable'); k = k[o]; m = np.nonzero(k[1:] == k[:-1])[0]; i, j = o[m], o[m + 1]; sm = (n[i % F] * n[j % F]).sum(1) > np.cos(np.radians(ang)); i, j = i[sm], j[sm]; r = np.r_[ca[i], cb[i]]; c = np.r_[ca[j], cb[j]]
    N, lb = connected_components(coo_matrix((np.ones(len(r)), (r, c)), (F * 3, F * 3)), False); w = np.zeros((N, 3)); w[lb] = v[f.reshape(-1)]; return w, lb.reshape(-1, 3)
def smax(a, b, k): h = np.clip(k - np.abs(a - b), 0, None) / k; return np.maximum(a, b) + h * h * k * .25
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def hash1(*k): h = 0; h = sum((np.asarray(q).astype(np.int64) + 57) * m for q, m in zip(k, (73856093, 19349663, 83492791))); return ((h ^ (h >> 13)) * 1103 % 100003) / 100003.
STONE = []
class Mole(Beast):
    def drop(s, A, q, d):
        """Same as the library one, but all rays in one go."""
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def slabon(s, reg, thick, bone, box, paint, tris=5000, mirror=False, round_=.022, sink=.012, ang=24.):
        """Stone grown on the skin. reg(P) < 0 inside its outline (metres), thick(P) its height above the skin. mirror=False: reaches over the middle line."""
        r = QK or (.0115 if DR else .0070); A = s.base; lo, hi = V(*box[0]), V(*box[1]); lo[0] = lo[0] if mirror else 0.; n = np.ceil((hi - lo) / r).astype(int) + 1; m = 4; nc = n // m + 2; g = np.stack(np.meshgrid(*[lo[i] + (np.arange(nc[i]) + .4) * r * m for i in range(3)], indexing='ij'), -1).reshape(-1, 3); fc = field(A, g).reshape(nc)
        near = np.kron(np.abs(fc - .04) < .09 + r * m * 1.8, np.ones((m, m, m), bool))[:n[0], :n[1], :n[2]]; ix = np.argwhere(near); P = lo + ix * r; q = reg(P); k = q < r * 4; ix, P, q = ix[k], P[k], q[k]; d = np.full(n, .05, np.float32); fb = field(A, P); d[tuple(ix.T)] = smax(fb - thick(P), q, round_)
        full = d if mirror else np.concatenate([d[:0:-1], d], 0); v, f, _, _ = marching_cubes(full, 0.); v = v * r + V(lo[0] if mirror else -(n[0] - 1) * r, lo[1], lo[2]); f = f[(field(A, v)[f] > -sink).any(1)]; u, iv = np.unique(f, return_inverse=True); s.stone(v[u], iv.reshape(f.shape), bone, paint, tris, mirror, ang, s.base)
    def stone(s, v, f, bone, paint, tris=5000, mirror=False, ang=24., body=None, keep=False):
        t = int(tris * (.5 if DR else .62)); v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), target_count=t, agg=3) if len(f) > t else (v, f); v = np.asarray(v, float); f = np.asarray(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); c = v[f].mean(1); g = grads(body, c) if body is not None else c - v.mean(0); f = f if keep or (nn * g).sum() > 0 else f[:, ::-1]
        v, f = harden(v, f, ang); STONE.append(paint); s.parts.append(((v, f, np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int)
        for j in np.unique(i): z = i == j; c[z], h[z], r[z], e[z] = STONE[j](P[z], N[z])
        return c, h, r, e
    def _skin(s, P, N):
        """Velvet: very short fur that lies any way, with a violet bloom on the back; bare ringed skin on tail, hands, feet and nose."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); bare = BARE(A, q); n1 = noise3(A, 40., 2) - .5; n2 = noise3(A, 5., 3) - .5; f = 1 - bare
        bloom = f * smooth(.15, .85, N[:, 1]) * .34; c = mix(c, X('#7d5670'), bloom * (.7 + 1.2 * n2)); c = c * (1 + f * (.20 * n1 + .26 * n2))[:, None]
        # soft folds where the arm leaves the body and behind the head, wrinkles across the snout
        u = q[:, 2] + .25 * q[:, 1]; wr = smooth(.70, .98, np.abs(np.sin(u * 40 + 1.5 * noise3(A, 6., 2)))) * smooth(.34, .44, q[:, 2]) * (A[:, 1] > .2); c = c * (1 - .22 * wr)[:, None]; h = h - .0016 * wr
        # tail: scaly rings, closer to the tip; hands and feet: cracked wet skin
        t = np.clip((-A[:, 2] - .70) / .95, 0, 1.2); rg = np.abs(((t * 26 + 5 * t * t) % 1) - .5) * 2; m = smooth(-.72, -.80, A[:, 2]); g = smooth(.78, 1., rg) * m; an = np.abs(((np.arctan2(A[:, 0], A[:, 1] - .30) * 2.6 + np.floor(t * 26 + 5 * t * t) * .5) % 1) - .5) * 2; g2 = smooth(.86, 1., an) * m; c = c * (1 - .42 * g - .22 * g2)[:, None]; h = h + .0035 * m * (1 - rg) - .0028 * g - .0012 * g2
        l, i, d_ = cracks(A, .034, 9, .3, .16); lm = bare * (1 - m) * (A[:, 1] < .60) * (q[:, 2] < .1); c = c * (1 - lm * (.30 * l - .16 * (i - .5)))[:, None]; h = h + lm * (.0030 * smooth(0, .5, d_) - .0008 * l)
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(.17, .21, q[:, 2]) * smooth(.52, .47, q[:, 2]); ln = np.exp(-(dy / .0075) ** 2) * on; lp = np.exp(-((dy + .026) / .014) ** 2) * on; c = mix(c, X('#8a4a50'), lp * .5); c = mix(c, X('#1d0c12'), ln * .92); h = h - .0032 * ln + .0014 * lp
        return c, h, r * 0 + lerp(.86, .55, bare), e
    def _pal(s, p, t, x, P, N, wob=0.):
        c, h, r, e = super()._pal(p, t, x, P, N, wob)
        if p.get('ray'): b = np.sin(t * 150) * np.sin(np.arctan2(P[:, 0], P[:, 1]) * 90 + t * 40); c = c * (1 + .16 * b * smooth(.05, .2, t))[:, None]; h = h + .0012 * b * smooth(.05, .2, t)      # rows of tiny touch buds
        if p.get('drill'): g = noise3(P, 30., 3) - .5; c = c * (1 + .30 * g)[:, None]; w = smooth(.55, .95, x); c = mix(c, X('#5b3226'), w * .85); h = h + .0016 * g
        return c, h, r, e
K = Mole('earth_04'); b = K.b; B = b.bone; K.shade = (.50, .38, .46)
# ================================================================ body: one fat drop, thick in front where the digging muscles are, belly low, no neck
H = K.H = .62; K.S, K.L, K.G, K.leg = .55, .5, .2, .4; K.hc = V(0, .600, .58); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .53, .36), V(0, .57, .46)]; K.nk = N; K.nb = N[0]
T = K.tail = [V(0, .33, -.72), V(0, .29, -.92), V(0, .26, -1.12), V(0, .25, -1.32), V(0, .26, -1.50), V(0, .28, -1.66)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .36, -.46]); B('spine', 'hips', [0, .40, -.10]); B('chest', 'spine', [0, .46, .18]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.04, -.20)); B('jaw', 'head', h(0, -.14, .02)); p = 'hips'
for i in range(5): p = B(f'tail{i}', p, T[i])
F_ = [V(.24, .44, .28), V(.40, .345, .24), V(.50, .165, .40), V(.525, .085, .50)]; R_ = [V(.20, .30, -.48), V(.335, .245, -.34), V(.330, .095, -.50), V(.345, .045, -.45)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('hips', [0, .355, -.44], [.300, .285, .330], .10); b.ell('spine', [0, .385, -.10], [.345, .325, .40], .12); b.ell('chest', [0, .455, .20], [.365, .340, .330], .12); b.ell('chest', [0, .575, .22], [.230, .240, .280], .12)
b.slab('neck', V(0, .50, .30), h(0, -.02, -.05), .315, .235, V(0, 1, 0), .96, .12)
TR = [.110, .098, .090, .072, .046, .016]
for i in range(5): b.cap(f'tail{i}', T[i], T[i + 1], TR[i], TR[i + 1], .05)
b.cap('hips', V(0, .34, -.62), T[0], .15, .105, .08)
# ================================================================ head: a soft wedge with full cheeks; the snout is a trunk in small
c_, e_ = K._c, K._e
e_('head', (0, .005, -.06), (.290, .255, .300), .08); e_('head', (.120, -.070, .110), (.130, .120, .170), .08); c_('head', (0, .015, .12), (0, -.030, .36), .195, .120, .09); c_('head', (0, -.030, .36), (0, -.038, .600), .116, .084, .05); e_('head', (.052, -.088, .400), (.066, .058, .100), .04); c_('head', (.075, .115, .160), (.165, .110, .110), .040, .045, .06)
b.chain('jaw', [h(0, -.135, .02), h(0, -.150, .22)], [.125 * H, .070 * H], .06 * H); c_('jaw', (0, -.150, .22), (0, -.156, .450), .070, .036, .008); K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.0, .18, .30, .45], [-.090, -.100, -.122, -.132]); K.nz = .62
ED = unit(V(.72, .17, .68)); EO = V(.226, .064, .250); b.cut('head', h(*(EO + ED * .012)), V(.078, .022, .070) * H, .034 * H, align(ED)); b.ell('head', h(*(EO - ED * .040)), V(.080, .036, .072) * H, .014 * H, align(ED)); K.freeze()
EYES['jet'] = [(-.98, -.10), (-.66, .40), (-.08, .66), (.52, .54), (.96, .08), (.72, -.34), (.26, -.58), (-.24, -.60), (-.72, -.40)]
K.look('jet', at=tuple(EO - ED * .004), look=tuple(ED), size=.060, top='#080306', low='#4a1826', tilt=2, lid=.0125, slit=.70, tall=.78, iris=(.0, .0, .92), glow=.10, lash='#1c0d14', pupil='#050104'); D0 = K.dec[-1]; D0['paint'].update(edge=.05)
def lid(pts, k, r):
    c = catmull(np.c_[np.array(pts) * k, np.zeros(len(pts))], 12)[:, :2]; q = K.drop(b.arrays(), D0['o'] + (D0['u'] * c[:, :1] + D0['v'] * c[:, 1:]) * D0['z'], D0['d']); R_l = r * H * np.sin(np.linspace(.35, np.pi - .35, len(q))) ** .6
    for i in range(len(q) - 1): b.cap('head', q[i] - D0['d'] * R_l[i] * .45, q[i + 1] - D0['d'] * R_l[i + 1] * .45, R_l[i], R_l[i + 1], .010 * H)
lid([(-1.04, -.18), (-.66, -.54), (-.10, -.72), (.44, -.64), (.94, -.26)], 1.34, .0085)
# ================================================================ limbs: shoulder and forearm of a digger, hand like a spade turned outward
b.ell('chest', [.235, .455, .24], [.170, .180, .200], .08); b.cap('faR', F_[0], F_[1], .135, .108, .07); b.ell('faR', lerp(F_[0], F_[1], .6) + V(.01, .01, 0), [.125, .110, .135], .05); b.cap('fbR', F_[1], F_[2], .108, .072, .05); b.ell('fbR', lerp(F_[1], F_[2], .35) + V(.012, .01, 0), [.098, .105, .098], .04, align(F_[2] - F_[1]))
fw = unit(V(.42, 0, .90)); sd = unit(np.cross(V(0, 1, 0), fw)); sd = sd if sd[0] > 0 else -sd; up_ = unit(V(.10, 1, .02)); HR = np.stack([sd, np.cross(fw, sd), fw], 1); HC = F_[3]      # hand frame: side, up, forward
b.cap('fcR', F_[2], HC - fw * .02, .070, .062, .04); b.ell('fcR', HC + fw * .035, [.132, .052, .118], .04, HR); FG = []
for a, L_, r in ((-1.02, .062, .030), (-.52, .088, .036), (.02, .100, .044), (.56, .088, .036), (1.08, .064, .030)):
    d = fw * np.cos(a) + sd * np.sin(a); p0 = HC + fw * .025 + d * V(1, 1, 1) * .075; p1 = p0 + d * L_ + V(0, .008, 0); b.cap('fcR', p0, p1, r * 1.12, r * 1.02, .016); b.ell('fcR', p1 - d * .004, [r * 1.20, r * 1.10, r * .55], .010, align(d)); FG.append((p1, d, r))
b.ell('hips', [.215, .305, -.44], [.150, .170, .200], .08); b.cap('baR', R_[0], R_[1], .125, .092, .06); b.cap('bbR', R_[1], R_[2], .080, .046, .04); b.cap('bcR', R_[2], R_[3], .046, .044, .03); b.ell('bcR', R_[3] + V(.01, 0, .045), [.058, .032, .090], .03, rot(0, 14)); FT = []
for a in np.linspace(-.65, .75, 5): d = V(np.sin(a + .22), 0, np.cos(a + .22)); q = R_[3] + V(.01, -.008, .055) + d * V(.050, 0, .075); b.cap('bcR', q, q + d * .040, .018, .015, .008); FT.append((q + d * .040, d))
b.ell('chest', [.13, .690, .05], [.110, .075, .170], .08, rot(0, 12, -24)); b.ell('hips', [.170, .420, -.40], [.130, .120, .170], .08)
K.freeze()
BARE = lambda A, q: np.clip(smooth(-.66, -.74, A[:, 2]) + smooth(.47, .52, q[:, 2]) * (A[:, 0] < .16) * (A[:, 1] > .3) + smooth(.012, -.012, (A - F_[2]) @ unit(F_[1] - F_[2]) - .035 + .02 * (noise3(A, 20., 2) - .5)) * (A[:, 0] > .33) * (A[:, 2] > .15) + smooth(.012, -.012, (A - R_[2]) @ unit(R_[1] - R_[2]) - .020 + .02 * (noise3(A, 20., 2) - .5)) * (A[:, 0] > .22) * (A[:, 2] < -.2) * (A[:, 1] < .16), 0, 1)
# ================================================================ the star: twenty-two feelers in a ring round the nostrils, long at the sides, short and forward under the nose
K.pal('ray', ['#7d1532', '#c22c4d', '#e0506a', '#ffb3a8'], glow=(.04, .42), rough=.42); K.pals['ray']['ray'] = 1; K.pal('nose', ['#8c2a40', '#c96a70', '#e79a92'], rough=.45)
SC = h(0, -.040, .675); AX = unit(V(0, -.04, 1)); UP = unit(V(0, 1, 0) - AX * AX[1]); LEN = [.205, .235, .255, .262, .258, .245, .226, .204, .176, .128, .098]; b.ell('head', SC - AX * .020, [.072, .066, .036], .02)
K.freeze()
for i, L_ in enumerate(LEN):
    a = np.radians(7.5 + i * 16.4); rd = V(np.sin(a), 0, 0) + UP * np.cos(a); s_ = np.cross(AX, rd); z = (.018 if i % 2 else -.012); low = smooth(8, 10.5, i); r0 = .0205 - .004 * low
    P_ = [SC + rd * .030 - AX * .012, SC + rd * .068 + AX * (.022 + z * .5 + .02 * low), SC + rd * (.068 + (L_ - .068) * .42) + AX * (.052 + z + .05 * low), SC + rd * (.068 + (L_ - .068) * .78) + AX * (.046 + z * 1.6 + .07 * low) + s_ * .010 * (-1) ** i, SC + rd * L_ + AX * (.012 + z * 2.4 + .07 * low) + s_ * .020 * (-1) ** i, SC + rd * (L_ + .020) + AX * (.000 + z * 2.4 + .07 * low) + s_ * .023 * (-1) ** i]
    K.hard2(P_, [r0 * .80, r0 * 1.02, r0 * .96, r0 * .72, r0 * .40, r0 * .05], 'ray', 'head', flat=.88, n=24, seg=12)
K.pal('nostril', ['#2a0812', '#4a1220'], rough=.4); K.ball(SC + V(.024, .004, 0) + AX * .017, .0135, 'nostril', 'head', sq=(.8, 1.1, .5)); K.ball(SC + AX * .004 - UP * .004, .046, 'nose', 'head', mirror=False, sq=(1.15, .95, .42))
# ================================================================ claws: four flat digging nails and one drill to each hand
K.pal('claw', ['#5e352c', '#a9765c', '#d8b590', '#f0dcb8'], rough=.5); K.pal('drill', ['#6b4034', '#b98a68', '#e2c49a', '#f6e6c6'], rough=.46); K.pals['drill']['drill'] = 1
def drill(p, d, L_, r, bone, bend=(0, -1, 0), turns=5.2, n=64, seg=24):
    """A claw grown like an auger shell: a cone with one deep spiral groove, gently curved."""
    t = np.linspace(0, 1, n); C = np.asarray(p) + d * (t * L_)[:, None] + V(*bend) * (.12 * L_ * t ** 2)[:, None]; T_ = unit3(np.gradient(C, axis=0)); u = unit(np.cross(T_[0], V(0, 1, 0))); w = np.cross(u, T_); a = np.arange(seg) / seg * 6.283; ph = (turns * (1 - (1 - t) ** 1.5))[:, None] + a[None] / 6.283; g = np.abs((ph % 1) - .5) * 2; gr = smooth(.62, 1., g); k = smooth(.02, .16, t)[:, None] * smooth(1., .93, t)[:, None]; R_ = (r * (1 - t) ** .78 + .0012)[:, None] * (1 + k * (.10 * (1 - g) - .24 * gr)); v = C[:, None] + (u[None, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]) * R_[..., None]; v = v.reshape(-1, 3)
    f = np.array([x for i in range(n - 1) for j in range(seg) for m in [(j + 1) % seg] for x in ([i * seg + j, i * seg + m, (i + 1) * seg + j], [i * seg + m, (i + 1) * seg + m, (i + 1) * seg + j])]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn * (v[f].mean(1) - C[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(t, seg) + 2 * K.T('drill'), (gr * k).reshape(-1)]), 8, bone, True))
for i, (p, d, r) in enumerate(FG):
    if i == 2: drill(p - d * .040 + V(0, .004, 0), unit(d + V(0, -.03, 0)), .330, .046, 'fcR')
    else: L_ = (.150, .205, 0, .205, .150)[i]; K.hard2([p - d * .030, p + d * L_ * .28 + V(0, .014, 0), p + d * L_ * .70 + V(0, .006, 0), p + d * L_ - V(0, .020, 0)], [r * .80, r * .92, r * .62, r * .06], 'claw', 'fcR', flat=.62, n=16, seg=12, up=(0, 1, 0))
for q, d in FT: K.hard2([q - d * .010, q + d * .016 + V(0, .004, 0), q + d * .040 - V(0, .012, 0)], [.0115, .0115, .001], 'claw', 'bcR', n=9, seg=8)
# ================================================================ the crust of clay it came up through: dried into tiles, they curl where they end
def stonecol(A, N, pal, seed, d=None):
    f1 = facet(A, 4., seed); w = noise3(A, 4., 4) - .5; g = noise3(A, 26., 3) - .5; v = .50 + .30 * f1 + .55 * w + .30 * g + .12 * N[:, 1]; P0, P1, P2, P3 = [np.asarray(q) for q in pal]; c = mix(P0, P1, smooth(.0, .42, v)[:, None] if P0.ndim > 1 else smooth(.0, .42, v)); c = mix(c, P2, smooth(.40, .85, v)); pit = smooth(.70, .78, noise3(A + 3, 30., 2)); sp = noise3(A, 70., 2) - .5
    return c * (1 + .34 * sp - .26 * pit)[:, None], .0030 * sp + .004 * g - .003 * pit
CLAY = [X(q) for q in ('#4d2a1f', '#8a5038', '#b87450', '#e0b48c')]
Z0 = .13
def polar(P): A = abx(P); yc = np.interp(P[:, 2], [-.60, -.1, .2, .5], [.34, .38, .45, .55]); a = np.arctan2(A[:, 0], P[:, 1] - yc) * .36; w = P[:, 2] - Z0; return np.hypot(a, w), np.arctan2(a, w)      # distance from the point where the red star broke through, and direction (0 forward, pi to the tail)
def rim(phi): return np.interp(np.degrees(phi), [0, 20, 46, 76, 102, 128, 154, 180], [.415, .330, .470, .640, .450, .600, .500, .720])
def mantle(P): r_, phi = polar(P); return r_ - rim(phi) - .085 * (noise3(abx(P), 8., 2) - .5)
def mud(P): r_, phi = polar(P); w = noise3(abx(P), 7., 2) - .5; lr = np.log(r_ + .035); return cracks(np.c_[phi * .215 + .03 * w, lr * .205 + .02 * w, 0 * phi], .125, 12, .22, .06) + (r_,)
def mudreg(P): _, _, e, r_ = mud(P); return smax(.0045 - .120 * e * (.35 + 1.6 * r_), mantle(P), .02)
def mudthick(P): _, i, e, r_ = mud(P); return .024 + .018 * i + .010 * smooth(.42, .05, e) + .018 * smooth(.30, .02, r_) - .012 * smooth(-.10, 0., mantle(P)) + .005 * facet(abx(P), 16., 9) + .004 * (noise3(abx(P), 30., 2) - .5)
def mudpaint(P, N): A = abx(P); _, i, e, r_ = mud(P); c, h_ = stonecol(A, N, CLAY, 3); c = c * (.80 + .40 * i)[:, None]; c = mix(c, CLAY[3], smooth(.30, .08, e) * .35); c = c * lerp(.45, 1., smooth(.09, .16, e))[:, None]; l, _, _ = cracks(A, .040, 31, .5, .05); c = c * (1 - .28 * l * smooth(.2, .5, e))[:, None]; pb = smooth(.74, .80, noise3(A + 7, 42., 2)); c = mix(c, X('#d9c6a4'), pb * .5); return c, h_ - .0014 * l + .003 * pb, np.full(len(P), .86), c * 0
for bone, z0, z1, tr in (('hips', -.62, -.28, 2400), ('spine', -.28, .06, 5200), ('chest', .06, .33, 6200), ('neck', .33, .46, 2200), ('head', .46, .62, 1000)): K.slabon(lambda P, z0=z0, z1=z1: np.maximum(mudreg(P), np.maximum(z0 - P[:, 2], P[:, 2] - z1)), mudthick, bone, ((0, .14, z0 - .02), (.56, 1.02, z1 + .02)), mudpaint, tr, round_=.012, ang=32.)
# ================================================================ whiskers: the second pair of hands
K.pal('hair', ['#4a3040', '#a88a92', '#e6d2cc'], rough=.6)
for y, z, dx, dy, L_ in ((-.060, .40, .95, .10, .26), (-.080, .36, .95, -.05, .30), (-.100, .32, .90, -.22, .28), (-.050, .33, .95, .24, .24), (-.110, .39, .80, -.42, .20)): p, n = K.hit(h(.02, y, z), V(dx, dy * .3, .05), .4); d = unit(V(dx, dy, -.10)); K.hard2([p - d * .006, p + d * L_ * .4 + V(0, .012, 0), p + d * L_ + V(0, -.03, -.05)], [.0026, .0020, .0004], 'hair', 'head', n=8, seg=4)
# ================================================================ coat: plum velvet, wine underneath, rose where the skin is bare, clay on everything that touched the ground
K.coat('#3d2635', '#573446', '#8a5a62', 'fur', .026, .42, tone=.10, gap=.22, rough=.86, bellyw=.35, marks=[
    K.m_head('#8f6272', (.225, .055, .255), (.115, .100, .115), .55), K.m_head('#744a5a', (0, -.05, .40), (.15, .14, .16), .5),
    (lambda A, N, q, P: (BARE(A, q) * lerp(1., .30, smooth(-.70, -.80, A[:, 2])), '#c0796e', 0.)), K.m_head('#d88f86', (0, -.035, .61), (.12, .12, .08), .6), (lambda A, N, q, P: (smooth(-.72, -.80, A[:, 2]) * smooth(-1.05, -.75, A[:, 2]) * .85, '#573840', 0.)),
    (lambda A, N, q, P: (smooth(.17, .05, A[:, 1] + .08 * (noise3(P, 10., 3) - .5)) * .72, '#8d5640', 0.)), (lambda A, N, q, P: (smooth(.03, -.03, mantle(A)) * .85, '#4a2a22', 0.)), (lambda A, N, q, P: (np.exp(-(polar(A)[0] / .20) ** 2) * (N[:, 1] > 0) * (A[:, 1] > .5), '#c8304e', .55))])
# ================================================================ pose: it has just come up, one hand feels the air towards you
P0 = dict(spine=[-.04, .04, 0], chest=[-.12, .06, 0], neck=[.0, -.02, 0], head=[.10, -.06, -.07], tail0=[-.16, -.24, 0], tail1=[-.08, -.26, 0], tail2=[.02, -.26, 0], tail3=[.14, -.24, 0], tail4=[.16, -.20, 0], faL=[-.75, -.06, .05], fbL=[-.55, .10, 0], fcL=[1.05, .25, .20])
K.pose = P0
K.save(tris=46000)
