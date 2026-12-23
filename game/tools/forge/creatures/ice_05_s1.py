"""ICE 5, STAGE 1. NARLET, the calf that will be Narborea. Thread, ice and eyes come from ice_05.py.
Power: at the tip of his tail a green thread has come loose, like on a pullover. Nobody has pulled it yet.
ONE IDEA: he pokes everything with his one tooth, and this time what he poked stayed on it: his first ring of ice.
THE MARK that goes through all three stages: the green thread she is wound from. One loose end at Narlet's tail; on Narvane it climbs half the lance and his tail begins to come apart; Narborea is unwound down to the shoulders.
WHAT IS STILL A CHILD: an egg with fins, a brow like a ball, eyes low and wide, freckles, a tooth no longer than his flipper.
SHAPE MOTIF: the ball and the small curl. OUTLINE: an egg with a tooth in front and a curl of thread behind."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader
use = reader('ice_05')
exec(use('import sys', "K = Whale("))
GREY, DUSK, MILK = X_('#8a8fb8'), X_('#4d4f86'), X_('#f3f4ff')
class Calf(Whale):
    def _pal(s, p, t, x, P, N, wob=0.):
        k = p.get('kind'); c, h_, r_, e = super()._pal(p, t, x, P, N, wob)
        if k == 'tusk': up_ = p.get('climb', 0.); on = smooth(up_ + .06, up_ - .06, t) if up_ else 0 * t; c = mix(mix(X_('#8fc4ee'), X_('#f6fdff'), smooth(.1, .8, x + .25 * t)) * np.ones((len(t), 3)), c, on); e = e * on[:, None] + X_('#7fd0ff') * (.10 * (1 - on))[:, None]
        return c, h_, r_, e
K = Calf('ice_05_s1'); b = K.b; B = b.bone; K.lift = .12; K.alive = .60; K.shade = (.60, .62, .82)
exec(use('def pal(', '# ================= body'))
# ================= body: an egg
ST = np.array([(.470, .612, .050, .050), (.440, .616, .118, .120), (.370, .622, .182, .190), (.250, .624, .230, .238), (.080, .620, .248, .250), (-.110, .620, .226, .232), (-.290, .627, .168, .180), (-.430, .635, .102, .120), (-.540, .641, .058, .072), (-.620, .644, .040, .044)])
q_ = np.linspace(0, len(ST) - 1, 500); CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = .62; HC = K.hc = V(0, .628, .285); K.S, K.L = .55, .48; K.nk = [V(0, .625, .22)]; K.nb = V(0, .625, .18); K.tail = [V(0, .642, -.56)] * 2; h = K.h
CENT = [.200, .080, -.060, -.200, -.360, -.500]
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, .62, CENT[1])); B('body0', 'body1', V(0, .62, CENT[1] + .05))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .07))
B('head', 'body0', V(0, .628, .235)); B('jaw', 'head', h(0, -.14, .08))
g_ = np.linspace(0, 499, 44).astype(int)
for a, c in zip(g_[:-1], g_[1:]): z = (CZ[a] + CZ[c]) / 2; bn = 'head' if z > .27 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, CY[a], CZ[a]), V(0, CY[c], CZ[c]), CW[a], CW[c], V(0, 1, 0), float((CH[a] + CH[c]) / (CW[a] + CW[c])), .035)
e, c = K._e, K._c
e('head', (0, .095, .085), (.300, .290, .275), .08); e('head', (0, -.085, .285), (.140, .070, .092), .05); e('jaw', (0, -.185, .165), (.170, .096, .176), .06); e('head', (.200, -.110, .050), (.135, .140, .170), .08)          # brow like a ball, upper lip, chin, cheek
MZ, MYY = np.array([.395, .410, .432, .462, .530]), np.array([.5475, .5440, .5415, .5395, .5385]); my_ = PI(MZ, MYY); K.nz = .30; K.nos = []; K.my = lambda P: my_(np.clip(P[:, 2], MZ[0], MZ[-1])); K.mz = (MZ[0] - HC[2], MZ[-1] - HC[2])
for z in np.arange(MZ[0] + .008, .525, .010): sl = float(my_(min(z + .01, .52)) - my_(z - .01)) / .02; b.slab('jaw', V(0, float(my_(z)), z), V(.17, float(my_(z)), z), .007, .012, unit(V(0, 1, -sl)), .16, .004, -1)
AT, LK = (.2560, -.0050, .1360), unit(V(.72, .04, .69)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2])); K.tilt = 3
b.cut('head', h(*(a_ + LK * .034)), V(.126, .110, .050) * H, .036 * H, rot(0, yw, 3)); b.ell('head', h(*(a_ - LK * .058)), V(.112, .108, .082) * H, .012 * H, rot(0, yw, 0))
EYES['narwal'] = [(-1.03, -.22), (-.68, .34), (-.06, .64), (.56, .62), (1.03, .24), (.92, -.28), (.44, -.66), (-.16, -.78), (-.74, -.60)]
K.look('narwal', at=AT, look=tuple(LK), size=.1040, top='#2ff2a2', low='#ff4fcb', tilt=-2, lid=0, slit=.54, tall=.54, iris=(.00, .00, .88), glow=.42)
exec(use('def lid', 'lid((')); lid((0, 1, 2, 3, 4), .13, .0078, .001, .010); lid((0, 8, 7, 6, 5, 4), -.11, .0058, -.002, .009)
exec(use('def paddle', 'PF, PW ='))
PF, PW = paddle('pf', 'body0', [(.175, .515, .175), (.250, .452, .150), (.318, .420, .085), (.352, .432, .025)], [.056, .082, .080, .014], [(.45, .85, .20), (.40, .90, .2), (.20, .97, .2), (-.20, .95, .2)], .24, 2)
FP, FW = paddle('fl', 'body5', [(.016, .644, -.590), (.095, .646, -.640), (.185, .656, -.705), (.232, .670, -.775)], [.042, .078, .072, .012], [(0, 1, .1), (0, 1, .1), (-.1, 1, .1), (-.25, 1, .1)], .20, 1); B('veil0', 'flaL', V(-.226, .668, -.770))
b.cut('head', V(0, .860, .215), V(.026, .016, .012), .010)
K.nline = catmull([V(0, .62, .15), V(0, .625, .22), HC], 40); K.bline = catmull([V(0, .62, .18), V(0, .62, 0), V(0, .635, -.35), V(0, .642, -.58)], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= the lance', ('edge=.13', 'edge=.08'))); exec(use('def tube', 'tw = np.linspace')); exec(use('def needle', 'POSE ='))
def lance(PT, RAD, turns, bone, pal_='tusk', n=110, m=26, deep=.26):
    """A tusk along a bent line: two windings, to the left. Returns its middle line, the direction of the groove and the outer radius."""
    C = catmull(PT, n); T = unit3(np.gradient(C, axis=0)); q = unit3(np.cross(V(0, 1, 0), T)); w = np.cross(T, q); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; t = t / t[-1]; rad = np.interp(t, np.linspace(0, 1, len(RAD)), RAD); an = np.arange(m) / m * 6.283; tw = 6.283 * turns; W2 = (.5 + .5 * np.cos(2 * an[None] - 2 * tw * t[:, None])) ** .55; R_ = rad[:, None] * (1.06 - deep + deep * W2); G = C[:, None] + (q[:, None] * np.cos(an)[None, :, None] + w[:, None] * np.sin(an)[None, :, None]) * R_[..., None]; grid(G, np.repeat(t[:, None], m, 1), W2, pal_, bone, out=C)
    tip = C[-1] + T[-1] * .004; v = np.vstack([G[-1], [tip]]); f = np.array([[j, (j + 1) % m, m] for j in range(m)]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn @ T[-1]).sum() > 0 else f[:, ::-1]; add(v, f, np.ones(m + 1), np.ones(m + 1), pal_, bone); aw = tw * t + np.pi / 2; return C, T, q[:] * np.cos(aw)[:, None] + w * np.sin(aw)[:, None], rad, t
def icering(c0, ax, r0, bone, tk0=.012, i=0):
    """A ring of ice with a lumpy, melted edge."""
    T_ = unit(ax); u1 = unit(np.cross(T_, V(0, 1, .1))); u2 = np.cross(T_, u1); a = np.arange(40) / 40 * 6.283; k_ = r0 * (1 + .045 * np.sin(a * 5 + i) + .025 * np.sin(a * 11 + i)); er2 = u1 * np.cos(a)[:, None] + u2 * np.sin(a)[:, None]; C = c0 + er2 * k_[:, None]; q_ = np.arange(7) / 7 * 6.283; tk = tk0 * (1 + .28 * np.sin(a * 4 + i * 2) + .12 * np.sin(a * 9 + i)); G = C[:, None] + (er2[:, None] * np.cos(q_)[None, :, None] * 1.5 + T_[None, None] * np.sin(q_)[None, :, None]) * tk[:, None, None]; G = np.concatenate([G, G[:1]]); grid(G, np.repeat((.45 + .45 * np.cos(q_))[None], 41, 0), np.repeat(np.linspace(0, 1, 41)[:, None], 7, 1), 'wave', bone, out=np.concatenate([C, C[:1]]))
# ================= the tooth, and what he has poked with it
T0 = h(.045, -.082, .352); LC_, LT, _, _, _ = lance([T0 - V(0, .004, .03), T0 + V(.004, .004, .045), T0 + V(.010, .014, .105), T0 + V(.012, .034, .170)], [.0215, .0225, .0160, .0100, .0028], 2.6, 'head', n=60, m=22)
B('ring0', 'head', LC_[38]); icering(LC_[38] - V(0, .020, 0), LT[38] + V(.25, .35, 0), .040, 'ring0', .0078, 2)
for i, (q, L_) in enumerate(((V(.055, .040, .015), .024), (V(-.050, .055, .030), .018), (V(.020, .085, .055), .014))): B(f'orb{i}', 'ring0', LC_[38] + q); needle(LC_[38] + q - V(0, L_ / 2, 0), V(rj(.6), 1, rj(.6)), L_, L_ * .26, f'orb{i}')          # splinters: it was still warm from making
# ================= the loose end of the thread
q0 = V(-.226, .668, -.772); LOO = catmull([V(-.140, .652, -.672), V(-.190, .660, -.722), q0, q0 + V(-.030, .012, -.070), q0 + V(-.015, .060, -.130), q0 + V(.030, .085, -.105), q0 + V(.025, .050, -.070), q0 + V(-.020, .055, -.095), q0 + V(-.050, .100, -.160), q0 + V(-.030, .150, -.215)], 130); tube(LOO[:42], .0040, 'thread', 'flaL', 5); tube(LOO[41:], np.interp(np.linspace(0, 1, 89), [0, .8, 1], [.0046, .0038, .0012]), 'thread', 'veil0', 5); K.ball(LOO[-1], .0085, 'thread', 'veil0', False)
# ================= paint: grey above, milk below, freckles everywhere
EY = K.dec[0]; r = K.r; FQ_ = r.uniform([-.27, .36, -.62], [.27, .90, .52], (5200, 3)); FQ_[:, 0] = np.abs(FQ_[:, 0]); FQ_ = FQ_[np.abs(field(K.base, FQ_)) < .028][:1500]; FT_ = cKDTree(FQ_); FR_ = r.uniform(.45, 1., len(FQ_)) ** 1.8; TF = cKDTree(np.vstack([FP, PF]))
def paint(s, P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; x, y, z = A.T; w1 = noise3(P, 5., 3) - .5; zc = np.clip(z, -.62, .46); v = (y - atz(zc, CY)) / atz(zc, CH); vv = .5 - .5 * v + .16 * w1; hm, em, ro = .0012 * (noise3(P, 70., 2) - .5), np.zeros((n, 3)), np.full(n, .55)
    c = ramp(['#565a90', '#7279ac', '#9aa1ca', '#d5daf2', '#f7f8ff'], np.clip(vv * 1.10 - .04, 0, 1)); c = c * (1 + .10 * (noise3(P, 22., 3) - .5))[:, None]; dl, _ = TF.query(A); limb = smooth(.085, .050, dl) * (np.maximum(x - .13, 0) > 0); c = mix(c, ramp(['#6a70a6', '#8f96c4'], smooth(-.4, .6, N[:, 1])), limb * .7 * (z < -.55) + limb * .7 * (z > -.1))
    d, j = FT_.query(A); rr = FR_[j] * .0105; fk = smooth(1.12, .80, d / np.maximum(rr, 1e-5) + .5 * (noise3(P, 120., 2) - .5)) * smooth(.86, .60, vv); c = mix(c, MILK, fk * .92); em += X_('#cfd6ff') * (fk * .10)[:, None]
    d = A - EY['o']; u, w = d @ EY['u'] / EY['z'], d @ EY['v'] / EY['z']; near = np.linalg.norm(d, axis=1) < EY['z'] * 3.; r_ = np.hypot(u * .92, w); c = mix(c, X_('#c9d0f0'), smooth(2.0, 1.25, r_) * near * .55); c = mix(c, X_('#3a3c70'), smooth(1.30, 1.04, r_) * near * .65)
    lip = smooth(.0046, .0018, np.abs(y - K.my(P))) * smooth(MZ[0] - .008, MZ[0] + .010, z); c = mix(c, X_('#4d4f86'), lip * .75); bl = smooth(1.15, .80, np.linalg.norm((A - V(0, .853, .215)) / V(.032, .026, .016), axis=1)); c = mix(c, X_('#33356a'), bl * .8)
    lo_ = np.min([np.linalg.norm(P - q, axis=1) for q in LOO[:46:3]], 0); g = np.exp(-(lo_ / .016) ** 2); c = mix(c, GREEN, g * .8); em += GREEN * (g * .40)[:, None]; return c, hm, ro, em
K.coat('#7279ac', '#9aa1ca', '#f7f8ff')
exec(use('def chainw', 'K.reweigh = reweigh', ('((.80, .14), (.42, .24), (.02, .24), (-.37, .24), (-.73, .22), (-1.06, .20))', '((.260, .06), (.140, .08), (.010, .08), (-.130, .08), (-.280, .08), (-.430, .07))'))); K.reweigh = reweigh; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k): parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), parts[0]['w'], [q[0] for q in bones]).astype(np.float32); write_(path, bones, parts, **k)
kit_.write_glb = write_glb_
# ================= pose: head on one side. What is that on my tooth?
K.pose = dict(root=[-.10, 0, -.10], body0=[-.04, .08, 0], head=[-.02, .16, .16], body2=[.08, -.10, 0], body3=[.12, -.14, 0], body4=[.14, -.14, 0], body5=[.12, -.06, -.06], flaR=[-.12, 0, .16], flaL=[-.12, 0, -.16], pfaR=[.10, -.10, -.20], pfaL=[-.10, .15, .30])
dense_unwrap([(1.8, lambda c: (c[:, 2] > .22) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .006))])
from wonder import wonder
wonder(K, trace='light', power=tuple(LOO[-1]), reach=.16)
K.save(tris=20000, head_tex=1.)
