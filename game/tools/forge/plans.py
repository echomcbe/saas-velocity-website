"""Body plans and ready-made detail for every kind of animal. Read GUIDE2.md first; examples in creatures/.

    from plans import *
    K = Beast('electric_01'); K.quad(...) | K.sprawl(...) | K.upright(...) | K.bird(...) | K.serpent(...) | K.swimmer(...) | K.bug(...) and K.limb / K.tentacle for anything else
    head: K.canine K.feline K.long K.bear K.rodent K.primate K.reptile K.beak K.fish K.dragon K.trunk ; K.look('fierce', ...) ; K.freeze()
    detail: K.horn K.spike K.crystal K.leaf (feather, leaf, petal, bolt, fan) K.wing K.skinwing K.bugwing K.finsheet K.lock K.blade K.plate K.mane K.flamelet K.ringof K.ball
    colour: K.pal(name, ...) for every added part ; K.coat(...) for the body ; K.pose = {...} ; K.save()
Everything on x > 0 is mirrored to the other side by itself.
"""
from hero import *
from scipy.interpolate import PchipInterpolator
STAGE = int(os.environ.get('STAGE', 3))
def st(a, b, c): return (a, b, c)[STAGE - 1]
def align(d, z=(0, 0, 1)): y = unit(V(*d)); x = np.cross(y, V(*z)); x = unit(x) if np.linalg.norm(x) > 1e-3 else V(1, 0, 0); return np.stack([x, y, np.cross(x, y)], 1)
def bez(P, t): P = catmull(P, 64); i = np.clip(np.asarray(t) * 63, 0, 63); j = np.minimum(i.astype(int), 62) if np.ndim(i) else min(int(i), 62); return P[j] + (P[j + 1] - P[j]) * (i - j if not np.ndim(i) else (i - j)[..., None])
def unit3(a): return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
def ramp(cs, t): cs = [hexc(q) if isinstance(q, str) else np.asarray(q) for q in cs]; n = len(cs) - 1; t = np.clip(t, 0, 1) * n; i = np.minimum(t.astype(int), max(n - 1, 0)); C = np.array(cs + [cs[-1]]); f = t - i; f = f * f * (3 - 2 * f); return C[i] + (C[i + 1] - C[i]) * f[:, None]
EYES = dict(  # outline in half-widths: outer corner is +x, inner corner -x, listed from the inner corner over the top
    fierce=[(-1.05, -.30), (-.55, .02), (.05, .22), (.70, .40), (1.15, .58), (.95, .10), (.40, -.26), (-.25, -.40), (-.75, -.42)],
    noble=[(-1.05, -.22), (-.55, .20), (.05, .40), (.65, .40), (1.12, .30), (.90, -.02), (.40, -.32), (-.20, -.44), (-.75, -.38)],
    sly=[(-1.05, -.18), (-.50, .10), (.10, .22), (.70, .26), (1.20, .34), (.85, .02), (.35, -.18), (-.25, -.26), (-.75, -.26)],
    calm=[(-1.00, -.10), (-.60, .16), (.0, .26), (.60, .20), (1.02, .02), (.70, -.24), (.20, -.40), (-.35, -.40), (-.80, -.26)],
    wild=[(-1.02, -.10), (-.60, .34), (.0, .54), (.60, .56), (1.08, .44), (.98, .0), (.50, -.38), (-.15, -.52), (-.72, -.40)],
    big=[(-.98, -.05), (-.70, .46), (-.10, .74), (.55, .70), (1.00, .34), (.96, -.16), (.52, -.62), (-.10, -.76), (-.70, -.50)],
    bead=[(-.80, .0), (-.56, .56), (.0, .80), (.56, .56), (.80, .0), (.56, -.56), (.0, -.80), (-.56, -.56)])
