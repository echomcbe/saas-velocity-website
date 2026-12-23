"""FAIRY 10. CYGNEREINE, the Queen of the Mirror Canal. Size 4 m.
IDEA: above the water she is half a heart; the other half exists only in her reflection, a swan of light that hangs below the mirror and looks back up at her. Together the two are one great heart.
Power: the white lily of light where the two breasts meet, in the middle of the heart; still mirror water lies round her wherever she goes and pours after her as a train of lilies; Half a Heart (beam) and The Other Half.
STORY: one of two swans came back. Every spring she raises her wings to half a heart and looks down, and the still water gives her the rest.
BODY: white rose at the breast, silver blue where the water light climbs into her feathers, blush at the wing tips, where the feathers touch the mirror and go on as light. MOTIF: the lily petal (feathers, crown, train, gown).
Everything is part of the body: the reflected swan, the mirror and the train hang on bones of their own; nothing stands on the floor."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
from fairykit2 import *
from eyes import alive
GLOW = '#cfe4ff'; PI = np.pi; rad = np.radians
borrow(globals(), 'sky_03', 'along', 'Plume')
WL = 1.30                       # height of the mirror
class Swan(Plume):
    def _skin(s, P, N): return Beast._skin(s, P, N)
    def _pal(s, p, t, x, P, N, wob=0.): return Beast._pal(s, p, t, x, P, N, wob)
K = Swan('fairy_10'); b = K.b; B = b.bone; H = 1.00; K.alive = .05; K.shade = (.80, .82, .98)
PLUM, AMBER = '#3a2150', '#f59a4c'
K.pal('beak', ['#f7a45a', '#f98a5c', '#f07a72', '#7a3560'], rough=.62); K.pal('fluff', ['#f3f1fb', '#ffffff', '#ffffff'], glow=.04); K.pal('claw', ['#3a2150'])
# ================================================================ body: a ship of a bird, breast high, neck like a sceptre
HC = V(0, WL + 1.075, .860); NL = [V(0, WL + .24, .24), V(0, WL + .31, .47), V(0, WL + .46, .655), V(0, WL + .65, .665), V(0, WL + .83, .575), V(0, WL + 1.00, .575), V(0, WL + 1.085, .740)]
K.H, K.hc, K.S, K.L = H, HC, 1.3, .5; K.nk, K.nb, K.tail = NL, NL[0], [V(0, WL + .26, -.50), V(0, WL + .39, -.80)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, WL + .14, -.22]); B('spine', 'hips', [0, WL + .16, -.04]); B('chest', 'spine', [0, WL + .20, .14]); B('neck', 'chest', NL[1]); B('neck1', 'neck', NL[3]); B('neck2', 'neck1', NL[5]); B('head', 'neck2', HC + V(0, -.05, -.07)); B('jaw', 'head', HC + V(0, -.05, .06)); B('tail0', 'hips', [0, WL + .22, -.46])
b.ell('spine', [0, WL + .155, -.06], [.245, .215, .40], .08, rot(-6)); b.ell('chest', [0, WL + .185, .20], [.205, .215, .235], .09); b.ell('hips', [0, WL + .185, -.34], [.185, .165, .24], .09, rot(-16)); b.cap('tail0', [0, WL + .21, -.44], [0, WL + .32, -.70], .115, .035, .09)
nl = catmull(NL, 80); nr = pch([0, .16, .34, .56, .80, 1.], [.170, .122, .088, .070, .064, .078]); K.nline = nl
nb_ = lambda t: 'chest' if t < .14 else 'neck' if t < .45 else 'neck1' if t < .76 else 'neck2'
for i in range(20): t0, t1 = i / 20, (i + 1) / 20; b.cap(nb_((t0 + t1) / 2), nl[int(t0 * 79)], nl[int(t1 * 79)], float(nr(t0)), float(nr(t1)), .07 if i < 4 else .03)
h, e_, c_ = K.h, K._e, K._c; K.nz = .4
e_('head', (0, .012, -.022), (.108, .104, .140), .045); e_('head', (0, .030, .060), (.074, .062, .085), .05); e_('head', (.044, -.030, .030), (.060, .058, .088), .04); e_('head', (0, .040, .100), (.040, .034, .032), .02)
def eyepaint(x, y):
    """A lake at evening: night water above, a bright shore line, silver mirror below."""
    S = x.shape; dx, dy = x + .02, y + .04; r = np.hypot(dx, dy) / .90; an = np.arctan2(dy, dx); un = np.stack([np.cos(an), np.sin(an), r * .1], 2).reshape(-1, 3); st = (noise3(un, 9., 3) - .5).reshape(S)
    C = ramp(['#f3fbff', '#bfe4ff', '#79b8f2', '#4a78d8', '#3a4bb0', '#26267a'], np.clip((dy.ravel() + .74) / 1.30 + .10 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .5 * st * smooth(.42, .60, r))[..., None]; C = mix(C, hexc('#ffc7d6'), np.exp(-((dy + .16) / .055) ** 2) * .55)
    C = mix(C, hexc('#130b2c'), smooth(.52, .45, r)); C = mix(C, hexc('#1c1648'), smooth(.90, 1.0, r)); E = C * (.34 * smooth(.1, -.5, dy) * smooth(.50, .62, r) * smooth(.98, .88, r))[..., None]; return alive(C, C * .05 + E, x, y, iris=(-.02, -.04, .90), pupil=(.50, .50), calm=.9, glow=.6, top=.60, light=(-.28, .33))
K.beak([(.052, .112), (.012, .165), (-.026, .235), (-.046, .305), (-.054, .358), (-.070, .388)], r=(.098, .098, .120), width=.043, low=[(-.034, .105), (-.062, .240), (-.074, .352)], pal='beak', lowr=.70); e_('head', (0, .052, .118), (.026, .026, .030), .02)
K.eyeball((.100, .016, .052), (.90, .02, .44), -7, .060, 1.42, [(-1.10, -.30), (-.72, .20), (-.20, .50), (.38, .56), (.92, .40), (1.22, .10), (.80, -.40), (.18, -.66), (-.44, -.66), (-.86, -.50)], sink=-.010, hollow=(1.65, 1.45, .80), lift=.36, rim=(.0050, .0100), paint=eyepaint)
b.cap('head', h(.052, .066, .098), h(.106, .070, .012), .012, .010, .022)
K.freeze(); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ================================================================ pictures
R4 = {f'p{i}': ('silk', i / 8, 0, (i + 1) / 8, .72) for i in range(5)}; RC = {f'c{i}': ('silk', i / 8, .72, (i + 1) / 8, 1) for i in range(8)}
S = Paper(K, {**R4, **RC, 'petal': ('silk', 5 / 8, 0, 6 / 8, .36), 'pad': ('silk', 6 / 8, 0, 1, .25), 'crest': ('silk', 6 / 8, .25, 7 / 8, .72), 'heart': ('silk', 5 / 8, .36, 6 / 8, .54), 'bud': ('silk', 7 / 8, .25, 1, .5),
    'g0': ('veil', 0, 0, .125, .6), 'g1': ('veil', .125, 0, .25, .6), 'ghost': ('veil', .25, 0, .5, .6), 'glily': ('veil', .5, 0, .625, .3), 'gline': ('veil', .5, .3, .625, .6), 'train': ('water', 0, 0, 1, 1),
    'light': ('veil', .5, .6, .75, .85), 'mote': ('veil', .75, .6, .875, .725), 'spray': ('veil', .625, 0, .75, .6), 'ray': ('veil', .75, 0, 1, .6), 'gbody': ('veil', 0, .6, .5, 1)}, dict(silk=2048, veil=1536, water=1024), blend=('veil', 'water'), rough=dict(silk=.78, water=.35))
def plume_(cs, glow, seed, rib='#ffffff', edge='#ffffff', barb=.16):
    def f(t, x):
        ax = np.abs(x); c = rampt(cs, t + .05 * (nz(t, x, 5, 1.2, seed) - .5)); q = t * 42 - ax * 7.5; bl = (.5 + .5 * np.sin(q * TAU)) ; c = c * (1 - barb * bl * (.5 + .7 * nz(t, x, 26, 1.0, seed + 3)))[..., None]; c = c * (1 - .24 * smooth(.22, .0, t))[..., None]
        c = mix(c, hexc(edge), smooth(.80, 1., ax) * .75); c = c * (1 - .20 * np.exp(-((ax - .09) / .05) ** 2) * smooth(1., .8, t))[..., None]; c = mix(c, hexc(rib), np.exp(-(x / .055) ** 2) * smooth(1., .8, t) * .9); g = rampt(['#000000', '#000000', '#ffffff'], t)[..., 0] * glow; return c, 1., c * (.05 + g)[..., None]
    return f
for i, cs in enumerate((['#e6d9ea', '#fffafa', '#ffeef0', '#fbc3d2', '#f590b4'], ['#e6d9ea', '#fffafa', '#ffe8ee', '#f9b2cc', '#ee86bc'], ['#e2d7ee', '#fff8fb', '#ffdfea', '#f0a5d0', '#cf86dc'], ['#dcd6f0', '#fdf6ff', '#f9d2ea', '#d69ae0', '#a084ec'], ['#d6d8f4', '#f8f6ff', '#eec8f0', '#b492ee', '#7f9cf8'])): S.paint[f'p{i}'] = plume_(cs, .30, i)
for i, cs in enumerate((['#ccd3ef', '#f6f6ff', '#ffffff'], ['#c6cfee', '#eef1ff', '#fffaff'], ['#d8d3ef', '#faf0fa', '#ffeef5'], ['#dccfea', '#f9e2f0', '#ffd9e6'], ['#bccbee', '#dfeaff', '#ffffff'], ['#b0c4ee', '#cfe2ff', '#f3f8ff'], ['#9fb8ea', '#bcd8fb', '#e2f3ff'], ['#8fb0e8', '#a9d0f8', '#d8f2ff'])): S.paint[f'c{i}'] = plume_(cs, .04, 20 + i, barb=.13)
def petal_(t, x): ax = np.abs(x); c = rampt(['#f2a9c4', '#fbd3e2', '#ffffff', '#ffffff', '#ffeaf2'], t); v = np.abs(((x * (4.4 - 1.4 * t) + .5) % 1) - .5) * 2; c = c * (1 - .10 * smooth(.7, 1., v) * smooth(1., .6, t))[..., None]; return c, 1., c * (.10 + .30 * smooth(.6, 0., t))[..., None]
S.paint['petal'] = petal_; S.paint['heart'] = lambda t, x: (rampt(['#ff9a3c', '#ffc65a', '#fff0b8'], t), 1., rampt(['#ff9a3c', '#ffc65a', '#fff0b8'], t) * .85)
def pad_(t, x): y = 2 * t - 1; r, a = np.hypot(x, y), np.arctan2(y, x); v = np.abs(((a / TAU * 14) % 1) - .5) * 2; c = rampt(['#a9d7a0', '#6fae86', '#4c8f7e', '#7d6fa8'], r * 1.02); c = mix(c, hexc('#d6f3c6'), smooth(.88, 1., v) * smooth(.98, .4, r) * .7); c = mix(c, hexc('#f3b7cc'), smooth(.90, .97, r) * .8); return c, 1., c * .10
S.paint['pad'] = pad_; S.paint['crest'] = plume_(['#ffffff', '#eef3ff', '#bcd3ff', '#f6bcd6', '#ffe3ec'], .5, 40); S.paint['bud'] = petal_
def gfeather(cs, seed):
    def f(t, x): ax = np.abs(x); q = t * 30 - ax * 6; c = rampt(cs, t); s_ = nz(t, x, 4, 5, seed); al = (.52 + .22 * smooth(.4, .7, s_) + .30 * smooth(.62, .95, ax)) * smooth(1., .93, ax) * smooth(0, .07, t) * (1 - .10 * (.5 + .5 * np.sin(q * TAU))); al = np.maximum(al, .95 * np.exp(-(x / .05) ** 2) * smooth(1., .9, t)); c = mix(c, hexc('#ffffff'), np.clip(np.exp(-(x / .06) ** 2) * .8 + smooth(.80, .95, ax) * .55, 0, 1)); return c, np.clip(al, 0, 1), c * .62
    return f
S.paint['g0'] = gfeather(['#d8f6ff', '#7cc4ff', '#4f86f4', '#5f66ea', '#8f6cec', '#c99cff'], 60); S.paint['g1'] = gfeather(['#eafcff', '#9adcff', '#5f9cfa', '#5a70f0', '#7f6cf0', '#b79aff'], 61)
def ghost_(t, x):   # neck and head of the other swan, breast at t = 0, tip of the bill at t = 1
    ax = np.abs(x); c = rampt(['#6aa8ff', '#86c6ff', '#b4e2ff', '#dcf5ff', '#eefbff'], t * 1.05); s_ = nz(t, x, 16, 3, 70); c = c * (.90 + .20 * s_)[..., None]; al = np.full(t.shape, .97) * smooth(0, .16, t); c = mix(c, hexc('#5b6fd6'), smooth(.45, 1., ax) * .30); bl = smooth(.872, .884, t + .010 * np.cos(x * PI)); c = mix(c, mix(rampt(['#ff9a6a', '#ff86a0'], (t - .87) / .13), hexc('#ffffff'), .12), bl); m_ = smooth(.835, .87, t - .02 * np.cos(x * PI)) * (1 - bl); c = mix(c, hexc('#4a3a94'), m_ * .85)
    ex, ey = (ax - .46) / .060, (t - .812 + .05 * (ax - .46)) / .0125; r = np.hypot(ex, ey); c = mix(c, hexc('#4a3a94'), smooth(1.25, 1.0, r)); c = mix(c, hexc('#d6fbff'), smooth(.72, .5, r)); c = mix(c, hexc('#4a3a94'), smooth(.36, .26, r)); return c, al, c * .60
S.paint['ghost'] = ghost_
def gbody_(t, x): ax = np.abs(x); c = rampt(['#bfeaff', '#7cc0ff', '#5a86f2', '#6f6cec'], t); q = (.5 + .5 * np.cos((t * 9 - .5 * np.cos(x * 9 * PI)) * TAU)); c = c * (.90 + .16 * q)[..., None]; return c, np.clip((.80 + .16 * q) * smooth(1.0, .55, t), 0, 1), c * .55
S.paint['gbody'] = gbody_
S.paint['glily'] = lambda t, x: (rampt(['#ffd8ea', '#ffffff', '#cfeaff'], t), .8 * smooth(1., .9, np.abs(x)), rampt(['#ffd8ea', '#ffffff', '#cfeaff'], t) * .7)
def train_(t, x):
    ax = np.abs(x); s_ = nz(t, x, 14, 5, 90, 4); c = rampt(['#dff1ff', '#b4dbff', '#9cc6fb', '#b9d4ff', '#d8c8fa', '#fbd0e4', '#ffeef4'], t); c = mix(c, hexc('#ffffff'), smooth(.52, .70, s_) * .50); al = .50 + .26 * smooth(.45, .70, s_)
    for k in (.93, .70, .46): g = np.exp(-((ax - k + .02 * np.sin(t * 70 + k * 9)) / (.034 if k > .9 else .020)) ** 2); c = mix(c, hexc('#ffffff'), g * .9); al = al + (.5 if k > .9 else .22) * g
    al = al * smooth(1., .955, ax) * smooth(1., .84, t + .10 * (s_ - .5)); return c, np.clip(al, 0, 1), c * .42
S.paint['gline'] = lambda t, x: (rampt(['#ffffff', '#e4f3ff', '#ffffff'], t), np.full(t.shape, .92), rampt(['#ffffff', '#d4ebff', '#ffffff'], t) * .7)
S.paint['train'] = train_
def light_(t, x): y = 2 * t - 1; r = np.hypot(x, y); al = .62 * np.exp(-(r / .30) ** 2) + .16 * np.exp(-(r / .60) ** 2) + .5 * star(x, y, .9) + .12 * np.exp(-((r - .72) / .02) ** 2); c = rampt(['#fffdf4', '#ffe9d6', '#ffc6dc', '#cfd6ff'], r * 1.2); return c, np.clip(al, 0, 1) * smooth(1., .85, r), c
S.paint['light'] = light_; S.paint['mote'] = lambda t, x: (lambda g: (mix(np.ones((*t.shape, 3)) * hexc('#ffd9e8'), hexc('#ffffff'), g), g * smooth(1., .8, np.hypot(x, 2 * t - 1)), np.ones((*t.shape, 3)) * hexc('#fff0f6')))(star(x, 2 * t - 1, .75))
def spray_(t, x): ax = np.abs(x); s_ = nz(t, x, 5, 7, 95, 4); c = rampt(['#ffffff', '#cfe8ff', '#b7b8ff'], t); return c, np.clip(smooth(1., .3, ax) * smooth(.35, .65, s_) * smooth(0, .1, t) * smooth(1., .4, t) * .8, 0, 1), c * .6
S.paint['spray'] = spray_; S.paint['ray'] = lambda t, x: (rampt(['#fff6ec', '#ffd6e6', '#cfe0ff'], np.abs(x)), np.clip(np.exp(-(x / .30) ** 2) * .55 * smooth(0, .15, t) * smooth(1., .35, t), 0, 1), rampt(['#fff6ec', '#ffd6e6', '#cfe0ff'], np.abs(x)) * .8)
# ================================================================ the wings, raised and curved in towards each other. Seen from the side their edge is half a heart that lies on the water: cleft at the breast, point at the tail
zy = lambda z, y, x=0.: V(x, WL + y, z)
arm = even(catmull([zy(.06, .13), zy(.27, .31), zy(.445, .60), zy(.42, .88), zy(.22, 1.09), zy(-.08, 1.14)], 200), 121)
def belly(C, fl=1):
    """How far the wing stands out from the middle: round like a hand that holds something, the top leaning in. fl = -1: the same wing in the mirror."""
    C = C.copy(); q = np.clip((C[:, 1] - WL) / 1.13, 0, 1); C[:, 0] = (.175 * (1 - .35 * q) + .23 * np.sin(np.pi * np.clip(q * .86 + .04, 0, 1))) * (.22 + .78 * smooth(-1.50, -.55, C[:, 2])); return C
def vane(u, n=40):
    """Middle line of feather u: 0 the innermost by the shoulder, 1 the outermost, which is the outline of the heart."""
    k = u ** 1.15; r = arm[int(round(lerp(.12, 1., u) * 120))] * V(0, 1, 1); tip = lerp(zy(-.50, .12), zy(-1.50, .008), u ** .8); c1 = r + lerp(V(0, .0, -.20), V(0, .03, -.52), k); c2 = tip + lerp(V(0, .06, .20), V(0, .50, .46), k); return belly(even(bezier(r, c1, c2, tip, n), n))
def outw(C): d = unit3(C * V(1, 0, 0) + V(.20, .10, 0)); q = (C[:, 1:2] - WL) / 1.13; return unit3(np.c_[np.ones(len(C)), .75 * q[:, 0] - .10, 0 * q[:, 0]])
FL = lambda P: P * V(1, -1, 1) + V(0, 2 * WL, 0)
wbone = lambda u: 'waR' if u < .34 else 'wbR' if u < .68 else 'wcR'
for n_, p_, j in (('wa', 'chest', 0), ('wb', 'waR', 45), ('wc', 'wbR', 84)): K.pair(n_, p_[:-1] if p_ != 'chest' else p_, belly(arm)[j])
B('veil0', 'spine', [0, WL, 0])
for n_, p_, j in (('veila', 'veil0', 0), ('veilb', 'veilaR', 45), ('veilc', 'veilbR', 84)): K.pair(n_, p_[:-1] if p_[-1] == 'R' else p_, FL(belly(arm)[j:j + 1])[0])
gbone = lambda u: 'veil' + wbone(u)[1:]
NQ = 21
for i in range(NQ):
    u = i / (NQ - 1); C = vane(u); Ck = even(C, 17); w = lerp(.060, .078, u); nn = outw(Ck); S.ribbon(f'p{min(4, int(u * 4.999))}', Ck, nn, ('quill', w), wbone(u), cup=-.14, twist=-.20, k=5, mirror=True, off=.0012 * (NQ - i))
for i in range(16):
    u = i / 15; C = vane(u); Ck = FL(even(C, 17)); nn = outw(even(C, 17)) * V(1, -1, 1); S.ribbon(f'g{i % 2}', Ck, nn, ('quill', lerp(.072, .092, u)), gbone(u), cup=-.14, twist=.20, k=5, mirror=True, off=.0012 * (16 - i))
for sd in (1, -1):      # rows of small feathers on both faces, and as light in the mirror
    for row, (n, f1, w, of) in enumerate(((20, .50, .056, .020), (19, .34, .052, .032), (18, .20, .046, .043))):
        for i in range(n):
            u = np.clip((i + (.5 if row % 2 else .1)) / n * 1.02, 0, 1); C = vane(u); L = f1 * (1.12 - .30 * u); Ck = even(C, 9, 0., L); nn = outw(Ck); pic = 'c' + str((6, 4, 0)[row] if u > .62 else (5, 1, 0)[row] if u > .3 else (4, 1, 0)[row]); S.ribbon(pic, Ck, nn * sd, ('covert', w), wbone(u), cup=-.16, k=5, mirror=True, off=of)
            if sd > 0 and row < 2 and i % 2 == row: S.ribbon('g1', FL(Ck), nn * V(1, -1, 1), ('covert', w * 1.35), gbone(u), cup=-.16, k=4, mirror=True, off=of, t=(0, .9))
ad = belly(arm); aO = outw(ad); aT = unit3(np.gradient(ad, axis=0)); aF = unit3(np.cross(aT, aO)); aF = aF * np.sign((aF * V(0, .3, 1)).sum(1).mean())
ar = lambda u: lerp(.044, .018, u)
for k in range(12): j0 = k * 10; u = (j0 + 5) / 120; S.tube('c0', even(ad[j0:j0 + 11], 4), np.linspace(ar(j0 / 120), ar((j0 + 10) / 120), 4), wbone((u - .12) / .88 if u > .12 else 0), up=(1, 0, 0), seg=9, mirror=True)
S.tube('gline', FL(ad), [ar(q) * .75 for q in np.linspace(0, 1, 121)][::1], [('veilaR', 1.)], up=(1, 0, 0), seg=7, mirror=True) if False else None
for lo, hi, bn in ((0, 45, 'veilaR'), (45, 84, 'veilbR'), (84, 120, 'veilcR')): S.tube('gline', FL(even(ad[lo:hi + 1], 9)), np.linspace(ar(lo / 120), ar(hi / 120), 9) * .7, bn, up=(1, 0, 0), seg=8, mirror=True)
for i in range(44):                    # the front edge: feathers lie along the arm like tiles, tips to the hand
    u = .0 + i / 43 * .96; j = int(u * 120); r = ar(u)
    for a in (-1.9, -1.1, -.35, .35, 1.1, 1.9):
        js = [min(120, j + q) for q in (0, 3, 6, 9, 12)]; C = np.array([ad[z] + (aF[z] * np.cos(a) + aO[z] * np.sin(a)) * (ar(z / 120) * .90 + (.002, .006, .009, .011, .012)[q]) for q, z in enumerate(js)]) + aT[j] * .001 * np.arange(5)[:, None]; S.ribbon('c1' if u < .7 else 'c0', C, aF[j] * np.cos(a) + aO[j] * np.sin(a), ('covert', .030), wbone((u - .12) / .88 if u > .12 else 0), cup=-.45, k=4, mirror=True)
# ================================================================ the other swan: breast against breast, and she looks up out of the water
gb = [V(0, WL - .002, -.06), V(0, WL - .07, -.05), V(0, WL - .15, -.03), V(0, WL - .22, .0), V(0, WL - .26, .02)]; a = np.linspace(-PI, PI, 25); P = np.stack([c + np.stack([.235 * q * np.sin(a), 0 * a, .46 * q * np.cos(a)], 1) for c, q in zip(np.array(gb), (1., .96, .78, .48, .02))]); S.sheet('gbody', P, unit3(np.stack([np.sin(a) * 1.6, 0 * a - .5, np.cos(a)], 1))[None], np.linspace(0, .8, 5)[:, None], (a / PI)[None], 'veil0')
GN = even(catmull([V(0, WL - .12, .22), V(0, WL - .20, .42), V(0, WL - .36, .60), V(0, WL - .56, .60), V(0, WL - .76, .50), V(0, WL - .93, .52), V(0, WL - 1.005, .66), V(0, WL - .965, .79), V(0, WL - .905, .90)], 200), 48); gt = np.linspace(0, 1, 48)
GR = pch([0, .15, .35, .55, .70, .765, .815, .86, .885, .93, .97, 1.], [.150, .110, .078, .062, .062, .080, .092, .070, .048, .034, .024, .004])(gt); B('veil3', 'veil0', GN[4]); B('veil4', 'veil3', GN[24]); S.tube('ghost', GN, GR, hats(['veil0', 'veil3', 'veil4'], gt, [0, .15, .5]), up=(0, -.6, 1), seg=18)
# ================================================================ the mirror: still water that closes round her like a long leaf, leaves the point of the heart and pours after her as a train
TP = even(catmull([zy(1.16, .0), zy(.66, .0), zy(.0, .0), zy(-.70, .0), zy(-1.36, -.005, .0), zy(-1.72, -.05, .10), zy(-1.98, -.21, .34), zy(-1.96, -.46, .62), zy(-1.68, -.68, .76), zy(-1.28, -.80, .76), zy(-.92, -.80, .66), zy(-.66, -.72, .54)], 400), 110); tu = np.linspace(0, 1, 110)
B('ring0', 'spine', zy(0, 0)); bn_ = 'veil5 veil6 veil7 veil8'.split(); pr = 'tail0'
for q, k in zip(bn_, (50, 64, 80, 95)): B(q, pr, TP[k]); pr = q
tw = lambda u: hats(['ring0'] + bn_, np.asarray(u, float), [0, .44, .58, .72, .86], .06)
zt = np.linalg.norm(np.diff(TP, axis=0), axis=1).sum(); print('train', zt); TW = pch([0, .03, .10, .20, .32, .43, .55, .72, .90, 1], [.01, .20, .40, .47, .36, .20, .22, .25, .17, .04])(tu)
TT = unit3(np.gradient(TP, axis=0)); TNn = unit3(V(0, 1, 0) - TT * TT[:, 1:2] + .75 * smooth(.45, .62, tu)[:, None] * V(.85, 0, .15)); S.ribbon('train', TP, TNn, TW, tw(tu), cup=.03, wave=.05 * 1, freq=34, k=9); TS = np.cross(TT, TNn); TS = unit3(TS); rg = np.random.default_rng(4)
def on_train(u, s): j = int(u * 109); return TP[j] + TS[j] * s * TW[j] + TNn[j] * .012, unit(TNn[j]), [(q, float(w[0])) for q, w in tw(np.array([u]))]
def pad(p, n, r, wt, k0): R = align(unit(n)); a = np.linspace(.18, TAU - .18, 23) + k0; q = np.linspace(0, 1, 4)[:, None]; d = R[:, 0] * np.cos(a)[None, :, None] + R[:, 2] * np.sin(a)[None, :, None]; P = p + d * (q * r)[..., None] + R[:, 1] * (r * (.16 * q ** 3 + .03 * np.sin(a * 5) * q ** 2))[..., None]; S.sheet('pad', P, np.tile(R[:, 1], (4, 23, 1)), .5 + .5 * q * np.sin(a)[None], q * np.cos(a)[None], wt)
for i, (u, s_, r, kind) in enumerate(((.17, .72, .075, 'p'), (.215, .80, .070, 'f'), (.30, .78, .085, 'p'), (.345, .72, .080, 'f'), (.42, .30, .085, 'p'), (.46, .0, .100, 'f'), (.515, -.45, .090, 'p'), (.55, .35, .115, 'f'), (.60, -.5, .10, 'p'), (.635, .45, .095, 'p'), (.665, -.05, .155, 'f'), (.735, .55, .095, 'p'), (.75, -.55, .090, 'f'), (.81, .10, .125, 'f'), (.85, -.55, .080, 'p'), (.90, .25, .085, 'f'), (.955, .0, .060, 'f'))):
    p, n, wt = on_train(u, s_)
    if kind == 'p': pad(p, n, r, wt, i * 1.7)
    else: S.flower(p, unit(n + V(.35, .25, .1)), r, wt, k0=i * .7)
# ================================================================ the lily of light where the two breasts meet, and her gown
LC = V(.0, WL + .015, .84); B('orb0', 'ring0', LC + V(0, .05, 0)); S.flower(LC, V(.30, 1, .15), .20, 'orb0', rows=((9, 1., .24), (8, .90, .60), (7, .72, .92)), w=.25); S.flower(LC - V(0, .03, 0), V(.30, -1, .15), .19, 'orb0', pic='glily', rows=((9, 1., .30), (8, .88, .75), (6, .65, 1.1))); S.card('light', LC + V(.10, .08, .02), .42, 'orb0', dirs=((.93, .1, .37),))
for i in range(44):                    # gown: petals of feather round the water line, longer towards the tail
    a = lerp(.15, PI - .10, (i % 22 + (.5 if i >= 22 else 0)) / 21.5); row = i // 22; d = V(np.sin(a), 0, np.cos(a)); o = V(0, WL + .16 + .05 * row, lerp(.22, -.34, a / PI)); p, n = K.hit(o, unit(d + V(0, -.10 + .28 * row, 0)), .7); g = unit(V(.35 * np.sin(a), -.42 + .20 * row + .45 * smooth(1.6, 3.0, a), -1. + 1.1 * smooth(1.2, .2, a) * 0)); g = unit(g - n * (g @ n) * .8); L = lerp(.20, .40, smooth(.3, 2.6, a)) * (1 - .15 * row); C = catmull([p - g * .03 - n * .01, p + g * L * .4 + n * .035, p + g * L * .8 + n * .045, p + g * L + n * .075 + V(0, .02, 0)], 9); C[:, 1] = np.maximum(C[:, 1], WL + .012); S.ribbon(('c5', 'c4')[row], C, n, ('covert', .075), 'chest' if a < 1.2 else 'spine' if a < 2.2 else 'hips', cup=-.22, k=5, mirror=True)
for i in range(9):                     # tail: a small open fan that points up
    s_ = i / 8 * 2 - 1; d = unit(V(.55 * s_, .50 - .10 * abs(s_), -.80)); p = V(.055 * s_, WL + .275, -.58); C = catmull([p, p + d * .16, p + d * .30 + V(0, .03, 0), p + d * .40 + V(0, .085, 0)], 9); S.ribbon('p1' if i % 2 else 'p2', C, V(0, 1, .6), ('quill', .058), 'tail0', cup=.1, k=5)
# crown: lily petals of feather, highest in the middle
for i, (s_, L, a) in enumerate(((0, .34, 1.36), (.5, .29, 1.22), (-.5, .29, 1.22), (1., .22, 1.02), (-1., .22, 1.02))):
    p, n = K.hit(h(0, .02, -.035), V(.42 * s_, 1., -.50 - .10 * abs(s_)), .4); d = unit(V(.36 * s_, np.sin(a), -np.cos(a) - .62)); C = catmull([p - d * .02, p + d * L * .4 + V(0, 0, -.03), p + d * L * .8 + V(0, 0, -.02), p + d * L + V(.02 * s_, 0, .035)], 11); S.ribbon('crest', C, V(.25 * s_, .25, 1), ('petal', .032), 'head', cup=.3, k=5)
    S.card('mote', C[-1] + V(0, .035, .01), .022 if abs(s_) > .8 else .032, 'head')
# motes that rise along the edge of the heart, above and below
VO = vane(1.)
for i in range(24): u = (i * .618) % 1; p = VO[int(u * 39)] if i % 3 else ad[int(u * 120)]; p = p + V(0, .05 + .06 * rg.random(), 0) + V(*rg.normal(0, .03, 3)); p = FL(p) if i % 2 else p; S.card('mote', p, (.018, .026, .020, .038)[i % 4], 'veil0' if i % 2 else 'spine', dirs=((.93, .1, .37), (.37, .1, -.93)))
# ================================================================ the coat
nT = cKDTree(nl)
def m_water(A, N, q, P):
    """The light of the mirror climbs into her from below."""
    w = noise3(P * V(1, 2.2, 1), 5., 3) - .5; s_ = np.clip((P[:, 1] - WL) / .34 + .35 * w + .25 * np.clip(N[:, 1], 0, 1), 0, 1); return smooth(1., .1, s_) * .95, ramp(['#8fc4fb', '#b7d8ff', '#dfeaff', '#f7f6ff'], s_), .30 * smooth(.6, 0., s_)
def m_blush(A, N, q, P): d, j = nT.query(P); u = j / 79.; return .55 * smooth(.02, .20, u) * smooth(.62, .34, u) * smooth(-.2, .7, N[:, 2]), '#ffd3e0', .03
def m_mask(A, N, q, P):
    """From the bill a dark petal runs back over the eye and ends in a fine point."""
    Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; C = catmull([V(.022, .018, .150), V(.058, .022, .110), V(.092, .028, .060), V(.112, .046, -.005), V(.112, .074, -.070)], 200); d, j = cKDTree(C).query(Q); t = j / 199.; w = np.interp(t, [0, .25, .5, .75, 1], [.034, .040, .044, .028, .003]); fr = smooth(.112, .124, q[:, 2] - .30 * np.abs(q[:, 1] - .0)); return np.maximum(smooth(1.06, .94, d / w), fr), PLUM, 0.
K.coat('#fbfaff', '#ffffff', '#f3f5ff', 'feather', .044, .55, tone=.05, gap=.16, mouthc='#5a2a4c', marks=[m_blush, m_water, m_mask, lid_line(K, '#1d1030'), K.m_dots('#ffd9a0', [(.0, .098, .100)], [.010], .5, head=True)])
# ================================================================ pose: the neck turns, only the neck; she looks at you over the lily
K.pose = dict(hips=[0, 0, -.17], neck=[0, .12, 0], neck1=[0, .20, 0], neck2=[0, .20, 0], head=[.08, .22, .03], veil3=[0, .15, 0], veil4=[0, .25, 0]); K.lift = .22
from wonder import wonder
S.install(); wonder(K, power='orb0', reach=.30)
K.save(tris=26000)
