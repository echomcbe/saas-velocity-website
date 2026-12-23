"""ICE 5, STAGE 2. NARVANE, the half-grown one. Eyes, fins, thread and ice ring come from ice_05.py, skin and tusk from Narlet.
Power: the green thread has found the tusk. It has climbed half of it and hangs loose from there; behind, the tail begins to come apart into ribbons of light.
ONE IDEA: the tusk grew faster than the whale. It is crooked and far too heavy, it pulls her nose to the ground, and she swims on as if nothing were the matter.
THE MARK that goes through all three stages: the green thread she is wound from. A loose end at Narlet's tail; here halfway up the lance; Narborea is unwound down to the shoulders.
WHAT IS HALF GROWN: a slim body with a big brow, a kinked lance, one and a half turns of the ring of ice, six short ribbons at the flukes, the first green seams in the skin.
SHAPE MOTIF: the winding line, still with knots in it. OUTLINE: a long comma that hangs from its tail."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from family import reader
use, kid = reader('ice_05'), reader('ice_05_s1')
exec(use('import sys', "K = Whale(")); exec(kid('GREY, DUSK', 'K = Calf('))
class Teen(Calf):
    def _pal(s, p, t, x, P, N, wob=0.):
        if p.get('kind') == 'silk':          # t: from the fluke to the free end, x: across the ribbon
            r1 = noise3(np.c_[t * 3 + P[:, 0] * 4, x * 9, 0 * t], 1., 3); c = ramp(['#473f9c', '#1f8f96', '#23dc94', '#7dffc8', '#9a6cff'], np.clip(t * 1.05 + .22 * (r1 - .5), 0, 1)) * (.70 + .60 * r1)[:, None]; fr = smooth(.72, .98, np.abs(x * 2 - 1)); c = mix(c, X_('#a8ffe0'), fr * .55); return c, 0 * t, np.full(len(t), .5), c * (smooth(.0, .35, t) * (.22 + .50 * r1 + .3 * fr))[:, None]
        return super()._pal(p, t, x, P, N, wob)
K = Teen('ice_05_s2'); b = K.b; B = b.bone; K.lift = .30; K.alive = .55; K.shade = (.54, .58, .82)
exec(use('def pal(', '# ================= body')); pal('silk', 'silk'); K.pals['tusk']['climb'] = .50
# ================= body: long and slim, the brow is ahead of the rest
ST = np.array([(.800, .905, .055, .058), (.765, .908, .122, .128), (.690, .912, .180, .195), (.560, .912, .222, .238), (.380, .905, .250, .268), (.130, .900, .254, .274), (-.140, .902, .218, .248), (-.400, .912, .156, .202), (-.620, .922, .096, .140), (-.800, .930, .055, .088), (-.950, .934, .040, .052)])
q_ = np.linspace(0, len(ST) - 1, 600); CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = .80; HC = K.hc = V(0, .912, .580); K.S, K.L = .90, .80; K.nk = [V(0, .908, .47)]; K.nb = V(0, .908, .42); K.tail = [V(0, .932, -.85)] * 2; h = K.h
CENT = [.420, .160, -.100, -.360, -.580, -.780]
B('root', None, [0, 0, 0]); B('body1', 'root', V(0, .90, CENT[1])); B('body0', 'body1', V(0, .90, CENT[1] + .08))
for i in range(2, 6): B(f'body{i}', f'body{i-1}', V(0, float(atz(CENT[i], CY)), CENT[i] + .12))
B('head', 'body0', V(0, .912, .480)); B('jaw', 'head', h(0, -.13, .06))
g_ = np.linspace(0, 599, 54).astype(int)
for a, c in zip(g_[:-1], g_[1:]): z = (CZ[a] + CZ[c]) / 2; bn = 'head' if z > .52 else f'body{int(np.argmin(np.abs(np.array(CENT) - z)))}'; b.slab(bn, V(0, CY[a], CZ[a]), V(0, CY[c], CZ[c]), CW[a], CW[c], V(0, 1, 0), float((CH[a] + CH[c]) / (CW[a] + CW[c])), .045)
e, c = K._e, K._c
e('head', (0, .090, .110), (.250, .238, .232), .09); e('head', (0, -.090, .240), (.130, .066, .090), .05); e('jaw', (0, -.185, .140), (.160, .088, .162), .06); e('head', (.180, -.110, .020), (.112, .125, .150), .09)
MZ, MYY = np.array([.695, .710, .734, .768, .860]), np.array([.8150, .8110, .8075, .8045, .8025]); my_ = PI(MZ, MYY); K.nz = .30; K.nos = []; K.my = lambda P: my_(np.clip(P[:, 2], MZ[0], MZ[-1])); K.mz = (MZ[0] - HC[2], MZ[-1] - HC[2])
for z in np.arange(MZ[0] + .009, .850, .012): sl = float(my_(min(z + .01, .85)) - my_(z - .01)) / .02; b.slab('jaw', V(0, float(my_(z)), z), V(.23, float(my_(z)), z), .009, .016, unit(V(0, 1, -sl)), .17, .005, -1)
AT, LK = (.2580, -.0060, .1120), unit(V(.76, .06, .65)); a_ = np.array(AT); yw = np.degrees(np.arctan2(LK[0], LK[2])); K.tilt = 4
b.cut('head', h(*(a_ + LK * .032)), V(.108, .090, .046) * H, .034 * H, rot(0, yw, 4)); b.ell('head', h(*(a_ - LK * .048)), V(.090, .085, .072) * H, .012 * H, rot(0, yw, 0))
EYES['narwal'] = [(-1.05, -.24), (-.68, .26), (-.05, .52), (.58, .50), (1.06, .16), (.84, -.36), (.26, -.68), (-.36, -.70), (-.78, -.54)]
K.look('narwal', at=AT, look=tuple(LK), size=.0880, top='#2ff2a2', low='#ff4fcb', tilt=-2, lid=0, slit=.46, tall=.46, iris=(.01, .04, .78), glow=.50)
exec(use('def lid', 'lid((')); lid((0, 1, 2, 3, 4), .18, .0105, .002, .012); lid((0, 8, 7, 6, 5, 4), -.15, .0070, -.002, .010)
exec(use('def paddle', 'PF, PW ='))
PF, PW = paddle('pf', 'body0', [(.185, .780, .395), (.300, .690, .370), (.420, .625, .290), (.510, .625, .190), (.545, .665, .110)], [.070, .108, .118, .085, .014], [(.45, .85, .20), (.45, .85, .2), (.25, .95, .2), (-.20, .95, .2), (-.50, .80, .2)], .20, 2)
FP, FW = paddle('fl', 'body5', [(.018, .934, -.900), (.150, .940, -.955), (.300, .958, -1.060), (.385, .985, -1.190)], [.050, .098, .086, .012], [(0, 1, .1), (0, 1, .1), (-.1, 1, .1), (-.25, 1, .1)], .17, 1); B('veil0', 'flaR', V(.200, .945, -1.060)); B('veil1', 'flaL', V(-.200, .945, -1.060))
b.cut('head', V(0, 1.172, .440), V(.034, .021, .015), .013)
K.nline = catmull([V(0, .90, .35), V(0, .908, .47), HC], 40); K.bline = catmull([V(0, .90, .42), V(0, .90, 0), V(0, .92, -.55), V(0, .932, -.88)], 60)
K.freeze()
from eyes import alive
exec(use('def eye_paint', '# ================= the lance', ('edge=.13', 'edge=.09'))); exec(use('def tube', 'tw = np.linspace')); exec(use('def needle', 'POSE =')); exec(kid('def lance', 'def icering')); exec(kid('def icering', '# ================= the tooth'))
# ================= THE LANCE: too long, too heavy, and it did not grow straight
T0 = h(.045, -.078, .300); LC_, LT, LG, LR_, Lt = lance([T0 - V(0, .006, .040), T0 + V(.004, .014, .110), T0 + V(.050, .018, .330), T0 + V(.012, -.050, .560), T0 + V(.062, -.090, .800), T0 + V(.030, -.180, 1.020)], [.0430, .0475, .0430, .0350, .0230, .0036], 6.5, 'head', n=190, m=32)
i_ = int(np.searchsorted(Lt, .52)); THR = (LC_ + LG * (LR_ * .98 + .003)[:, None])[:i_]; tube(THR, .0072, 'thread', 'head', 5)          # the thread, halfway up
q0 = THR[-1]; B('veil2', 'head', q0); LOO = catmull([THR[-9], q0, q0 + V(.045, .035, .060), q0 + V(.110, .010, .105), q0 + V(.125, -.075, .085), q0 + V(.070, -.105, .050), q0 + V(.055, -.050, .070), q0 + V(.110, -.040, .130), q0 + V(.170, -.110, .165), q0 + V(.165, -.215, .150)], 120); tube(LOO, np.interp(np.linspace(0, 1, 120), [0, .85, 1.], [.0070, .0058, .0016]), 'thread', 'veil2', 5); K.ball(LOO[-1], .0125, 'thread', 'veil2', False)
TA = unit(LC_[90] - LC_[20]); tq = unit(np.cross(V(0, 1, 0), TA)); tu = np.cross(TA, tq); axis = lambda t: np.stack([np.interp(t, Lt, LC_[:, i]) for i in range(3)], -1)
exec(use('NW = 230', '# ================= she is as long', ('ts = .120 + .60 * s_ ** .94', 'ts = .100 + .230 * s_ ** .94'), ('6.283 * 3.05', '6.283 * 1.45'), ('[.062, .104, .128, .106, .078, .052, .036]', '[.050, .078, .094, .086, .072, .058, .046]'), ('[.006, .026, .046, .040, .026, .004]', '[.005, .019, .034, .030, .020, .003]')))
for i, (j, r0) in enumerate(((150, .058), (176, .040))): B(f'ring{i}', 'head', LC_[j]); icering(LC_[j] + V(0, -.024, 0) * (1 - i * .5), LT[j] + V(.22, .40, 0), r0, f'ring{i}', .0095 - .002 * i, i + 3)          # two rings of ice that have slid down to the heavy end
# ================= the tail begins to come apart
def ribbon(path, w0, bone, side, roll=0.):
    """A strip of light: wide where it leaves the fluke, running to a point; both sides."""
    C = catmull(path, 34); T = unit3(np.gradient(C, axis=0)); s = np.linspace(0, 1, 34); sd = unit3(np.cross(T, V(0, 1, 0))) * side; up = unit3(np.cross(sd, T)); a = roll + .9 * np.sin(s * 5 + roll * 3) * s; d = sd * np.cos(a)[:, None] + up * np.sin(a)[:, None]; w = w0 * np.interp(s, [0, .25, .6, 1.], [.80, 1., .78, .02]); X = np.linspace(-1, 1, 5); nn = unit3(np.cross(d, T)); G = C[:, None] + d[:, None] * (X[None] * w[:, None])[..., None] + nn[:, None] * (.20 * X[None] ** 2 * w[:, None])[..., None]
    for sg in (0, 1): g = G - nn[:, None] * 4e-4 * sg; m = 5; f = np.array([q for i in range(33) for j in range(4) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1])]); v = g.reshape(-1, 3); n_ = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if (n_ @ nn[0] > 0) == (sg == 0) else f[:, ::-1]; add(v, f, np.repeat(s, 5), np.tile(X * .5 + .5, 34), 'silk', bone)
for c_, bn in ((1, 'veil0'), (-1, 'veil1')):
    for k, (x_, z_, L_, dy, w0) in enumerate(((.055, -.965, .46, .10, .036), (.170, -1.020, .62, .02, .044), (.270, -1.085, .54, .14, .040), (.350, -1.165, .36, .06, .028))): o = V(c_ * x_, .942 + .10 * x_, z_ + .035); L_ = L_ * (1.12 if (c_ > 0) == (k % 2 == 0) else .88); ribbon([o, o + V(c_ * .02, .010 + dy * .2, -L_ * .30), o + V(c_ * (.07 + .04 * k), dy, -L_ * .65), o + V(c_ * (.05 + .07 * k), dy * .4 + .05 * (k % 2), -L_)], w0, bn, c_, .35 * (k - 1.5) * c_)
# ================= paint
EY = K.dec[0]; r = K.r; FQ_ = r.uniform([-.28, .60, -.96], [.28, 1.20, .86], (9000, 3)); FQ_[:, 0] = np.abs(FQ_[:, 0]); FQ_ = FQ_[np.abs(field(K.base, FQ_)) < .032][:2600]; FT_ = cKDTree(FQ_); FR_ = r.uniform(.45, 1., len(FQ_)) ** 1.8; TF = cKDTree(np.vstack([FP, PF]))
exec(kid('def paint', 'K.coat', ('np.clip(z, -.62, .46)', 'np.clip(z, -.95, .79)'), ("['#565a90', '#7279ac', '#9aa1ca', '#d5daf2', '#f7f8ff']", "['#2a2468', '#453d9a', '#6e66ca', '#b9b4f0', '#f4f2ff']"), ("['#6a70a6', '#8f96c4']", "['#352e80', '#6158bc']"), ('smooth(.085, .050, dl) * (np.maximum(x - .13, 0) > 0)', 'smooth(.120, .080, dl) * (np.maximum(x - .16, 0) > 0)'), ('(z < -.55)', '(z < -.86)'), ('(z > -.1)', '(z > .04)'), ('* .0105', '* .0125'), ('* .10)[:, None]\n', '* .18)[:, None]\n'), ("X_('#c9d0f0'), smooth(2.0", "X_('#8f88e0'), smooth(2.0"), ("X_('#3a3c70')", "X_('#1c1650')"), ("X_('#4d4f86'), lip", "X_('#1f1a58'), lip"), ('V(0, .853, .215)) / V(.032, .026, .016)', 'V(0, 1.165, .440)) / V(.042, .034, .022)'), ('for q in LOO[:46:3]', 'for q in THR[::4]')))
skin1 = paint
def paint(s, P, N):
    c, hm, ro, em = skin1(s, P, N); z = P[:, 2]; zc = np.clip(z, -.95, .79); a = np.arctan2(P[:, 0] / atz(zc, CW), (P[:, 1] - atz(zc, CY)) / atz(zc, CH)); body = np.hypot(P[:, 0] / atz(zc, CW), (P[:, 1] - atz(zc, CY)) / atz(zc, CH)) < 1.12; tw = -1.1 * smooth(.35, -.95, z); sm = np.abs(((a - tw) / 6.283 * 10) % 1 - .5) * 2; k = smooth(.12, -.60, z + .10 * (noise3(P, 7., 2) - .5) * 2); seam = smooth(lerp(.995, .90, k), 1., sm) * k * body; c = mix(c, GREEN, seam * .9); em += GREEN * (seam * .60)[:, None]          # the first seams, from the tail forward
    fl = smooth(-.93, -1.10, z); c = mix(c, X_('#1f8f96'), fl * .55); em += GREEN * (.12 * fl)[:, None]; return c, hm - .0015 * seam, ro, em
K.coat('#453d9a', '#6e66ca', '#f4f2ff')
exec(use('def chainw', 'K.reweigh = reweigh', ('((.80, .14), (.42, .24), (.02, .24), (-.37, .24), (-.73, .22), (-1.06, .20))', '((.520, .09), (.290, .13), (.030, .14), (-.230, .14), (-.470, .13), (-.690, .12))'))); K.reweigh = reweigh; write_ = kit_.write_glb
def write_glb_(path, bones, parts, **k): parts[0]['w'] = reweigh(np.asarray(parts[0]['v'], float), parts[0]['w'], [q[0] for q in bones]).astype(np.float32); write_(path, bones, parts, **k)
kit_.write_glb = write_glb_
# ================= pose: nose down, tail up, and onward
K.pose = dict(root=[.30, 0, -.08], body0=[.02, .08, 0], head=[-.10, .14, .06], body2=[.10, -.12, 0], body3=[-.10, -.14, 0], body4=[-.18, -.14, -.04], body5=[-.20, -.04, -.08], flaR=[.14, 0, .14], flaL=[.14, 0, -.10], pfaR=[.20, -.15, .22], pfaL=[-.10, .15, -.16], pfbR=[0, 0, .15], pfbL=[0, 0, -.12])
dense_unwrap([(1.9, lambda c: (c[:, 2] > .50) & (field(K.base, np.c_[np.abs(c[:, 0]), c[:, 1:]]) < .008))])
from wonder import wonder
wonder(K, into='light', shed=['silk'], trace='light', power=tuple(LOO[-1]), reach=.30)
K.save(tris=24000, head_tex=1.)