class Beast(Hero):
    def __init__(s, name):
        super().__init__(name); s.name = name; s.pals, s.pi, s.pose, s.lift, s.sh = {}, {}, {}, 0., {}; s.claws = []; s.tail = [V(0, 0, -.5), V(0, 0, -1.)]; s.nb = V(0, 0, 0); s.L, s.S, s.G, s.leg, s.H = .5, 1., .2, 1., .6; s.orn = st(.42, .74, 1.); s.coatf = None; s.sheetids = []; s.alive = .12
    # ------------------------------------------------------------ colours of added parts
    def pal(s, name, c, rim=None, rib=None, barbs=0., rings=0, glow=0., rough=.5, rimw=.16, edge=0., spots=None, veins=None):
        """c: colours root to tip. rim: edge colour, rib: midrib colour, barbs: feather lines 0..1, rings: number of rings, glow: 0..1 or (root, tip), veins: colour of a vein net (sheets), spots: (colour, count)."""
        if name not in s.pi: s.pi[name] = len(s.pi)
        s.pals[name] = dict(c=[c] if isinstance(c, str) else c, rim=rim, rib=rib, barbs=barbs, rings=rings, glow=glow, rough=rough, rimw=rimw, edge=edge, spots=spots, veins=veins); return name
    def T(s, name): return float(s.pi[name]) if name in s.pi else (_ for _ in ()).throw(KeyError(f'no palette {name}, call K.pal first'))
    def _pal(s, p, t, x, P, N, wob=0.):
        """x: 0 on the middle, 1 on the edge."""
        c = ramp(p['c'], t + wob); g = p['glow']; g = np.full(len(t), g, float) if not isinstance(g, (tuple, list)) else lerp(g[0], g[1], smooth(0, 1, t)); hm = np.zeros(len(t))
        if p['barbs']: b = .5 + .5 * np.sin((t * 1.0 - x * .30) * 6.283 * 24); c = c * (1 - .22 * p['barbs'] * b)[:, None]; hm -= .0010 * p['barbs'] * b
        if p['rings']: b = (.5 + .5 * np.cos(t * p['rings'] * 6.283)) ** 2; c = c * (1 - .38 * b * (1 - .7 * t))[:, None]; hm -= .0014 * b
        if p['veins']: _, _, e = cracks(P, .16, 4, .5); v = smooth(.05, .012, e) * smooth(1., .5, t); c = mix(c, hexc(p['veins']), v * .6); hm -= .001 * v
        if p['spots']: q = np.sin(P[:, 0] * p['spots'][1] * 3.1 + 1) * np.sin(P[:, 1] * p['spots'][1] * 3.3) * np.sin(P[:, 2] * p['spots'][1] * 2.9 + 2); c = mix(c, hexc(p['spots'][0]), smooth(.42, .50, np.abs(q)))
        if p['rib']: r = np.exp(-(x / .09) ** 2) * smooth(1., .75, t); c = mix(c, hexc(p['rib']), r * .9); hm += .0016 * r
        if p['rim']: r = np.maximum(smooth(1 - p['rimw'] * 1.5, 1 - p['rimw'] * .6, x), smooth(1 - p['rimw'], 1., t)); c = mix(c, hexc(p['rim']), r * .9)
        if p['edge']: c = c * (1 + p['edge'] * (smooth(.3, .9, np.abs(N[:, 1])) - .4))[:, None]
        return c, hm, np.full(len(t), p['rough']), c * g[:, None]
    # ------------------------------------------------------------ bones and limbs
    def pair(s, n, parent, at):
        for q, c in ((-1, 'L'), (1, 'R')): s.b.bone(n + c, parent + c if parent + 'R' in s.b.names else parent, V(*at) * V(q, 1, 1))
    def spine(s, names, parent, pts, rad, k=.06, flat=1., up=(0, 1, 0), smooth_=True):
        """A chain on the middle line: neck, tail, body of a snake. flat: height / width. More points than names is fine. Returns the smooth line."""
        P = catmull([V(*p) for p in pts], max(len(pts) * 3, 10)) if smooth_ else np.array([V(*p) for p in pts]); n = len(P); R = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad); m = len(names)
        for i, q in enumerate(names): s.b.bone(q, parent if i == 0 else names[i - 1], P[int(round(i / m * (n - 1)))])
        for i in range(n - 1):
            q = names[min(m - 1, int((i + .5) / (n - 1) * m))]; T = unit(P[i + 1] - P[i]); u = V(*up) - T * np.dot(V(*up), T); s.b.slab(q, P[i], P[i + 1], R[i], R[i + 1], unit(u), flat, k) if abs(flat - 1) > .02 else s.b.cap(q, P[i], P[i + 1], R[i], R[i + 1], k)
        return P
    def limb(s, n, parent, pts, rad, foot=None, paw=1., toes=4, bulge=(1.15, 1.05), k=.05):
        """Leg or arm on the right side (mirrored). pts: joint on the body, elbow, wrist, ... Bones are n+'a', n+'b', ... foot: paw hoof talon flat hand None."""
        P = [V(*p) for p in pts]; nm = [n + c for c in 'abcdefgh'[:len(P) - 1]]; par = parent
        for q, p in zip(nm, P): s.pair(q, par, p); par = q
        for i in range(len(P) - 1):
            d = P[i + 1] - P[i]; l = np.linalg.norm(d); s.b.cap(nm[i] + 'R', P[i], P[i + 1], rad[i], rad[i + 1], k if i == 0 else .035)
            if i < len(bulge) and bulge[i]: s.b.ell(nm[i] + 'R', lerp(P[i], P[i + 1], .34), [rad[i] * 1.06 * bulge[i], l * .40, rad[i] * 1.24 * bulge[i]], .045, align(d))
        b, j = nm[-1] + 'R', P[-1]
        if foot == 'paw': s.paw(b, j, paw, toes)
        elif foot == 'hoof': s.hoof(b, j, paw)
        elif foot == 'talon': s.talon(b, j, paw, toes)
        elif foot == 'flat':
            s.b.cap(b, V(j[0], .10 * paw, j[2]), V(j[0], .035 * paw, j[2] + .01), rad[-1] * 1.05, rad[-1] * 1.22, .03)
            for a in np.linspace(-.9, .9, toes): s.b.ell(b, V(j[0] + np.sin(a) * rad[-1] * 1.12, .032 * paw, j[2] + .01 + np.cos(a) * rad[-1] * 1.12), V(.030, .034, .022) * paw, .006, rot(0, np.degrees(a)))
        elif foot == 'hand': s.hand(b, j, P[-1] - P[-2], paw, toes)
        return P
    def talon(s, bone, j, k=1., toes=3, pal=None):
        """Bird foot: long toes with hooked claws. Claws use palette 'claw'."""
        for i in range(toes + 1):
            a = (i - (toes - 1) / 2) * .62 if i < toes else np.pi; l = (.15 if i < toes else .10) * k; d = V(np.sin(a), 0, np.cos(a)); p = V(j[0], .026 * k, j[2]); s.b.cap(bone, V(*j), p + d * l * .5 + V(0, .012 * k, 0), .024 * k, .021 * k, .02); s.b.cap(bone, p + d * l * .5 + V(0, .012 * k, 0), p + d * l, .021 * k, .017 * k, .012); s.claws.append((bone, p + d * l * 1.02, d, k * .9))
    def hand(s, bone, j, d, k=1., fingers=4, curl=.45, thumb=True):
        d = unit(d); R = align(d); side, fw = R[:, 0], R[:, 2]; s.b.ell(bone, V(*j) + d * .055 * k, V(.058, .070, .034) * k, .03, R)
        for i in range(fingers):
            a = (i - (fingers - 1) / 2) / max(1, fingers - 1); p = V(*j) + d * .105 * k + side * a * .098 * k; q = p + unit(d + side * a * .35 + fw * curl * .5) * .062 * k; e = q + unit(d + fw * curl * 1.6) * .050 * k; s.b.cap(bone, p, q, .023 * k, .021 * k, .008); s.b.cap(bone, q, e, .021 * k, .016 * k, .006); s.claws.append((bone, e, unit(d + fw * curl * 2.2), k * .8))
        if thumb: p = V(*j) + d * .040 * k - side * .052 * k; q = p + unit(d * .6 - side + fw * .6) * .070 * k; s.b.cap(bone, p, q, .025 * k, .018 * k, .012); s.claws.append((bone, q, unit(d - side * .4 + fw), k * .8))
    def claw(s, size=1., pal='claw'):
        for bone, p, d, k in s.claws: d = unit(d); s.hard2([p - d * .012 * k, p + d * .020 * k * size + V(0, .003, 0), p + d * .044 * k * size - V(0, .016 * k * (abs(d[1]) < .5), 0)], np.array([.0125, .0105, .0012]) * k * size ** .5, pal, bone, n=9, seg=9)
    def tentacle(s, n, parent, pts, rad, nb=6, k=.04, suckers=0, under=(0, -1, 0)):
        """A boneless arm on the right side, mirrored. Bones n+'a'..; suckers: how many bumps along the underside."""
        P = catmull([V(*p) for p in pts], nb * 3 + 1); R = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(rad)), rad); par = parent
        for i in range(nb): q = n + 'abcdefghijkl'[i]; s.pair(q, par, P[i * 3]); par = q
        for i in range(len(P) - 1): s.b.cap(n + 'abcdefghijkl'[min(nb - 1, i // 3)] + 'R', P[i], P[i + 1], R[i], R[i + 1], k)
        for i in range(suckers):
            t = .16 + .78 * i / max(1, suckers - 1); j = int(t * (len(P) - 2)); T = unit(P[j + 1] - P[j]); u = V(*under); u = unit(u - T * np.dot(u, T)); s.b.ell(n + 'abcdefghijkl'[min(nb - 1, j // 3)] + 'R', P[j] + u * R[j] * .92, V(.42, .22, .42) * R[j] * 1.1, .004, align(u))
        s.arms = getattr(s, 'arms', {}); s.arms[n] = P; return P
    # ------------------------------------------------------------ body plans
    def quad(s, S=1.1, L=.50, H=.72, neck=None, head=None, tail=None, tr=(.06, .055, .05, .04, .03, .012), nr=(.18, .15, .13), **k):
        """Four-legged mammal, dinosaur or dragon. S shoulder height, L half length, H head size; limb wide deep waist paw toes hoof stance as in Hero.body. neck, head, tail: absolute points for stage 3; younger stages get shorter legs, a bigger head and less neck by themselves."""
        S2, L2 = S * st(.70, .86, 1), L * st(.74, .88, 1); N0, T0 = V(0, S * .9, L), V(0, S * .9, -L); n1, t1 = V(0, S2 * .9, L2), V(0, S2 * .9, -L2); g, q = st(.52, .80, 1), st(.55, .80, 1)
        neck = neck or [(0, S * .95, L + .02), (0, S * 1.15, L + .14), (0, S * 1.30, L + .21)]; head = head or V(*neck[-1]) + V(0, .09, .09); tail = tail or [(0, S * .92, -L - .20), (0, S * .80, -L - .46), (0, S * .66, -L - .78), (0, S * .64, -L - 1.08), (0, S * .80, -L - 1.34), (0, S * 1.0, -L - 1.48)]
        a = lambda p, o, n, m: tuple(n + (V(*p) - o) * m); k['limb'] = k.get('limb', 1.) * st(1.08, 1.04, 1); s.body(S=S2, L=L2, H=H * st(1.16, 1.06, 1), neck=[a(p, N0, n1, g) for p in neck], head=a(head, N0, n1, g), tail=[a(p, T0, t1, q) for p in tail], tr=tr, nr=nr, **k); s.nline = catmull([s.nk[0] - V(0, .08, .12)] + s.nk + [s.hc], 60); s.bline = catmull([s.nk[0], V(0, S2 * .95, L2 * .3), V(0, S2 * .95, -L2 * .6), s.tail[0]], 40); return s
    def sprawl(s, S=.40, L=.62, H=.52, wide=1., deep=1., limb=1., paw=1.2, toes=4, neck=None, head=None, tail=None, tr=(.15, .12, .09, .06, .035, .012), nr=(.15, .13), out=.20):
        """Low body with the legs out to the side: lizard, crocodile, salamander, turtle, toad."""
        g = st(.72, .87, 1); L *= g; S *= st(.86, .94, 1); H *= st(1.10, 1.04, 1); B = s.b.bone; s.S, s.L, s.H = S, L, H; B('root', None, [0, 0, 0]); B('hips', 'root', [0, S, -L]); B('spine', 'hips', [0, S, 0]); B('chest', 'spine', [0, S, L * .7]); N = [V(*p) for p in (neck or [(0, S * 1.02, L + .06), (0, S * 1.12, L + .20)])]; s.nk = N; s.nb = N[0]; s.hc = V(*head) if head else N[-1] + V(0, .05, .13); B('neck', 'chest', N[0]); B('head', 'neck', s.hc + V(0, -.05, -.16) * H); B('jaw', 'head', s.hc + V(0, -.10, .02) * H)
        s.b.slab('chest', V(0, S, L * .9), V(0, S, L * .1), .17 * wide, .20 * wide, V(0, 1, 0), .78 * deep, .10); s.b.slab('spine', V(0, S, L * .1), V(0, S, -L * .5), .20 * wide, .18 * wide, V(0, 1, 0), .76 * deep, .10); s.b.slab('hips', V(0, S, -L * .5), V(0, S, -L * 1.05), .18 * wide, .14 * wide, V(0, 1, 0), .80 * deep, .10); s.b.chain(['chest', 'neck'], [V(0, S, L * .8)] + N, (.15,) + tuple(nr)[:len(N)] if len(nr) >= len(N) else (.15,) + tuple(nr) * len(N), .09)
        T = [V(*p) for p in (tail or [(0, S, -L - .10), (0, S * .80, -L - .42), (0, S * .52, -L - .80), (0, S * .34, -L - 1.18), (0, S * .30, -L - 1.54), (0, S * .42, -L - 1.84)])]; s.tail = T; p_ = 'hips'
        for i in range(5): p_ = B(f'tail{i}', p_, T[i])
        s.b.chain([f'tail{i}' for i in range(5)], T, tr, .06); w = .17 * wide; r = .062 * limb; o = out * limb
        for n, z, q in (('f', L * .72, 1), ('b', -L * .86, -1)): j = s.limb(n, 'chest' if n == 'f' else 'hips', [(w * .62, S * .98, z), (w + o, S * 1.02, z - .05 * q), (w + o * 1.18, .095, z + .11 * q)], [r * 1.25, r, r * .78], 'paw', paw, toes, (1.1, 1.)); setattr(s, n + 'leg', j)
        s.nline = catmull([V(0, S, L * .7)] + N + [s.hc], 40); s.bline = catmull([N[0], V(0, S, 0), T[0]], 40); return s
    def upright(s, ht=1.8, W=1., chest=1., belly=1., hunch=.0, H=.62, legl=1., legr=1., arml=1., armr=1., stance=1., digi=False, foot='paw', paw=1.5, toes=4, hand='hand', fist=1.4, fingers=4, tail=None, tr=(.10, .085, .07, .05, .03, .012), head=None, neck=.13, armout=.34, armz=.10):
        """Stands on two legs: ape, kangaroo, penguin, meerkat, giant, raptor (hunch .4 and more leans forward). ht: height to the top of the head."""
        ll = legl * st(.70, .86, 1); H *= st(1.24, 1.08, 1); ht *= st(.80, .90, 1); hy = ht * .44 * ll; cy = hy + ht * .285; hz = hunch * ht; B = s.b.bone; s.S, s.L, s.H = cy, .3, H; W0 = W
        c = V(0, cy, hz * .55); nk = V(0, cy + ht * .12, hz * .82 + .02); s.hc = V(*head) if head else V(0, cy + ht * .12 + .20 * H + neck, hz + .06 + .10 * H); B('root', None, [0, 0, 0]); B('hips', 'root', [0, hy, 0]); B('spine', 'hips', [0, hy + ht * .10, hz * .15]); B('chest', 'spine', [0, hy + ht * .19, hz * .35]); B('neck', 'chest', nk); B('head', 'neck', s.hc + V(0, -.12, -.10) * H); B('jaw', 'head', s.hc + V(0, -.12, .02) * H); s.nk = [nk, s.hc]; s.nb = nk
        s.b.ell('hips', [0, hy + .02, 0], [.165 * W, .15, .145 * W], .08); s.b.ell('spine', [0, hy + ht * .12, hz * .2 + .015], [.170 * W * belly, ht * .125, .155 * W * belly], .10); s.b.ell('chest', c, [.215 * W * chest, ht * .125, .170 * W * chest], .10, rot(np.degrees(hunch) * .8)); s.b.cap('neck', c + V(0, ht * .06, .01), s.hc + V(0, -.10, -.05) * H, .13 * W * chest, .15 * H + .02, .09)
        x = .105 * W * stance; r = .085 * legr
        P = [(x * .9, hy, 0), (x * 1.25, hy * .56, .12), (x * 1.2, hy * .30, -.13), (x * 1.2, .09, .03)] if digi else [(x * .9, hy, 0), (x * 1.18, hy * .52, .05), (x * 1.22, .10, -.01)]; s.bleg = s.limb('b', 'hips', P, [r * 1.25, r * .82, r * .52, r * .46] if digi else [r * 1.25, r * .92, r * .70], foot, paw, toes, (1.25, 1.12)); a = ht * .19 * arml; sh = V(.20 * W * chest, cy + ht * .055, c[2])
        if hand or armr: e = sh + V(armout * a * 1.6 + .03, -a * .92, -.02); w = e + V(armout * a * .45, -a * .88, armz * 1.6); q = .062 * armr; s.arm = s.limb('f', 'chest', [sh, e, w], [q * 1.22, q * .92, q * .78], hand if hand in ('hand', 'paw') else None, fist, fingers, (1.2, 1.2)); s.b.ell('faR', sh + V(.01, -.01, 0), V(1.30, 1.20, 1.25) * q, .05)
        T = [V(*p) for p in tail] if tail else None
        if T:
            s.tail = T; p_ = 'hips'
            for i in range(5): p_ = B(f'tail{i}', p_, T[min(i, len(T) - 2)])
            s.b.chain([f'tail{min(4, i)}' for i in range(len(T) - 1)], T, tr[:len(T)], .07)
        s.nline = catmull([c, nk, s.hc], 40); s.bline = catmull([nk, c + V(0, 0, -.1), V(0, hy, -.06)], 40); s.cy, s.hy, s.sh = cy, hy, sh; return s
    def bird(s, ht=1.1, body=(.20, .24, .36), pitch=28, neck=None, head=None, H=.50, legs=1., legr=1., foot=1.3, stance=1., nr=(.13, .09, .08), knee=.10, tail=None):
        """Standing bird. ht: height of the back. body: half width, height, length. pitch: how upright (degrees). neck: points; legs: 0 hides them (use K.lift for a flying bird)."""
        ht *= st(.80, .90, 1); body = V(*body) * st(.86, .93, 1); H *= st(1.24, 1.10, 1); B = s.b.bone; s.H, s.S, s.L = H, ht, body[2]; c = V(0, ht, 0); R = rot(-pitch); fw = R @ V(0, 0, 1); up = R @ V(0, 1, 0); s.bc, s.bf, s.bu, s.br = c, fw, up, body; n0 = c + fw * body[2] * .62 + up * body[1] * .30
        N = [V(*p) for p in (neck or [n0 + V(0, .12, .06), n0 + V(0, .24, .09)])]; N = [n0 + (p - n0) * st(.55, .8, 1) for p in N]; s.hc = n0 + (V(*head) - n0) * st(.60, .82, 1) if head is not None else N[-1] + V(0, .07, .06); B('root', None, [0, 0, 0]); B('hips', 'root', c - fw * body[2] * .4); B('spine', 'hips', c); B('chest', 'spine', c + fw * body[2] * .35); B('neck', 'chest', n0); B('head', 'neck', s.hc + V(0, -.10, -.08) * H); B('jaw', 'head', s.hc + V(0, -.07, .05) * H); s.nk = [n0] + N; s.nb = n0
        s.b.ell('spine', c, body, .08, R); s.b.ell('chest', c + fw * body[2] * .34 - up * body[1] * .10, body * V(.92, .94, .62), .08, R); s.b.cap('hips', c - fw * body[2] * .5, c - fw * body[2] * 1.12 + up * .02, body[0] * .66, body[0] * .22, .10); s.b.chain('neck', [n0 - fw * .06] + N, nr, .10); s.b.cap('neck', N[-1], s.hc, nr[-1], .12 * H + .02, .06); T = c - fw * body[2] * 1.10; s.tail = [T, T - fw * .3]; B('tail0', 'hips', T)
        if legs: x = body[0] * .52 * stance; hip = c - fw * body[2] * .10 - up * body[1] * .55; k = V(x * 1.10, hip[1] * .60, hip[2] + knee); a = V(x * 1.05, hip[1] * .42, hip[2] - .08 * legs); s.bleg = s.limb('b', 'hips', [(x, hip[1] + .06, hip[2]), k, a, (x * 1.05, .06, hip[2] + .05)], [.085 * legr, .048 * legr, .026 * legr, .024 * legr], 'talon', foot, 3, (1.3, 1.1))
        s.nline = catmull([n0 - fw * .08] + N + [s.hc], 40); s.bline = catmull([n0, c + up * body[1] * .3, T], 40); return s
    def serpent(s, path, rad, H=.5, head=None, bones=16, flat=1., k=.05):
        """Snake, eel, worm, eastern dragon. path runs from the TAIL to the head on the middle line (x = 0), mostly straight; coil it with K.coil(...) in the pose. Bones s0..sN then head."""
        s.H = H * st(1.25, 1.10, 1); s.b.bone('root', None, [0, 0, 0]); P = catmull([V(*p) for p in path], bones * 3); m = st(.62, .82, 1); P = P[-1] + (P - P[-1]) * m; R = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(rad)), rad); s.sb = [f's{i}' for i in range(bones)]
        for i in range(bones): j = min(len(P) - 1, (bones - 1 - i) * 3 + 2); s.b.bone(f's{i}', 'root' if i == 0 else f's{i-1}', P[-1] if False else P[len(P) - 1 - min(len(P) - 1, (bones - i) * 3 - 1)] if False else P[min(len(P) - 1, i * 3)])
        for i in range(len(P) - 1):
            T = unit(P[i + 1] - P[i]); q = f's{min(bones - 1, i // 3)}'; u = V(0, 1, 0) if abs(T[1]) < .9 else V(0, 0, -1); s.b.slab(q, P[i], P[i + 1], R[i], R[i + 1], unit(u - T * np.dot(u, T)), flat, k) if abs(flat - 1) > .02 else s.b.cap(q, P[i], P[i + 1], R[i], R[i + 1], k)
        s.hc = V(*head) if head else P[-1] + V(0, .04, .10); s.b.bone('head', f's{bones-1}', s.hc + V(0, -.04, -.14) * s.H); s.b.bone('jaw', 'head', s.hc + V(0, -.08, .02) * s.H); s.nline = P[-14:]; s.bline = P; s.tail = [P[0]] * 2; s.nk = [P[-1]]; s.nb = P[-1]; s.path, s.prad, s.S, s.L = P, R, P[:, 1].max(), 1.; s.b.cap(f's{bones-1}', P[-1], s.hc, R[-1], .13 * s.H, .06); return s
    def coil(s, a, b, turn, pitch=0., roll=0.):
        """Bend bones s<a>..s<b> by `turn` radians in all (left positive) and `pitch` (nose down positive)."""
        n = b - a + 1
        for i in range(a, b + 1): o = s.pose.get(f's{i}', [0, 0, 0]); s.pose[f's{i}'] = [o[0] + pitch / n, o[1] + turn / n, o[2] + roll / n]
    def swimmer(s, st_, H=.5, head=None, bones=6, k=.10):
        """Fish, whale, shark, seal. st_: stations from nose to tail (z, y, half width, half height). Bones body0 (front) .. bodyN, head and jaw. Fins: K.finsheet or K.fin."""
        m = st(.72, .87, 1); Q = np.array(st_, float); Q[:, 0] *= m; Q[:, 2:] *= st(1.06, 1.03, 1); Z = catmull(np.c_[np.zeros(len(Q)), Q[:, 1], Q[:, 0]], 22); w = np.interp(np.linspace(0, 1, 22), np.linspace(0, 1, len(Q)), Q[:, 2]); g = np.interp(np.linspace(0, 1, 22), np.linspace(0, 1, len(Q)), Q[:, 3]); s.H = H * st(1.12, 1.05, 1); s.b.bone('root', None, [0, 0, 0]); s.sb = [f'body{i}' for i in range(bones)]
        mid = 1 if bones > 2 else 0; at = [Z[min(21, int((i + .6) / bones * 21))] for i in range(bones)]; order = [f'body{i}' for i in range(bones)]
        s.b.bone(order[mid], 'root', at[mid]); s.b.bone(order[0], order[mid], at[mid]) if mid else None
        for i in range(mid + 1, bones): s.b.bone(order[i], order[i - 1], at[i])
        for i in range(21):
            T = unit(Z[i + 1] - Z[i]); u = unit(V(0, 1, 0) - T * T[1]); s.b.slab(order[min(bones - 1, int((i + .5) / 21 * bones))], Z[i], Z[i + 1], w[i], w[i + 1], u, float(g[i] + g[i + 1]) / float(w[i] + w[i + 1]), k)
        s.hc = V(*head) if head else Z[0] + V(0, 0, -.25 * s.H); s.hc[2] *= m if head else 1; s.b.bone('head', order[0], s.hc + V(0, 0, -.2) * s.H); s.b.bone('jaw', 'head', s.hc + V(0, -.08, 0) * s.H); s.bline = Z; s.nline = Z[:8]; s.tail = [Z[-1]] * 2; s.nk = [Z[0]]; s.nb = Z[4]; s.L, s.S = 1., Z[:, 1].max(); s.sw, s.shh = w, g; return s
    def bug(s, head, thorax, abdomen, legs, legr=(.030, .024, .018, .008), H=.40, k=.03, neck=.03):
        """Insect, crab, spider, scorpion. head / thorax: (centre, radii[, pitch]); abdomen: list of the same, front to back; legs: list of point lists on the right side (hip, knee, ankle, tip)."""
        s.H = H * st(1.25, 1.1, 1); B = s.b.bone; g = st(.74, .87, 1); B('root', None, [0, 0, 0]); E = lambda b, q, k_: s.b.ell(b, q[0], q[1], k_, rot(q[2]) if len(q) > 2 else None); s.tc = V(*thorax[0]); B('chest', 'root', thorax[0]); E('chest', thorax, .05); s.hc = V(*head[0]); B('head', 'chest', lerp(V(*thorax[0]), s.hc, .6)); E('head', head, .03); B('jaw', 'head', s.hc); s.b.cap('chest', s.tc, s.hc, neck, neck, .05); p = 'chest'
        for i, q in enumerate(abdomen): B(f'tail{i}', p, lerp(V(*(abdomen[i - 1][0] if i else thorax[0])), V(*q[0]), .5)); p = f'tail{i}'; E(p, q, .018 if i else .03)
        for i, l in enumerate(legs):
            P = [V(*q) for q in l]; P = [P[0]] + [P[0] + (q - P[0]) * V(g, 1, g) for q in P[1:]]; s.limb(f'l{i}', 'chest', P, legr[:len(P)], None, bulge=(1.1, 1.25), k=k)
        s.tail = [V(*q[0]) for q in abdomen] if len(abdomen) > 1 else [V(*abdomen[0][0])] * 2; s.nline = catmull([s.tc, s.hc], 20); s.bline = catmull([s.hc, s.tc] + [V(*q[0]) for q in abdomen], 40); s.nk = [s.hc]; s.S, s.L = s.tc[1], .4; s.nz = .3; return s
    # ------------------------------------------------------------ heads (units of H, origin mid skull)
    def mouth(s, y=-.10, z0=.12, z1=.45, open_=.0080, half=.22, ang=3., bow=0.):
        """Real lip line so the jaw can open (pose 'jaw': [.3, 0, 0])."""
        fr = field(s.b.arrays(), s.h(0, y, max(z0, .02)) + V(0, 0, 1) * np.linspace(0, 1.2, 241)[:, None] * s.H); z1 = max(z1, max(z0, .02) + np.argmax(fr > 0) / 240 * 1.2 + .035); zc, l = (z0 + z1) / 2, (z1 - z0) / 2; by = lambda x: -bow * (x / half) ** 2
        if bow:
            for i in range(5): x = (i + .3) / 5 * half; s.b.cut('jaw', s.h(x, y + by(x), zc), np.array([half / 5 * 1.25, open_, l]) * s.H, .010 * s.H, rot(ang, 0, np.degrees(np.arctan(-2 * bow * x / half ** 2))))
        else: s.b.cut('jaw', s.h(0, y, zc), np.array([half, open_, l]) * s.H, .010 * s.H, rot(ang))
        s.my = lambda P: s.hc[1] + (y + by(np.abs(P[:, 0]) / s.H)) * s.H - np.tan(np.radians(ang)) * (P[:, 2] - s.hc[2] - zc * s.H); s.mz = (z0, z1)
    def teeth(s, pal, n=8, L_=.050, r=.014, upper=True, a0=8, a1=100, canine=1, big=1.9, zc=None, gap=.0):
        """A row of pointed teeth set into the lip line, from the front (a0 degrees) round to the side (a1). Number `canine` is `big` times longer (None: all equal). Call after freeze."""
        zc = s.hc[2] + s.H * (lerp(s.mz[0], s.mz[1], .42) if zc is None else zc); sg = 1 if upper else -1
        for i, a in enumerate(np.radians(np.linspace(a0, a1, n))):
            d = V(np.sin(a), 0, np.cos(a)); o = V(0, 0, zc); y = s.my(o[None])[0]
            for _ in range(3): p, nn = s.hit(V(0, y + sg * (.022 + gap) * s.H, zc), d, .9 * s.H + .2); y = s.my(p[None])[0]
            k = (big if i == canine else 1.) * (1 - .30 * i / n); l = L_ * s.H * k; q = r * s.H * k ** .6; nn = unit(nn * V(1, 0, 1)); b = p - nn * q * .75; b[1] = y + sg * .30 * l
            s.hard2([b, b - V(0, sg * l * .70, 0) + nn * q * .30, b - V(0, sg * l * 1.30, 0) - nn * q * .10], [q, q * .84, q * .05], pal, 'head' if upper else 'jaw', n=10, seg=9)
    def long(s, ml=1., mw=1., deep=1., brow=1., nose=1., cheek=1.):
        """Horse, deer, camel, giraffe, sheep, tapir."""
        z = .22 + .44 * ml; s.nz = z; c, e = s._c, s._e; e('head', (0, .03, -.03), (.165, .165, .215), .06); e('head', (.095, -.055, .03), (.070 * cheek, .135, .150), .07); c('head', (0, .040, .12), (0, -.070, z - .06), .108 * mw, .068 * mw, .08); e('head', (0, -.085, z - .035), (.078 * mw * nose, .060 * nose, .070), .05); c('head', (.035, .085, .20), (.140, .095, .06), .026 * brow, .032 * brow, .045); c('jaw', (0, -.125 * deep, .02), (0, -.140, z - .10), .080 * deep, .042 * mw, .06); e('jaw', (0, -.145, z - .075), (.048 * mw, .036, .060), .03)
        s.b.cut('head', s.h(.046 * mw * nose, -.066, z + .018), np.array([.016, .020, .026]) * s.H, .012 * s.H, rot(0, 24, 20)); s.mouth(-.118, z - .26, z + .06, .0065, .2, 7.); s.nos = [(.048 * mw * nose, -.066, z + .012)]; return s
    def bear(s, ml=1., mw=1., cheek=1., brow=1.):
        """Bear, panda, badger, koala, capybara (mw 1.3), elephant seal: broad skull, block muzzle."""
        z = .20 + .24 * ml; s.nz = z; c, e = s._c, s._e; e('head', (0, .02, -.03), (.235, .205, .240), .06); e('head', (.150, -.050, .04), (.110 * cheek, .135, .150), .08); c('head', (0, -.005, .15), (0, -.045, z - .04), .110 * mw, .080 * mw, .07); c('head', (.040, .095, .205), (.175, .120, .085), .030 * brow, .034 * brow, .05); e('head', (0, .000, z + .010), (.052 * mw, .034, .034), .012); e('jaw', (0, -.150, .10), (.115, .062, .150), .06); e('jaw', (0, -.142, z - .07), (.066 * mw, .040, .070), .04); s.mouth(-.112, z - .20, z + .06, .0075); s.nos = [(0, .000, z + .02)]; return s
    def rodent(s, ml=1., cheek=1., mw=1., teeth=False):
        """Squirrel, rat, jerboa, rabbit, dormouse, beaver, hedgehog (ml 1.4)."""
        z = .20 + .22 * ml; s.nz = z; c, e = s._c, s._e; e('head', (0, .025, -.02), (.190, .185, .225), .06); e('head', (.125, -.060, .085), (.100 * cheek, .105, .125), .07); c('head', (0, .015, .14), (0, -.030, z - .02), .095 * mw, .042 * mw, .07); e('head', (.034, -.060, z - .055), (.046 * mw, .040, .060), .03); e('head', (0, -.014, z + .014), (.022, .018, .018), .008); e('jaw', (0, -.120, .12), (.080, .048, .125), .05); s.mouth(-.096, z - .16, z + .05, .0060, .14); s.nos = [(0, -.014, z + .014)]
        if teeth: s.hard2([s.h(.014, -.070, z - .010), s.h(.014, -.110, z + .002), s.h(.014, -.150, z - .006)], np.array([.015, .016, .012]) * s.H, teeth, 'head', n=8, seg=8)
        return s
    def primate(s, brow=1., muz=1., cheek=1., crest=.0, nose=1., bow=.045):
        """Ape, monkey, sloth, loris, tarsier: flat face, strong brow, short broad muzzle."""
        c, e = s._c, s._e; s.nz = .26; e('head', (0, .05, -.03), (.195, .200, .220), .06); e('head', (.110, -.060, .06), (.090 * cheek, .115, .125), .07); e('head', (0, -.085, .150), (.125 * muz, .085 * muz, .115 * muz), .05); c('head', (.0, .062, .215), (.150, .078, .140), .036 * brow, .044 * brow, .035); e('head', (0, .000, .215), (.030, .060, .040), .03); e('head', (.032 * nose, -.040, .245), (.036 * nose, .026 * nose, .026), .014); e('head', (0, -.034, .258), (.022 * nose, .024 * nose, .022), .014); e('jaw', (0, -.170, .10), (.105 * muz, .055, .125), .05); s.b.cut('head', s.h(.030 * nose, -.046, .272), np.array([.014, .010, .016]) * s.H, .008 * s.H, rot(0, 0, 18))
        if crest: e('head', (0, .22, -.05), (.10, .10 * crest, .19), .08)
        s.mouth(-.128, .04, .32, .0065, .17 * muz, 0., bow); s.nos = []; return s
    def reptile(s, ml=1., mw=1., flat=1., brow=1., hook=0., snout=1.):
        """Lizard, crocodile (ml 2.2), snake (ml .8 flat .8), dinosaur (hook .03), turtle (ml .5 hook .05)."""
        z = .18 + .34 * ml; s.nz = z; c, e = s._c, s._e; e('head', (0, .01, -.03), (.165 * mw, .135 * flat, .215), .06); e('head', (.105 * mw, -.050, .0), (.070, .085 * flat, .130), .06); s.b.slab('head', s.h(0, .015, .08), s.h(0, -.030, z - .03), .115 * mw * s.H, .060 * mw * snout * s.H, V(0, 1, .1), .66 * flat, .07 * s.H); e('head', (0, -.022, z - .02), (.055 * mw * snout, .040 * flat + .008, .045), .04); c('head', (.050 * mw, .065, .20), (.120 * mw, .085, .04), .026 * brow, .032 * brow, .04); s.b.slab('jaw', s.h(0, -.105, .02), s.h(0, -.095, z - .05), .110 * mw * s.H, .052 * mw * snout * s.H, V(0, 1, 0), .42, .05 * s.H)
        if hook: e('head', (0, -.060, z + .005), (.026 * mw, .040 + hook, .024), .02)
        s.mouth(-.078, .06, z + .04, .0070, .25, 1.); s.b.cut('head', s.h(.026 * mw * snout, .004, z + .012), np.array([.010, .008, .014]) * s.H, .008 * s.H); s.nos = []; return s
    def beak(s, top, r=(.150, .150, .175), width=.055, low=None, pal='beak', open_=.0, ridge=1., lowr=.75):
        """Bird head. top: beak ridge points (y, z) from the forehead to the tip, in head units; width: half width at the base; palette pal."""
        s._e('head', (0, .01, -.01), r, .05); s.nz = top[-1][1]; T = [s.h(0, *q) for q in top]; n = len(T); q_ = np.linspace(0, 1, n); W = width * s.H * (1 - q_ ** 1.6 * .97); v = sweep([T[0] - V(0, .02, .05) * s.H] + T, np.r_[W[0], W], n=26, seg=16, up=(0, 1, 0)); y0 = T[0][1]
        s.parts.append(((v[0], v[1], np.c_[v[2] + 2 * s.T(pal), np.zeros(len(v[2]))]), 8, 'head', False)); low = low or [(top[0][0] - width * 1.1, top[0][1] - .02), ((top[0][0] + top[-1][0]) / 2 - width * 1.15, lerp(top[0][1], top[-1][1], .5)), (top[-1][0] - width * .15 + (.02 if top[-1][0] < top[0][0] - .05 else 0), lerp(top[0][1], top[-1][1], .86))]
        T = [s.h(0, *q) for q in low]; v = sweep([T[0] - V(0, 0, .05) * s.H] + T, np.array([1., 1., .62, .04]) * width * lowr * s.H, n=22, seg=14, up=(0, 1, 0)); s.parts.append(((v[0], v[1], np.c_[v[2] + 2 * s.T(pal), np.zeros(len(v[2]))]), 8, 'jaw', False)); s.nos = []; return s
    def fish(s, y=-.06, z0=-.05, z1=.32, up=0., open_=.008):
        """Only cuts the mouth into the nose of a swimmer. up: corner of the mouth higher (smile) in degrees."""
        s.nz = z1; f = s.b.arrays(); zc = lerp(z0, z1, .45); lo = field(f, s.h(0, y, zc) - V(0, 1, 0) * np.linspace(0, .6, 121)[:, None] * s.H); dp = max(.06, np.argmax(lo > 0) / 121 * .6); si = field(f, s.h(0, y - .04, zc) + V(1, 0, 0) * np.linspace(0, .6, 121)[:, None] * s.H); w = max(.06, np.argmax(si > 0) / 121 * .6); s._e('jaw', (0, y - .02, lerp(z0, z1, .46)), (w * .97, dp * .95, (z1 - z0) * .56), .05); s.mouth(y, z0, z1, open_, .5, -up); s.nos = []; return s
    def dragon(s, ml=1., mw=1., brow=1.):
        """Wedge head with hard planes, hollow cheeks, hooked lip. Add horns, brow blades and spikes yourself."""
        z = .20 + .40 * ml; s.nz = z; c, e = s._c, s._e; e('head', (0, .015, -.03), (.158, .145, .225), .06); e('head', (0, .070, .14), (.098, .066, .170), .07); c('head', (0, .040, .16), (0, -.022, z - .04), .076 * mw, .030 * mw, .08); e('head', (.030, -.050, z * .65), (.040 * mw, .036, .195 * ml), .035); e('head', (.022, -.008, z - .035), (.018, .018, .040), .018); e('head', (0, -.055, z - .02), (.026, .030, .026), .02); c('head', (.092, -.062, .230), (.150, -.040, .020), .020, .038, .04); e('head', (.108, -.085, .010), (.058, .080, .120), .05)
        c('head', (.030, .080, .30), (.160, .140, .080), .020 * brow, .028 * brow, .03); e('jaw', (0, -.130, .120), (.084, .048, .160), .05); c('jaw', (0, -.128, .16), (0, -.112, z - .085), .050 * mw, .032 * mw, .04); s.mouth(-.092, z * .34, z + .07, .0085); s.b.cut('head', s.h(.030, .008, z - .01), np.array([.012, .010, .024]) * s.H, .008 * s.H, rot(0, -28)); s.nos = []; return s
    def trunk(s, pts, rad, nb=5):
        """Elephant or tapir trunk on the head: points in head units, bones trunk0.."""
        s.spine([f'trunk{i}' for i in range(nb)], 'head', [s.h(*p) for p in pts], np.array(rad) * s.H, .05); return s
    def look(s, kind='fierce', at=(.118, .036, .225), look=(.60, .06, .80), size=.09, top='#0b6f86', low='#5ffff0', tilt=8, lid=.014, pupil='#0d0608', lash='#0c0608', slit=.22, tall=.80, iris=(.10, .02, .62), glow=.8, white=None):
        """Drawn eyes. kind: fierce noble sly calm wild big bead. top / low: iris colours. slit .1-.3 cat pupil, .5+ round. Baby stages get bigger, rounder eyes."""
        k = kind; sh = np.array(EYES[k], float)
        if STAGE < 3 and k not in ('bead', 'big'): sh = lerp(sh, np.array(EYES['big'], float), st(.62, .25, 0)); size *= st(1.22, 1.08, 1)
        s.decal(at, look, size, [tuple(q) for q in sh], tilt * st(.4, .8, 1), lid, dict(top=top, low=low, pupil=pupil, lash=lash, slit=slit, tall=tall, iris=iris, glow=glow, white=white))
    # ------------------------------------------------------------ added parts. Every one takes a palette name
    def hard2(s, pts, rad, pal, bone, mirror=True, flat=1., grow=False, **k):
        P = [np.asarray(p, float) for p in pts]; o = s.orn if grow else 1.; P = [P[0] + (p - P[0]) * o for p in P]; k.setdefault('n', 26); k.setdefault('seg', 12); k['up'] = s._up(P, k.get('up')); v, f, q = sweep(P, np.asarray(rad, float) * (o ** .5), **k); v = v if flat == 1 else flatten((v, f, q), flat)[0]; s.parts.append(((v, f, np.c_[q + 2 * s.T(pal), np.zeros(len(q))]), 8, bone, mirror))
    def _up(s, P, up=None):
        T = unit3(np.gradient(catmull(P, 24), axis=0)); ok = lambda a: np.abs(T @ unit(V(*a))).max()
        if up is not None and ok(up) < .93: return up
        return min([(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, .3, .2), (.2, .3, 1), (.2, 1, .4)], key=ok)
    def horn(s, pts, rad, pal, bone='head', mirror=True, ridge=.03, rn=14, head=True, **k):
        """Horn, tusk or antler. pts and rad in head units when head=True, else metres. Grows with the stage."""
        k.setdefault('n', 56); k.setdefault('seg', 14); s.hard2([s.h(*p) if head else V(*p) for p in pts], np.array(rad) * (s.H if head else 1.), pal, bone, mirror, grow=True, ridge=ridge, rn=rn, up=k.pop('up', (1, 0, 0)), **k)
    def spike(s, p, d, L_, r, pal, bone, bend=(0, 0, 0), mirror=True, **k): d = unit(V(*d)); p = np.asarray(p, float); s.hard2([p - d * L_ * .12, p + d * L_ * .40 + V(*bend) * L_ * .25, p + d * L_ * .75 + V(*bend) * L_ * .7, p + d * L_ + V(*bend) * L_ * 1.2], [r, r * .86, r * .45, r * .03], pal, bone, mirror, grow=True, n=k.pop('n', 16), seg=k.pop('seg', 11), up=k.pop('up', (1, 0, 0) if abs(d[0]) < .8 else (0, 1, 0)), **k)
    def crystal(s, p, d, L_, r, pal, bone, mirror=True, sides=6, twist=0.):
        """Cut crystal with flat faces and a sharp point."""
        d = unit(V(*d)); p = np.asarray(p, float); L_ *= s.orn; r *= s.orn ** .5; R = align(d); a = np.arange(sides) / sides * 6.283 + twist; j = s.r.uniform(.86, 1.12, sides); ring = lambda t, k: p + d * t * L_ + (R[:, :1] * np.cos(a) + R[:, 2:] * np.sin(a)).T * (r * k * j)[:, None]; A, B_, C = ring(-.15, .80), ring(.62, 1.), p + d * L_ * s.r.uniform(.96, 1.06) + R[:, 0] * r * s.r.uniform(-.3, .3); v, t, x = [], [], []
        for i in range(sides): q = (i + 1) % sides; v += [A[i], B_[i], A[q], A[q], B_[i], B_[q], B_[i], C, B_[q]]; t += [0, .62, 0, 0, .62, .62, .62, 1., .62]; x += [1., 1., 1., 1., 1., 1., 1., 1., 1.]
        v = np.array(v); f = np.arange(len(v)).reshape(-1, 3); n = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (n * (v[f].mean(1) - (p + d * L_ * .4))).sum(1) < 0; f[fl] = f[fl][:, ::-1]; s.parts.append(((v, f, np.c_[np.array(t) + 2 * s.T(pal), np.array(x) * .3]), 8, bone, mirror))
    SHAPES = dict(feather=([0, .10, .35, .70, .88, 1], [.30, .74, 1., .92, .60, .04]), leaf=([0, .15, .40, .70, 1], [.10, .66, 1., .62, .02]), petal=([0, .25, .62, .82, .93, 1], [.22, .60, 1., .92, .66, .06]), fan=([0, .4, .8, .95, 1], [.12, .52, 1., .96, .70]), blade=([0, .12, .5, 1], [.55, 1., .62, .01]), bolt=([0, .32, .34, .64, .66, 1], [.50, .72, .72, .55, .55, .01]), round=([0, .2, .5, .8, 1], [.3, .85, 1., .85, .25]))
    def leaf(s, p, d, n, L_, w, pal, bone, shape='leaf', bend=.12, side=0., fold=.18, mirror=True, grow=True, thick=.004, m=11, zig=0.):
        """Thin two-sided sheet: feather, leaf, petal, scale fan, lightning bolt. d: direction, n: which way its face looks, bend: tip bends towards n (negative away), side: sideways curve, fold: V-fold along the rib, zig: zigzag for bolts."""
        d = unit(V(*d)); n = np.asarray(n, float); n = unit(n - d * np.dot(n, d)); q = np.cross(d, n); o = s.orn if grow else 1.; L_ *= o; w *= o ** .7; tt, ww = s.SHAPES[shape]; m = max(m, 14) if shape in ('petal', 'round', 'fan') else m; t = np.linspace(0, 1, m) if shape != 'bolt' else np.array([0, .16, .32, .335, .5, .64, .655, .8, 1.]); m = len(t); W = (np.interp(t, tt, ww) if shape in ('bolt', 'blade') else PchipInterpolator(tt, ww)(t)) * w; C = np.asarray(p, float) + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]
        if shape == 'bolt' or zig: zz = zig or .35; C = C + q * (w * zz * np.interp(t, [0, .32, .335, .64, .655, 1.], [0, 1.6, -.9, 1.4, -.8, .2]))[:, None]
        T = unit3(np.gradient(C, axis=0)); X = np.linspace(-1, 1, 5); v, sv, xv = [], [], []
        for sgn in (1, -1):
            for x in X: v.append(C + q * (W * x)[:, None] + n * (fold * W * abs(x) - fold * W * .5 + sgn * thick * (1.05 - abs(x)))[:, None]); sv.append(t); xv.append(np.full(m, abs(x)))
        f = []
        for g in range(2):
            for i in range(4):
                for j in range(m - 1): a, b = (g * 5 + i) * m + j, (g * 5 + i + 1) * m + j; f += [[a, b, a + 1], [b, b + 1, a + 1]] if g == 0 else [[a, a + 1, b], [b, a + 1, b + 1]]
        v = np.concatenate(v); f = np.array(f); nn = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]); f = f if np.dot(nn, n) > 0 else f[:, ::-1]; s.parts.append(((v, f, np.c_[np.concatenate(sv) + 2 * s.T(pal), np.concatenate(xv)]), 8, bone, mirror))
    def ball(s, c, r, pal, bone, mirror=True, sq=(1, 1, 1), R=None):
        """Eyeball, pearl, berry, drum, lamp. s runs from bottom to top."""
        n, m = 13, 18; a, b = np.linspace(-np.pi / 2, np.pi / 2, n), np.arange(m) / m * 6.283; v = np.stack([np.outer(np.cos(a), np.cos(b)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(b))], 2).reshape(-1, 3) * V(*sq) * r; v = v if R is None else v @ np.asarray(R).T; f = [[i * m + j, (i + 1) * m + j, i * m + (j + 1) % m] for i in range(n - 1) for j in range(m)] + [[i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n - 1) for j in range(m)]; s.parts.append(((v + V(*c), np.array(f), np.c_[np.repeat(np.linspace(0, 1, n), m) + 2 * s.T(pal), np.zeros(n * m)]), 8, bone, mirror))
    def ringof(s, c, R_, r, pal, bone, axis=(0, 0, 1), a0=0., a1=360., mirror=False, thick=None, flat=1., n=72, wave=0., waves=0):
        """A ring or an arc (degrees, 0 = +x side, 90 = up) around `axis`. thick: list of thickness factors along it."""
        q = align(axis); u, w = q[:, 0], q[:, 2]; u, w = (V(1, 0, 0), unit(np.cross(q[:, 1], V(1, 0, 0)))) if abs(q[0, 1]) < .9 else (u, w); w = w if w[1] >= 0 else -w; a = np.radians(np.linspace(a0, a1, n)); rr = R_ * (1 + wave * np.sin(a * waves)); C = V(*c) + (u[None] * np.cos(a)[:, None] + w[None] * np.sin(a)[:, None]) * rr[:, None]; full = abs(a1 - a0) >= 359.9; T = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(thick)), thick) if thick else np.ones(n); m = 12; b = np.arange(m) / m * 6.283; ax = q[:, 1]; O = unit3(C - V(*c)); v = (C[:, None] + (O[:, None] * np.cos(b)[None, :, None] + ax[None, None] * np.sin(b)[None, :, None] * flat) * (T * r)[:, None, None]).reshape(-1, 3); f = []
        for i in range(n - 1):
            for j in range(m): k = (j + 1) % m; f += [[i * m + j, i * m + k, (i + 1) * m + j], [i * m + k, (i + 1) * m + k, (i + 1) * m + j]]
        f = np.array(f); t0 = v[f[0]]; f = f if np.dot(np.cross(t0[1] - t0[0], t0[2] - t0[0]), t0.mean(0) - C[0]) > 0 else f[:, ::-1]; s.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, n), m) + 2 * s.T(pal), np.tile(np.abs(np.sin(b)), n)]), 8, bone, mirror)); return C
    def flamelet(s, p, d, L_, w, pal, bone, curl=(0, .5, 0), mirror=True): s.flame(p, d, L_ * s.orn, w * s.orn ** .6, bone, curl, mirror); q = s.parts.pop(); (v, f, t) = q[0]; s.parts.append(((v, f, np.c_[t + 2 * s.T(pal), np.zeros(len(t))]), 8, bone, mirror))
    def blade(s, pts, rad, nrm, flat, bone, pal, n_=9, k0=.010, grow=True):
        """Sculpted spike, fin or plate that grows out of the body (part of the same solid)."""
        pts = [np.asarray(p, float) for p in pts]; o = s.orn if grow else 1.; pts = [pts[0] + (p - pts[0]) * o for p in pts]; C = catmull(pts, n_); R = np.interp(np.linspace(0, 1, n_), np.linspace(0, 1, len(rad)), rad) * o ** .5; nrm = unit(V(*nrm))
        for q in range(n_ - 1): T = unit(C[q + 1] - C[q]); s.b.slab(bone, C[q], C[q + 1], R[q], R[q + 1], unit(nrm - T * np.dot(nrm, T)), flat, k0 if q == 0 else .001, 1, 1)
        s.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, n_), R), unit(np.cross(C[-1] - C[0], nrm)), s.T(pal)))
    def tuft(s, p, d, n, L_, w, bone, pal, lift=.12, tip=.10, curl=0., flat=.40, sag=0.): o = s.orn ** .7; s.lock(np.asarray(p, float), V(*d), n, L_ * o, w * o ** .6, bone, lift, tip, sag, curl, flat, s.T(pal))
    def plateon(s, o, d, flow, L_, w, bone, pal, lift=.10, flat=.24, far=.7): p, n = s.hit(V(*o), V(*d), far); s.lock(p, V(*flow), n, L_ * s.orn ** .5, w * s.orn ** .3, bone, lift, .07, flat=flat, tint=s.T(pal)); return p, n
    def aim(s, C, t, a, far=.7):
        """Point on the skin around a line (K.nline neck, K.bline back, ...): t along it, angle a from the top (0) over the side (pi/2) to below (pi). Returns point, direction of the line, normal."""
        j = int(np.clip(t, 0, 1) * (len(C) - 1)); T = unit(C[min(len(C) - 1, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > .05 or (abs(u[1]) <= .05 and u[2] < 0) else -u; p, n = s.hit(C[j], u * np.cos(a) + V(np.sin(a), 0, 0), far)
        if abs(np.sin(a)) < .03: p[0] = 0; n = unit(n * V(0, 1, 1))
        return p, T, n
    def around(s, C, ts, angles, L_, w, bone, pal, back=True, lift=.12, tip=.10, flat=.40, jit=.10, out=(0, 0, 0), stag=True, sag=0.):
        """Rows of tufts, plates or feathers around a line. L_, w: number or f(t, a). bone: name or f(t)."""
        for i, t in enumerate(ts):
            for a in angles:
                q = a + (angles[1] - angles[0]) * .5 * (i % 2) if stag and len(angles) > 1 else a
                if q > np.pi + .01: continue
                p, T, n = s.aim(C, t, q); f = lambda z: z(t, q) if callable(z) else z; g = s.r.uniform(1 - jit, 1 + jit); s.tuft(p, (-T if back else T) + V(*out), n, f(L_) * g, f(w), bone(t) if callable(bone) else bone, pal(t, q) if callable(pal) else pal, lift, tip, s.r.uniform(-.4, .4) * (np.sin(q) > .3), flat, sag)
    # ------------------------------------------------------------ wings and fins
    def wing(s, A_, E_, W_, T_, pals=('prim', 'sec', 'cov'), prim=9, sec=8, Lp=.85, Ls=.55, w=.085, back=(0, -.35, -1), out=None, arm=.055, parent='chest', face=(0, .3, 1), cov=2, name='w', spread=1.):
        """Feathered wing, opened. A_ shoulder, E_ elbow, W_ wrist, T_ hand tip. Primaries fan from the hand, secondaries hang from the arm in direction `back`; `face`: which way the open wing looks. Palettes: long feathers, arm feathers, small covering feathers."""
        A_, E_, W_, T_ = [V(*q) for q in (A_, E_, W_, T_)]; o = st(.55, .8, 1); E_, W_, T_ = A_ + (E_ - A_) * o, A_ + (W_ - A_) * o, A_ + (T_ - A_) * o; a, b, c = name + 'a', name + 'b', name + 'c'; s.pair(a, parent, A_); s.pair(b, a, E_); s.pair(c, b, W_); n = unit(V(*face)); bk = unit(V(*back)); ot = unit(V(*out)) if out else unit(T_ - W_)
        for q, r0, r1, bn, k in ((A_, 1.5, 1.05, a, .06), (E_, 1.05, .8, b, .03), (W_, .8, .3, c, .02)): e = {a: E_, b: W_, c: T_}[bn]; s.b.slab(bn + 'R', q, e, arm * r0, arm * r1, n, .72, k)
        g = st(.62, .82, 1); np_, ns = int(prim * g + .5), int(sec * g + .5)
        for i in range(np_): t = i / max(1, np_ - 1); d = unit(bk * (1 - t) ** 1.0 * spread + ot * t ** .85 + (E_ - W_) * 0); s.leaf(lerp(W_, T_, t * .95) - n * .004 * i, d, n, Lp * (.80 + .20 * np.sin(np.pi * (.25 + .6 * t))) * (1. if grow_ok else 1.), w, pals[0], c + 'R', 'feather', .06, -.05, .12, thick=.0035, m=10)
        arm_ = lambda t: A_ + (E_ - A_) * min(1, t * 2) + (W_ - E_) * max(0, t * 2 - 1)
        for i in range(ns): t = (i + .3) / ns; bn = (a if t < .5 else b) + 'R'; s.leaf(arm_(t) + n * .004, unit(bk + ot * .16 * (t - .3)), n, Ls * (.82 + .30 * t), w * 1.05, pals[1], bn, 'feather', .05, -.03, .12, thick=.0035, m=9)
        for i in range(ns + np_):  # small feathers that hide the arm itself
            t = i / (ns + np_ - 1) * 1.3; p = arm_(t) if t < 1 else lerp(W_, T_, (t - 1) / .3 * .85); bn = (a if t < .5 else b if t < 1 else c) + 'R'; k_ = 1.25 - .6 * t
            for sg in (1, -1): s.leaf(p - bk * arm * 1.15 * k_ + n * sg * arm * .55 * k_, unit(bk + ot * .5), n * sg, Ls * .34, w * 1.0, pals[2], bn, 'feather', -.10, 0., -.12, thick=.003, m=7)
        for r in range(cov):
            for i in range(ns + np_ - 2):
                t = (i + .5 * (r % 2)) / (ns + np_ - 2); q = t * 1.35; p = arm_(q) if q < 1 else lerp(W_, T_, (q - 1) / .35 * .8); bn = (a if q < .5 else b if q < 1 else c) + 'R'; d = unit(bk + ot * (.16 * (q - .3) if q < 1 else 1.4 * (q - 1) / .35))
                for sg in (1, -1): s.leaf(p + n * sg * (.014 + .014 * (cov - r)), d, n * sg, (Ls * (.50 - .17 * r)), w * (.95 - .16 * r), pals[2], bn, 'feather', -.04, 0., -.10, thick=.003, m=7)
    def skinwing(s, A_, E_, W_, tips, pal, bonepal, root=None, r=(.075, .060, .045), parent='chest', sag=.05, scallop=.20, name='w', bow=(0, 0, -1), elbow=True):
        """Bat, dragon or pterosaur wing. tips: end points of the fingers, outermost first (a finger may be a list of points). root: points of the edge along the body, from the shoulder backwards."""
        A_, E_, W_ = V(*A_), V(*E_), V(*W_); o = st(.55, .8, 1); f_ = lambda p: A_ + (V(*p) - A_) * o; E_, W_ = f_(E_), f_(W_); a, b, c = name + 'a', name + 'b', name + 'c'; s.pair(a, parent, A_); s.pair(b, a, E_); s.pair(c, b, W_); s.b.cap(a + 'R', A_, lerp(A_, E_, .4), r[0] * 1.2, r[0], .06); s.hard2([lerp(A_, E_, .1), lerp(A_, E_, .55), E_], [r[0], r[0] * 1.05, r[1]], bonepal, a + 'R', up=(0, 0, 1)); s.hard2([E_, lerp(E_, W_, .45), W_], [r[1], r[1] * 1.05, r[2]], bonepal, b + 'R', up=(0, 0, 1)); F = []
        for q in tips: q = [f_(p) for p in (q if np.ndim(q[0]) else [q])]; m = lerp(W_, q[-1], .5) + unit(np.cross(q[-1] - W_, V(*bow))) * np.linalg.norm(q[-1] - W_) * .07 * (1 if (q[-1] - W_)[0] > 0 else -1); q = [W_, m] + q if len(q) == 1 else [W_] + q; F.append(q); s.hard2(q, [r[2], r[2] * .72, r[2] * .45, r[2] * .07], bonepal, c + 'R', up=(0, 0, 1), seg=10)
        rt = [f_(p) if i else A_ for i, p in enumerate(root)] if root else [A_, A_ + V(0, -.12, -.4), A_ + V(-.02, -.2, -.9)]; end = lerp(F[-1][-1], rt[-1], .52); mid = [E_, lerp(E_, end, .5), end]; s.sheet(F + ([mid] if elbow else []) + [rt], [c + 'R'] * len(F) + ([b + 'R'] if elbow else []) + [parent], sag, scallop, s.R(pal), 24, 8, bow, .985); s.fingers = F; return F
    def bugwing(s, root, outline, pal, bone, name='w', parent='chest', K_=5, sag=.02, mirror=True):
        """Insect, butterfly or petal wing: a flat fan from root to outline points (front edge first)."""
        if bone is None: s.pair(name + 'a', parent, root); bone = name + 'aR'
        R0 = V(*root); o = st(.5, .78, 1); P = [R0 + (V(*p) - R0) * o for p in outline]; P = catmull(P, max(len(P), 16)); s.sheet([[R0 + (P[0] - R0) * .02, lerp(R0, p, .5), p] for p in P], [bone] * len(P), sag, .0, s.R(pal), 20, 3, (0, 0, -1), 1.)
    def finsheet(s, base, tips, pal, bone, sag=.0, scallop=.12, K_=5, mid=None, grow=True):
        """Fin with rays: from points along its base to points along its outer edge (same number, or fewer: both are resampled). bone: name or list."""
        n = max(len(base), len(tips), 5); A = catmull([V(*p) for p in base], n); B = catmull([V(*p) for p in tips], n); o = s.orn ** .6 if grow else 1.; B = A + (B - A) * o; bn = [bone] * n if isinstance(bone, str) else [bone[min(len(bone) - 1, int(i / n * len(bone)))] for i in range(n)]; s.sheet([[A[i], lerp(A[i], B[i], .5) + (V(*mid) if mid is not None else 0), B[i]] for i in range(n)], bn, sag, scallop, s.R(pal), 16, K_, (0, 1, 0), 1.)
    def R(s, pal): s.sheetids.append(pal); return len(s.sheetids) - 1
    # ------------------------------------------------------------ the coat
    def coat(s, back, side, belly, tex='fur', size=.05, relief=1., under=None, bellyw=.5, marks=(), flow=None, nose=None, mouthc='#3a0f18', mouthglow=0., tone=.22, gap=.45, legs=None, rough=.66, sizef=None):
        """The body colour. back, side, belly: hex colours. tex: fur scales feather hide rock slick shell. size: size of one hair lock / scale in metres. marks: list from K.m_*(...), painted in order. under: f(P, N) -> 0..1 for the belly area (default: what faces down). legs: colour the legs fade into. nose: nose colour."""
        s.coatf = dict(back=back, side=side, belly=belly, tex=tex, size=size, relief=relief, under=under, bellyw=bellyw, marks=list(marks), flow=flow, nose=nose, mouthc=mouthc, mouthglow=mouthglow, tone=tone, gap=gap, legs=legs, rough=rough, sizef=sizef)
    def _skin(s, P, N):
        o = s.coatf; q = s.hp(P); A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; n = len(P); f = np.zeros(n)
        if s.locks: m = s.furmap(P); f = m['on']
        w1 = noise3(P, 2.4, 3) - .5; up = N[:, 1] + w1 * .5; c = mix(hexc(o['side']), hexc(o['back']), smooth(.05, .75, up)); un = o['under'](A_, N) if o['under'] else smooth(o['bellyw'] - .12, o['bellyw'] + .12, -N[:, 1]); c = mix(c, hexc(o['belly']), un)
        if o['legs']: c = mix(c, hexc(o['legs']), smooth(s.S * .52, s.S * .18, P[:, 1]))
        em = np.zeros((n, 3))
        for mk in o['marks']:
            a, col, g = mk(A_, N, q, P); a = np.clip(a, 0, 1); col = hexc(col) if isinstance(col, str) else col; c = mix(c, col, a); em = em * (1 - a)[:, None] + (col * np.ones((n, 1))) * (a * g)[:, None]
        t = o['tex']; k = o['size']; hm = np.zeros(n); sf = o['sizef'] or (lambda p: k * np.where(np.linalg.norm(p - s.hc, axis=1) < .55 * s.H, .55, 1.) * np.where(p[:, 1] < s.S * .35, .7, 1.)); fl = o['flow'] or (lambda p, n_: unit3(np.c_[p[:, 0] * .0, np.full(len(p), -.55), np.full(len(p), -1.)] + np.where((p[:, 1] < s.S * .6)[:, None], V(0, -1.6, .6), 0))); ng = np.clip(em.max(1) * 1.5, 0, 1)
        if t == 'fur': h, r, sh = fur(s, P, N, sf, fl, None, .060 * o['relief'], 5, 2.6); c = c * (1 + o['tone'] * 1.3 * (r - .5))[:, None] * (1 - o['gap'] * .62 * sh)[:, None]; hm += h
        elif t in ('scales', 'feather', 'shell'):
            h, r, e_ = plates(s, P, N, sf, lambda p, n_: np.ones(len(p)), fl, (.085 if t == 'scales' else .080) * o['relief'], 1.2 if t == 'scales' else 1.75 if t == 'feather' else 1., .12 if t == 'scales' else .22, 3); c = c * (1 + o['tone'] * 1.7 * (r - .5))[:, None] * (1 - o['gap'] * e_)[:, None]; hm += h
        elif t == 'hide': a = np.abs(noise3(P * V(1, 1.6, 1), 1.1 / k, 4) - .5) * 2; w = smooth(.16, .0, a); b = noise3(P, 4.5 / k, 2); c = c * (1 - o['gap'] * .8 * w + o['tone'] * .7 * (b - .5))[:, None]; hm += (-.0045 * w + .0022 * (b - .5)) * o['relief'] * (k / .05)
        elif t == 'rock': l, r, e_ = cracks(P, k * 3.2, 2, .4, .07); b = noise3(P, 2.6 / k, 4); c = c * (1 + o['tone'] * 1.6 * (r - .5) + .5 * (b - .5))[:, None] * (1 - o['gap'] * 1.3 * l)[:, None]; hm += (-.010 * l + .010 * smooth(0, .5, e_) + .012 * (b - .5)) * o['relief']
        else: b = noise3(P, 3.0 / k, 3); c = c * (1 + o['tone'] * .6 * (b - .5))[:, None]; hm += .0010 * (b - .5) * o['relief']
        ro = np.full(n, o['rough'] if t != 'slick' else .40)
        for e in s.dec: d = (A_ - e['o']); so = np.exp(-(np.linalg.norm(d, axis=1) / (e['z'] * 1.05)) ** 4); c = c * (1 - .55 * so)[:, None]
        if o['nose'] and getattr(s, 'nos', None):
            for p in s.nos: a = smooth(1.15, .95, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(*p)) / V(.056, .038, .042), axis=1)); c = mix(c, hexc(o['nose']), a); ro = lerp(ro, .34, a); hm = hm * (1 - a)
        if hasattr(s, 'my'): dy = (P[:, 1] - s.my(P)) / s.H; ins = smooth(.018, .011, np.abs(dy)) * smooth(.40, .72, np.abs(N[:, 1])) * (q[:, 2] > s.mz[0] + .01) * (q[:, 2] < s.mz[1]) if hasattr(s, 'mz') else 0 * dy; mc = hexc(o['mouthc']); c = mix(c, mc, ins); em = em * (1 - ins)[:, None] + mc[None] * (ins * o['mouthglow'])[:, None]; lip = smooth(.012, .004, np.abs(dy)) * (q[:, 2] > s.mz[0]) * (q[:, 2] < s.mz[1]) * (1 - ins) if hasattr(s, 'mz') else 0 * dy; c = c * (1 - .55 * lip)[:, None]
        if s.locks:
            names = list(s.pi); C2 = np.zeros((n, 3)); H2 = np.zeros(n); E2 = np.zeros((n, 3)); R2 = np.full(n, .6); on = f > .01
            for i in np.unique(m['tint'][on]).astype(int): z = on & (m['tint'] == i); C2[z], H2[z], R2[z], E2[z] = s._pal(s.pals[names[i]], m['t'][z], np.clip(np.abs(m['x'][z]), 0, 1), P[z], N[z], .05 * np.sin(m['id'][z] * 2.1))
            st_ = .5 + .5 * np.sin(m['x'] * 9 + m['id']); C2 = C2 * (1 - .10 * st_)[:, None] * (1 - .42 * m['crease'] * (E2.max(1) < .1))[:, None]; H2 = H2 + .0010 * st_; c = mix(c, C2, f); hm = lerp(hm, H2, f); em = em * (1 - f)[:, None] + E2 * f[:, None]; ro = lerp(ro, R2, f)
        return c, hm, ro, em
    def _hard(s, k, P, sv, N, ed):
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .5), np.zeros((n, 3)); names = list(s.pi)
        if k != 8: return c + .7, h, r, e
        i = np.clip(np.floor(sv / 2 + 1e-4), 0, len(names) - 1).astype(int); t = np.clip(sv - 2 * i, 0, 1); x = np.clip(s.sidev, 0, 1)
        for j in np.unique(i): z = i == j; c[z], h[z], r[z], e[z] = s._pal(s.pals[names[j]], t[z], x[z], P[z], N[z])
        return c, h, r, e
    def _sheet(s, r, u, t, n, P):
        N_ = len(P); c, h, ro, e = np.zeros((N_, 3)), np.zeros(N_), np.full(N_, .55), np.zeros((N_, 3)); rays = np.abs((u * n) % 1 - .5) * 2
        for j in np.unique(r): z = r == j; c[z], h[z], ro[z], e[z] = s._pal(s.pals[s.sheetids[int(j)]], t[z], 0 * t[z] + .5, P[z], np.tile(V(0, 0, 1), (z.sum(), 1))); y = smooth(.78, 1., rays[z]) * smooth(1., .7, t[z]); c[z] *= (1 - .30 * y)[:, None]; fn = getattr(s, 'sheetfn', {}).get(s.sheetids[int(j)]); c[z], e[z] = fn(P[z], u[z], t[z], c[z], e[z]) if fn else (c[z], e[z])
        return c, h, ro, e
    # marks: each returns f(A, N, q, P) -> (mask, colour, glow). A: point with x made positive, q: head coordinates
    def m_region(s, col, c, r, soft=.15, glow=0., R=None, jag=0.): c, r = V(*c), V(*r); return lambda A, N, q, P: (smooth(1 + soft, 1 - soft, np.linalg.norm(((A - c) if R is None else (A - c) @ R) / r, axis=1) + jag * (noise3(P, 9., 2) - .5)), col, glow)
    def m_head(s, col, c, r, soft=.12, glow=0.): c, r = V(*c), V(*r); return lambda A, N, q, P: (smooth(1 + soft, 1 - soft, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - c) / r, axis=1)), col, glow)
    def m_line(s, col, pts, w, glow=0., head=False, taper=True):
        C = catmull([V(*p) for p in pts], 400)
        def fn(A, N, q, P): X = np.c_[np.abs(q[:, 0]), q[:, 1:]] if head else A; d, j = cKDTree(C).query(X, workers=-1); t = j / 399.; k = w * (np.sin(np.pi * np.clip(t * .92 + .04, 0, 1)) ** .5 if taper else 1.); return smooth(1.08, .92, d / np.maximum(k, 1e-5)), col, glow
        return fn
    def m_stripes(s, col, freq=6., width=.35, axis=(0, 0, 1), warp=.6, where=None, glow=0., up=0.): return lambda A, N, q, P: ((lambda v: smooth(width + .06, width - .06, np.abs((v % 1) - .5) * 2 + up * smooth(.2, -.6, N[:, 1])) * (where(A, N) if where else 1.))((P @ V(*axis)) * freq + warp * (noise3(P, 3., 3) - .5) * 2 + .25), col, glow)
    def m_spots(s, col, cell=.10, r=.32, ring=None, where=None, glow=0., seed=1):
        def fn(A, N, q, P): _, i, e = cracks(P, cell, seed, .25); d = 1 - np.clip(e, 0, 1); m = smooth(1 - r * .9, 1 - r * 1.25, d) * (i > .15); m = m if ring is None else m * smooth(1 - r * 1.25 - ring * 1.2, 1 - r * 1.25 - ring * .5, d) ; return m * (where(A, N) if where else 1.), col, glow
        return fn
    def m_ring(s, col, c, axis, R_, w, glow=.4, n=1, gap=.05, spokes=0):
        """n painted rings around point c (metres) in the plane across `axis`; spokes: short rays outside the last one."""
        c = V(*c); ax = unit(V(*axis))
        def fn(A, N, q, P): X = A - c; h_ = X @ ax; v = X - h_[:, None] * ax; r = np.linalg.norm(v, axis=1); m = sum(smooth(w, w * .7, np.abs(r - R_ - i * gap)) for i in range(n)); a = np.arctan2(v @ align(ax)[:, 0], v @ align(ax)[:, 2]); m = m + (smooth(.30, .20, np.abs(((a * spokes / 6.283) % 1) - .5)) * (r > R_ + n * gap) * smooth(R_ + n * gap + w * 5, R_ + n * gap + w * 3, r) if spokes else 0); return m * (np.abs(h_) < R_ * .9), col, glow
        return fn
    def m_swirl(s, col, c, axis, R_, turns=1.5, w=.30, arms=1, glow=.4):
        """A painted spiral of radius R_ around c."""
        c = V(*c); ax = unit(V(*axis)); Q = align(ax)
        def fn(A, N, q, P): X = A - c; r = np.linalg.norm(X - (X @ ax)[:, None] * ax, axis=1); a = np.arctan2(X @ Q[:, 0], X @ Q[:, 2]); t = (a * arms / 6.283 + r / R_ * turns * arms) % 1; return smooth(w, w - .10, np.abs(t - .5) * 2) * smooth(1., .92, r / R_) * (np.abs(X @ ax) < R_ * .9), col, glow
        return fn
    def m_cracks(s, col, cell=.14, wid=.05, where=None, glow=.5, seed=3): return lambda A, N, q, P: (cracks(P, cell, seed, .4, wid)[0] * (where(A, N) if where else 1.), col, glow)
    def m_below(s, col, y, soft=.02, jag=.0, freq=16., glow=0., where=None): return lambda A, N, q, P: (smooth(y + soft, y - soft, A[:, 1] + jag * (np.abs(((np.arctan2(A[:, 0] - .14, A[:, 2]) * freq / 6.283) % 1) - .5) * 4 - 1)) * (where(A, N) if where else 1.), col, glow)
    def m_dots(s, col, pts, r, glow=0., head=False): T_ = cKDTree(np.array([V(*p) for p in pts])); rr = np.broadcast_to(np.asarray(r, float), (len(pts),)); return lambda A, N, q, P: ((lambda d, j: smooth(1.1, .9, d / rr[j]))(*T_.query(np.c_[np.abs(q[:, 0]), q[:, 1:]] if head else A, workers=-1)), col, glow)
    def m_fade(s, col, axis, a, b, glow=0., amount=1.): return lambda A, N, q, P: (smooth(a, b, A @ V(*axis)) * amount, col, glow)
    def m_noise(s, col, freq=3., lo=.55, hi=.62, glow=0., where=None): return lambda A, N, q, P: (smooth(lo, hi, noise3(P, freq, 4)) * (where(A, N) if where else 1.), col, glow)
    def m_stars(s, col='#eaf6ff', cell=.09, r=.012, glow=.8, where=None, seed=7):
        def fn(A, N, q, P): b = np.floor(P / cell).astype(np.int64); h = (b[:, 0] * 73856093) ^ (b[:, 1] * 19349663) ^ (b[:, 2] * 83492791) ^ seed; g = np.stack([((h * k) % 1009) / 1009. for k in (1103, 7477, 3571)], 1); d = np.linalg.norm(P - (b + .2 + .6 * g) * cell, axis=1); return smooth(1.1, .7, d / (r * (.5 + g[:, 0]))) * (g[:, 1] > .45) * (where(A, N) if where else 1.), col, glow
        return fn
    # ------------------------------------------------------------ write it
    def save(s, res=.0070, tris=90000, head_tex=2.2):
        out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048; s.done(out, tex, s._skin, s._hard, s._sheet if s.sheets else None, res=res, tris=tris, head_tex=head_tex); J = json.load(open(out + '.json')); J.update(lift=float(s.lift), pose={k: [float(x) for x in v] for k, v in s.pose.items()}, stage=STAGE); json.dump(J, open(out + '.json', 'w'))
grow_ok = True
import sys
