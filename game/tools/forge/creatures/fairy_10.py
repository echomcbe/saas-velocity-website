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
K = Swan('fairy_10'); b = K.b; B = b.bone; H = 1.00; K.alive = .05; K.shade = (.98, .86, .94)
PLUM, AMBER = '#563a72', '#f59a4c'
K.pal('beak', ['#f2b58a', '#efa27c', '#e58f7c', '#8a4a66'], rough=.90); K.pal('fluff', ['#f3f1fb', '#ffffff', '#ffffff'], glow=.04); K.pal('claw', ['#3a2150'])
# ================================================================ body: a ship of a bird, breast high, neck like a sceptre
HC = V(0, WL + 1.135, .900); NL = [V(0, WL + .24, .24), V(0, WL + .31, .47), V(0, WL + .47, .690), V(0, WL + .68, .710), V(0, WL + .88, .615), V(0, WL + 1.06, .610), V(0, WL + 1.145, .780)]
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
    C = ramp(['#bfe2f6', '#6fa3cc', '#3c6698', '#264673', '#182c56', '#0f1a3a'], np.clip((dy.ravel() + .74) / 1.30 + .10 * st.ravel(), 0, 1)).reshape(*S, 3) * (1 + .5 * st * smooth(.42, .60, r))[..., None]
    C = mix(C, hexc('#130b2c'), smooth(.60, .51, r)); C = mix(C, hexc('#1c1648'), smooth(.90, 1.0, r)); E = C * (.42 * smooth(-.05, -.55, dy) * smooth(.56, .66, r) * smooth(.98, .88, r))[..., None]; edge = smooth(-.13, -.02, poly(x.ravel(), y.ravel(), K.ball['shape']).reshape(S)); C = mix(C, hexc('#1a1236'), edge); E = E * (1 - edge)[..., None]; return alive(C, C * .05 + E, x, y, iris=(-.02, -.04, .90), pupil=(.57, .57), calm=.9, glow=.6, top=.60, light=(-.28, .33))
K.beak([(.052, .112), (.012, .165), (-.026, .235), (-.046, .305), (-.054, .358), (-.070, .388)], r=(.098, .098, .120), width=.043, low=[(-.034, .105), (-.062, .240), (-.074, .352)], pal='beak', lowr=.70); e_('head', (0, .052, .118), (.026, .026, .030), .02)
K.eyeball((.100, .016, .052), (.90, .02, .44), -9, .060, 1.42, [(-1.06, -.04), (-.70, .38), (-.12, .54), (.42, .46), (.92, .18), (1.20, -.12), (.80, -.48), (.18, -.66), (-.44, -.62), (-.86, -.38)], sink=-.004, hollow=(1.30, 1.05, .60), lift=.46, rim=(.0014, .0036), paint=eyepaint)
b.cap('head', h(.058, .080, .088), h(.104, .068, .000), .010, .008, .030)
K.freeze(); K.pal('down', ['#f1e6f0', '#fffbfb', '#ffffff'], rough=.95); K.pal('downb', ['#f6dce6', '#ffeef2', '#fffafa'], rough=.95); JP = {q[0]: np.array(q[2], float) for q in b.bones}
# ---------------------------------------------------------------- down: tiny soft feathers along the neck, finer and closer on the cheek
from fairykit import pelt
_nt = cKDTree(nl); _tn = unit3(np.gradient(nl, axis=0)); _u = lambda P: _nt.query(P)[1] / 79.; _hd = lambda P: np.linalg.norm((P - h(0, .01, -.01)) / V(.125, .125, .165), axis=1) < 1.05; eO = K.ball['c'] + K.ball['d'] * K.ball['R']
def _keep(P, N): q = (P - HC) / H; hd = _hd(P); return np.where(hd, (q[:, 2] < .100 - .5 * np.abs(q[:, 1])) & (np.linalg.norm(P - eO, axis=1) > .084), (_u(P) > .015) & (_nt.query(P)[0] < .20) & (P[:, 1] > WL + .13))
def _flow(P, N): return np.where(_hd(P)[:, None], V(.15, -.35, -1.), -_tn[_nt.query(P)[1]] + V(0, 0, -.12))
_n = len(K.parts); _ln = lambda P, N: lerp(np.interp(_u(P), [0, .12, .35, .7, 1], [.086, .070, .046, .034, .027]), .0225, smooth(1.35, .95, np.linalg.norm((P - h(0, .01, -.01)) / V(.125, .125, .165), axis=1))); DP = pelt(K, (0, WL + .12, .16), (.26, WL + 1.36, 1.10), _keep, _flow, _ln, lambda P, N: _ln(P, N) * .37, lambda P, N: ['head' if z else nb_(q) for z, q in zip(_hd(P), _u(P))], lambda P, N: np.where(noise3(P, 6., 2) > .52, 'downb', 'down'), lift=.05, width=.27, sag=.02, m=3, sway=.14, n0=90000); del K.parts[_n:]   # only the places: the feathers themselves are silk, so no soot gathers between them
# ================================================================ pictures
R4 = {f'p{i}': ('silk', i / 8, 0, (i + 1) / 8, .72) for i in range(5)}; RC = {f'c{i}': ('silk', i / 8, .72, (i + 1) / 8, 1) for i in range(8)}
S = Paper(K, {**R4, **RC, 'petal': ('silk', 5 / 8, 0, 6 / 8, .36), 'pad': ('silk', 6 / 8, 0, 1, .25), 'd0': ('silk', 6 / 8, .25, 6.5 / 8, .48), 'd1': ('silk', 6.5 / 8, .25, 7 / 8, .48), 'd2': ('silk', 6 / 8, .48, 6.5 / 8, .72), 'heart': ('silk', 5 / 8, .36, 6 / 8, .54), 'bud': ('silk', 7 / 8, .25, 1, .5),
    'g0': ('veil', 0, 0, .125, .6), 'g1': ('veil', .125, 0, .25, .6), 'ghost': ('veil', .25, 0, .5, .6), 'glily': ('veil', .5, 0, .625, .3), 'gline': ('veil', .5, .3, .625, .6), 'train': ('water', 0, 0, 1, 1),
    'light': ('veil', .5, .6, .75, .85), 'mote': ('veil', .75, .6, .875, .725), 'plume': ('veil', .625, 0, .75, .6), 'ray': ('veil', .75, 0, 1, .6), 'gbody': ('veil', 0, .6, .5, 1)}, dict(silk=2048, veil=1536, water=1024), blend=('veil', 'water'), mask=('silk',), rough=dict(silk=.78, water=.35))
def plume_(cs, glow, seed, rib='#ffffff', edge='#ffffff', barb=.16, soft=1.):
    def f(t, x):
        ax = np.abs(x); c = rampt(cs, t + .05 * (nz(t, x, 5, 1.2, seed) - .5)); q = t * 42 - ax * 7.5; bl = (.5 + .5 * np.sin(q * TAU)) ; c = c * (1 - barb * bl * (.5 + .7 * nz(t, x, 26, 1.0, seed + 3)))[..., None]; c = c * (1 - .08 * smooth(.22, .0, t))[..., None]
        c = mix(c, hexc(edge), smooth(.55, 1., ax) * .45 * soft); c = c * (1 - .09 * np.exp(-((ax - .07) / .04) ** 2) * smooth(1., .8, t))[..., None]; c = mix(c, hexc(rib), np.exp(-(x / .032) ** 2) * smooth(1., .8, t) * .8 * soft); g = rampt(['#000000', '#000000', '#ffffff'], t)[..., 0] * glow; return c, 1., c * (.11 + g)[..., None]
    return f
for i, cs in enumerate((['#f8e8ef', '#fffafa', '#ffeef0', '#fbc6d6', '#f0a4d0'], ['#f8e8ef', '#fffafa', '#ffe8ee', '#f7b6d2', '#d994dc'], ['#f8e8ef', '#fffafa', '#ffdfea', '#e9a8d8', '#b48ce8'], ['#f8e8ef', '#fffafa', '#f9d2ea', '#cc9ee4', '#9688f0'], ['#f8e8ef', '#fffafa', '#eec8f0', '#b492ee', '#7f9cf8'])): S.paint[f'p{i}'] = plume_(cs, .30, i, barb=.10, soft=.45)
def tip(f, tc, fr=.05, sd=0, rt=.10):
    """The round end of a feather is painted, not cut from triangles: soft, never angular."""
    def g(t, x): c, _, e = f(t, x); q = np.clip((t - tc) / (1 - tc), 0, 1); hw = np.sqrt(np.clip(1 - q * q, 0, 1)) * lerp(.80, 1., smooth(0, .4, t)) * .95 * np.sqrt(np.clip(1 - np.clip((rt - t) / max(rt, 1e-6), 0, 1) ** 2, 0, 1)); hw = hw - fr * nz(t, x, 30, 9, 77 + sd, 2); return c, smooth(.05, -.05, np.abs(x) - hw), e
    return g
PG = [['#f8e8ef', '#fffafa', '#ffe8ee', '#f9b2cc', '#ee86bc'], ['#f8e8ef', '#fffafa', '#fbd8ec', '#dfa0de', '#b48af0']]      # the colours run over the whole wing, a row takes its part of them
for i, cs in enumerate((['#f8ecf0', '#fffbf8', '#ffffff'], ['#f8e8ee', '#fff9f7', '#fffdfb'])): S.paint[f'c{i}'] = tip(plume_(cs, .06, 20 + i, barb=.08), .70, sd=i)
for i, (f1, q) in {2: (.265, 0), 3: (.265, 1), 4: (.40, 0), 7: (.40, 1), 5: (.58, 0), 6: (.58, 1)}.items(): S.paint[f'c{i}'] = tip(plume_([mix(rampt(PG[q], np.array([f1 * z]))[0:1], hexc('#fffafa'), np.array([.35 * (1 - z)]))[0] for z in np.linspace(0, 1, 5)], .06, 20 + i, barb=.08), .86, sd=i)
def down_(cs, sd):
    def f(t, x): ax = np.abs(x); c = rampt(cs, t); v = nz(t, x, 5, 16, sd, 2); c = c * (1 - .07 * v * smooth(.1, .8, t))[..., None]; return c, 1., c * .10
    return tip(f, .52, .16, sd)
for i, cs in enumerate((['#f4e6ee', '#fffafa', '#ffffff'], ['#f3e2ec', '#fff5f6', '#fffbfa'], ['#f6e0ea', '#ffeff2', '#fff8f8'])): S.paint[f'd{i}'] = down_(cs, 60 + i)
def petal_(t, x): ax = np.abs(x); c = rampt(['#f2a9c4', '#fbd3e2', '#ffffff', '#ffffff', '#ffeaf2'], t); v = np.abs(((x * (4.4 - 1.4 * t) + .5) % 1) - .5) * 2; c = c * (1 - .10 * smooth(.7, 1., v) * smooth(1., .6, t))[..., None]; return c, 1., c * (.10 + .30 * smooth(.6, 0., t))[..., None]
S.paint['petal'] = petal_; S.paint['heart'] = lambda t, x: (rampt(['#ff9a3c', '#ffc65a', '#fff0b8'], t), 1., rampt(['#ff9a3c', '#ffc65a', '#fff0b8'], t) * .85)
def pad_(t, x): y = 2 * t - 1; r, a = np.hypot(x, y), np.arctan2(y, x); v = np.abs(((a / TAU * 14) % 1) - .5) * 2; c = rampt(['#a9d7a0', '#6fae86', '#4c8f7e', '#7d6fa8'], r * 1.02); c = mix(c, hexc('#d6f3c6'), smooth(.88, 1., v) * smooth(.98, .4, r) * .7); c = mix(c, hexc('#f3b7cc'), smooth(.90, .97, r) * .8); return c, 1., c * .10
S.paint['pad'] = pad_; S.paint['bud'] = petal_
def gfeather(cs, seed):
    def f(t, x): ax = np.abs(x); q = t * 30 - ax * 6; c = rampt(cs, t); s_ = nz(t, x, 4, 5, seed); al = (.26 + .22 * smooth(.4, .7, s_) + .34 * smooth(.62, .95, ax)) * smooth(1., .93, ax) * smooth(0, .22, t) * (1 - .10 * (.5 + .5 * np.sin(q * TAU))); al = np.maximum(al, .60 * np.exp(-(x / .05) ** 2) * smooth(1., .9, t) * smooth(.02, .30, t)); c = mix(c, hexc('#ffffff'), np.clip(np.exp(-(x / .06) ** 2) * .8 + smooth(.80, .95, ax) * .55, 0, 1)); return c, np.clip(al, 0, 1), c * .85
    return f
S.paint['g0'] = gfeather(['#d8f6ff', '#7cc4ff', '#4f86f4', '#5f66ea', '#8f6cec', '#c99cff'], 60); S.paint['g1'] = gfeather(['#eafcff', '#9adcff', '#5f9cfa', '#5a70f0', '#7f6cf0', '#b79aff'], 61)
def ghost_(t, x):   # neck and head of the other swan, breast at t = 0, tip of the bill at t = 1
    ax = np.abs(x); c = rampt(['#6aa8ff', '#86c6ff', '#b4e2ff', '#dcf5ff', '#eefbff'], t * 1.05); s_ = nz(t, x, 16, 3, 70); c = c * (.90 + .20 * s_)[..., None]; al = (.50 + .12 * smooth(.35, .65, s_) + .16 * smooth(.45, .0, ax)) * smooth(.03, .40, t) * lerp(1., 1.35, smooth(.66, .80, t)); c = mix(c, hexc('#5b6fd6'), smooth(.45, 1., ax) * .30); bl = smooth(.872, .884, t + .010 * np.cos(x * PI)); c = mix(c, mix(rampt(['#ff9a6a', '#ff86a0'], (t - .87) / .13), hexc('#ffffff'), .12), bl); m_ = smooth(.835, .87, t - .02 * np.cos(x * PI)) * (1 - bl); c = mix(c, hexc('#4a3a94'), m_ * .85)
    ex = (ax - .46) / .10; lid = t - (.8135 - .0065 * ex * ex); on = smooth(1., .75, np.abs(ex)); sg = np.where(True, lid, lid) / .0036; ln = np.exp(-sg ** 2) * on; gl = np.exp(-((lid + .0055) / .0065) ** 2) * smooth(1.2, .3, np.abs(ex)); c = mix(c, hexc('#ffffff'), gl * .9); c = mix(c, hexc('#5a63cf'), ln * .85); al = np.maximum(al, .9 * np.maximum(gl, ln)); return c, np.clip(al, 0, 1), c * .85
S.paint['ghost'] = ghost_
def gbody_(t, x): ax = np.abs(x); c = rampt(['#bfeaff', '#7cc0ff', '#5a86f2', '#6f6cec'], t); q = (.5 + .5 * np.cos((t * 9 - .5 * np.cos(x * 9 * PI)) * TAU)); c = c * (.90 + .16 * q)[..., None]; return c, np.clip((.44 + .20 * q) * smooth(1.0, .55, t), 0, 1), c * .55
S.paint['gbody'] = gbody_
S.paint['glily'] = lambda t, x: (rampt(['#ffd8ea', '#ffffff', '#cfeaff'], t), .8 * smooth(1., .9, np.abs(x)), rampt(['#ffd8ea', '#ffffff', '#cfeaff'], t) * .7)
def train_(t, x):
    """Silk of water: fine threads that run along it, thin in the middle, gone at the end."""
    ax = np.abs(x); s_, w = nz(t, x, 7, 9, 90, 4), nz(t, x, 26, 3.0, 91, 3); q = x * 5.2 + 1.1 * np.sin(t * 17) + 3.2 * (s_ - .5); th = np.exp(-((np.abs((q % 1) - .5)) / .11) ** 2); c = rampt(['#e6f6ff', '#bfe2ff', '#a9cffc', '#c3d2ff', '#ddcdfb', '#fbd6e8', '#fff0f5'], t); c = mix(c, hexc('#ffffff'), np.clip(th * .75 + smooth(.6, .8, w) * .4, 0, 1)); al = .16 + .34 * th * smooth(.30, .62, s_) + .22 * smooth(.50, .75, w)
    al = al * smooth(1., .62, ax + .30 * (s_ - .5)) * smooth(.98, .52, t + .22 * (s_ - .5)); return c, np.clip(al * 1.25, 0, 1), c * .60
S.paint['train'] = train_
S.paint['gline'] = lambda t, x: (rampt(['#dff3ff', '#a8d8ff', '#86b8fb'], t), .42 * smooth(1., .15, np.abs(x)) * smooth(0, .22, t) * smooth(1., .45, t), rampt(['#dff3ff', '#a8d8ff', '#86b8fb'], t) * .8)
S.paint['train'] = train_
def light_(t, x): y = 2 * t - 1; r = np.hypot(x, y); al = .62 * np.exp(-(r / .30) ** 2) + .16 * np.exp(-(r / .60) ** 2) + .5 * star(x, y, .9); c = rampt(['#fffdf4', '#ffe9d6', '#ffc6dc', '#cfd6ff'], r * 1.2); return c, np.clip(al, 0, 1) * smooth(1., .85, r), c
S.paint['light'] = light_; S.paint['mote'] = lambda t, x: (lambda g: (mix(np.ones((*t.shape, 3)) * hexc('#ffd9e8'), hexc('#ffffff'), g), g * smooth(1., .8, np.hypot(x, 2 * t - 1)), np.ones((*t.shape, 3)) * hexc('#fff0f6')))(star(x, 2 * t - 1, .75))
def plumeA_(t, x):
    """A soft plume: loose barbs that part at the edges."""
    ax = np.abs(x); q = t * 26 - ax * 7. + 1.2 * nz(t, x, 5, 2, 97); br = .5 + .5 * np.sin(q * TAU); c = rampt(['#ffffff', '#fff6f6', '#ffe3ea', '#f9c3d6', '#e7a9d8'], t); c = c * (1 - .12 * br)[..., None]; c = mix(c, hexc('#ffffff'), np.exp(-(x / .05) ** 2) * .8); al = np.clip(smooth(1., .30, ax + .55 * br * smooth(.25, 1., ax)) * 1.35, 0, 1) * smooth(1., .93, t + .06 * br); return c, np.maximum(al, np.exp(-(x / .05) ** 2) * smooth(1., .95, t)), c * .16
S.paint['plume'] = plumeA_; S.paint['ray'] = lambda t, x: (rampt(['#fff6ec', '#ffd6e6', '#cfe0ff'], np.abs(x)), np.clip(np.exp(-(x / .30) ** 2) * .55 * smooth(0, .15, t) * smooth(1., .35, t), 0, 1), rampt(['#fff6ec', '#ffd6e6', '#cfe0ff'], np.abs(x)) * .8)
# ================================================================ the wings, raised and curved in towards each other. Seen from the side their edge is half a heart that lies on the water: cleft at the breast, point at the tail
zy = lambda z, y, x=0.: V(x, WL + y, z)
arm = even(catmull([zy(.06, .12), zy(.30, .32), zy(.475, .66), zy(.46, 1.00), zy(.25, 1.25), zy(-.08, 1.30)], 200), 121)
def belly(C, fl=1):
    """How far the wing stands out from the middle: round like a hand that holds something, the top leaning in. fl = -1: the same wing in the mirror."""
    C = C.copy(); q = np.clip((C[:, 1] - WL) / 1.29, 0, 1); C[:, 0] = (.175 * (1 - .35 * q) + .23 * np.sin(np.pi * np.clip(q * .86 + .04, 0, 1))) * (.05 + .95 * smooth(-1.54, -.62, C[:, 2])); return C
def vane(u, n=40):
    """Middle line of feather u: 0 the innermost by the shoulder, 1 the outermost, which is the outline of the heart."""
    k = u ** 1.15; r = arm[int(round(lerp(.12, 1., u) * 120))] * V(0, 1, 1); tip = lerp(zy(-.50, .12), zy(-1.52, .004), u ** .8); c1 = r + lerp(V(0, .0, -.20), V(0, .0, -.50), k); c2 = tip + lerp(V(0, .06, .20), V(0, .47, .42), k); return belly(even(bezier(r, c1, c2, tip, n), n))
def outw(C): d = unit3(C * V(1, 0, 0) + V(.20, .10, 0)); q = (C[:, 1:2] - WL) / 1.29; return unit3(np.c_[np.ones(len(C)), .75 * q[:, 0] - .10, 0 * q[:, 0]])
FL = lambda P: P * V(1, -1, 1) + V(0, 2 * WL, 0)
wbone = lambda u: 'waR' if u < .34 else 'wbR' if u < .68 else 'wcR'
for n_, p_, j in (('wa', 'chest', 0), ('wb', 'waR', 45), ('wc', 'wbR', 84)): K.pair(n_, p_[:-1] if p_ != 'chest' else p_, belly(arm)[j])
B('veil0', 'spine', [0, WL, 0])
for n_, p_, j in (('veila', 'veil0', 0), ('veilb', 'veilaR', 45), ('veilc', 'veilbR', 84)): K.pair(n_, p_[:-1] if p_[-1] == 'R' else p_, FL(belly(arm)[j:j + 1])[0])
wbone = lambda u: [(q, float(w[0])) for q, w in hats(['waR', 'wbR', 'wcR'], np.array([float(u)]), [0, .30, .66], .12)]
gbone = lambda u: [('veil' + q[1:], w) for q, w in wbone(u)]; ub = lambda u: (u - .12) / .88 if u > .12 else 0
NQ = 21
for i in range(NQ):
    u = i / (NQ - 1); C = vane(u); Ck = even(C, 17); w = lerp(.060, .078, u); nn = outw(Ck); S.ribbon(f'p{min(4, int(u * 4.999))}', Ck, nn, ('quill', w * 1.10), wbone(u), cup=-.06, twist=.06, k=5, mirror=True)
for i in range(16):
    u = i / 15; C = vane(u); Ck = FL(even(C, 17)); nn = outw(even(C, 17)) * V(1, -1, 1); S.ribbon(f'g{i % 2}', Ck, nn, ('quill', lerp(.072, .092, u)), gbone(u), cup=-.14, twist=.20, k=5, mirror=True, off=.0012 * (16 - i))
ad = belly(arm); aO = outw(ad); aT = unit3(np.gradient(ad, axis=0)); aF = unit3(np.cross(aT, aO)); aF = aF * np.sign((aF * V(0, .3, 1)).sum(1).mean())
ar = lambda u: lerp(.034, .013, u); jit = np.random.default_rng(12)
def tile(pic, C, nn, w, wt, roll, of, m=7, k=3, t=(0, 1)): S.ribbon(pic, C, nn, ('even', w * .96), wt, cup=-.05, twist=np.full(m, roll), k=k, mirror=True, off=of, t=t)
for sd in (1, -1):      # rows of rounded feathers on both faces, each lies over the next like roof tiles, and as light in the mirror
    for row, (n, f0, f1, w, of) in enumerate(((27, .02, .56, .070, .007), (28, .01, .40, .064, .012), (30, .0, .265, .058, .017))):
        for i in range(n):
            u = lerp(.05, 1., np.clip((i + (.5 if row % 2 else .1)) / n * 1.02, 0, 1)); C = vane(u); L = f1 * (1.12 - .30 * u) * jit.uniform(.94, 1.07); Ck = even(C, 7, f0, L); nn = outw(Ck); pic = 'c' + str((6, 7, 3)[row] if u + jit.uniform(-.16, .16) > .55 else (5, 4, 2)[row]); tile(pic, Ck, nn * sd, w * jit.uniform(.95, 1.06), wbone(u), .055 * sd, of + .0012 * (i % 2))
for k in range(12): j0 = k * 10; u = (j0 + 5) / 120; S.tube('c1', even(ad[j0:j0 + 11], 4), np.linspace(ar(j0 / 120), ar((j0 + 10) / 120), 4), wbone(ub(u)), up=(1, 0, 0), seg=8, mirror=True)
for sd in (1, -1):      # three rows of small round coverts are laid round the front edge and hide the arm
    for row, (n, a0, a1, ln, of) in enumerate(((44, 1.10, 1.75, .125, .017), (48, .45, 1.65, .082, .013), (52, -.35, 1.45, .040, .009))):
        for i in range(n):
            u = np.clip((i + .5 * (row % 2)) / (n - .5), 0, 1) * .99; fade = smooth(1.0, .62, u); j = int(u * 120); r = ar(u); F, O, T = aF[j], aO[j] * sd, aT[j]; g = np.linspace(a0, a1, 4); P = [ad[j] + (F * np.cos(z) + O * np.sin(z)) * (r + of * lerp(.25, 1., fade) * (.45 + .55 * q / 3)) + T * .010 * q for q, z in enumerate(g)]; e = P[-1]; dr = unit(-F + T * .35); ll = ln * lerp(.30, 1.08, fade) * jit.uniform(.9, 1.1); P += [e + dr * ll * .5 + O * .001, e + dr * ll - O * .009]; C = even(np.array(P), 5); N = np.array([F * np.cos(z) + O * np.sin(z) for z in np.interp(np.linspace(0, 1, 5), [0, .55, 1], [a0, a1, 1.57])]); S.ribbon(('c1', 'c0', 'c0')[row], C, N, ('even', lerp(.036, .024, u)), wbone(ub(u)), cup=-.10, twist=np.full(5, .10 * sd), k=3, mirror=True)
for i in range(26):     # the same edge in the mirror, only breath of light without any line
    u = i / 25 * .97; j = int(u * 120); F, O, T = aF[j], aO[j], aT[j]; P = np.array([ad[j] + F * lerp(.050, -.30, q) + O * .010 + T * .03 * q for q in np.linspace(0, 1, 6)]); S.ribbon('gline', FL(P), O * V(1, -1, 1), ('even', .105), gbone(ub(u)), cup=-.1, k=3, mirror=True)
# ================================================================ the other swan: breast against breast, and she looks up out of the water
gb = [V(0, WL - .002, -.06), V(0, WL - .07, -.05), V(0, WL - .15, -.03), V(0, WL - .22, .0), V(0, WL - .26, .02)]; a = np.linspace(-PI, PI, 25); P = np.stack([c + np.stack([.235 * q * np.sin(a), 0 * a, .46 * q * np.cos(a)], 1) for c, q in zip(np.array(gb), (1., .96, .78, .48, .02))]); S.sheet('gbody', P, unit3(np.stack([np.sin(a) * 1.6, 0 * a - .5, np.cos(a)], 1))[None], np.linspace(0, .8, 5)[:, None], (a / PI)[None], 'veil0')
GN = even(catmull([V(0, WL - .12, .22), V(0, WL - .22, .48), V(0, WL - .40, .72), V(0, WL - .62, .745), V(0, WL - .83, .645), V(0, WL - 1.01, .655), V(0, WL - 1.085, .80), V(0, WL - 1.045, .93), V(0, WL - .985, 1.04)], 200), 48); gt = np.linspace(0, 1, 48)
GR = pch([0, .15, .35, .55, .70, .765, .815, .86, .885, .93, .97, 1.], [.120, .100, .078, .064, .066, .090, .104, .080, .054, .038, .026, .004])(gt); B('veil3', 'veil0', GN[4]); B('veil4', 'veil3', GN[24]); S.tube('ghost', GN, GR, hats(['veil0', 'veil3', 'veil4'], gt, [0, .15, .5]), up=np.cross(V(1, 0, 0), unit3(np.gradient(GN, axis=0))), seg=18)
# ================================================================ the mirror: still water that closes round her like a long leaf, leaves the point of the heart and pours after her as a train
TP = even(catmull([zy(1.16, .0), zy(.66, .0), zy(.0, .0), zy(-.70, .0), zy(-1.36, -.005, .0), zy(-1.72, -.05, .10), zy(-1.98, -.21, .34), zy(-1.96, -.46, .62), zy(-1.68, -.68, .76), zy(-1.28, -.80, .76), zy(-.92, -.80, .66), zy(-.66, -.72, .54)], 400), 110); tu = np.linspace(0, 1, 110)
B('ring0', 'spine', zy(0, 0)); bn_ = 'veil5 veil6 veil7 veil8'.split(); pr = 'tail0'
for q, k in zip(bn_, (50, 64, 80, 95)): B(q, pr, TP[k]); pr = q
tw = lambda u: hats(['ring0'] + bn_, np.asarray(u, float), [0, .44, .58, .72, .86], .06)
zt = np.linalg.norm(np.diff(TP, axis=0), axis=1).sum(); print('train', zt); TW = pch([0, .03, .10, .20, .32, .43, .55, .72, .90, 1], [.01, .20, .40, .47, .36, .20, .22, .25, .17, .04])(tu)
TT = unit3(np.gradient(TP, axis=0)); TNn = unit3(V(0, 1, 0) - TT * TT[:, 1:2] + .75 * smooth(.45, .62, tu)[:, None] * V(.85, 0, .15)); [S.ribbon('train', TP + TNn * o_ + np.cross(TT, TNn) * (o2 * TW[:, None]), TNn, TW * f_, tw(tu), cup=.12, wave=w_ , freq=fr, ph=ph, k=9) for o_, o2, f_, w_, fr, ph in ((0., 0., 1., .16, 30, 0.), (.022, .22, .72, .34, 41, 2.), (-.020, -.24, .66, .30, 37, 4.))]; TS = np.cross(TT, TNn); TS = unit3(TS); rg = np.random.default_rng(4)
def on_train(u, s): j = int(u * 109); return TP[j] + TS[j] * s * TW[j] + TNn[j] * .012, unit(TNn[j]), [(q, float(w[0])) for q, w in tw(np.array([u]))]
def pad(p, n, r, wt, k0): R = align(unit(n)); a = np.linspace(.30, TAU - .30, 23); lob = (.86 + .14 * np.cos(a - np.pi) + .05 * np.sin(a * 3 + k0) + .10 * np.exp(-((np.abs(np.abs(a - np.pi) - 2.5)) / .4) ** 2)); a = a + k0; q = np.linspace(0, 1, 4)[:, None]; d = R[:, 0] * np.cos(a)[None, :, None] + R[:, 2] * np.sin(a)[None, :, None]; P = p + d * (q * r * lob)[..., None] + R[:, 1] * (r * (.30 * q ** 3 + .09 * np.sin(a * 4 + k0) * q ** 2))[..., None]; S.sheet('pad', P, np.tile(R[:, 1], (4, 23, 1)), .5 + .5 * q * np.sin(a)[None], q * np.cos(a)[None], wt)
for i, (u, s_, r, kind) in enumerate(((.455, .05, .085, .15), (.51, -.45, .070, 'p'), (.545, .40, .050, .1), (.585, -.30, .115, .45), (.625, .50, .080, 'p'), (.665, .0, .170, 1.), (.725, .55, .055, .5), (.745, -.50, .072, 'p'), (.79, .05, .115, .9), (.85, -.35, .055, .8), (.895, .20, .075, 1.))):   # they open on the way: buds at the tail, wide flowers behind
    p, n, wt = on_train(u, s_)
    if kind == 'p': pad(p, unit(n + V(.12 * np.sin(i * 2.), .1, .15 * np.cos(i))), r, wt, i * 1.7)
    else: cl = .85 * (1 - kind); S.flower(p, unit(n + V(.35, .25, .1)), r, wt, k0=i * .7, rows=((8, 1., .30 + cl), (7, .86, .72 + .6 * cl), (5, .62, 1.05 + .35 * cl)))
# ================================================================ the lily of light where the two breasts meet, and her gown
LC = V(.0, WL + .015, .84); B('orb0', 'ring0', LC + V(0, .05, 0)); S.flower(LC, V(.30, 1, .15), .20, 'orb0', rows=((9, 1., .24), (8, .90, .60), (7, .72, .92)), w=.25); S.flower(LC - V(0, .03, 0), V(.30, -1, .15), .19, 'orb0', pic='glily', rows=((9, 1., .30), (8, .88, .75), (6, .65, 1.1))); S.card('light', LC + V(.10, .08, .02), .42, 'orb0', dirs=((.93, .1, .37),))
for i in range(44):                    # gown: petals of feather round the water line, longer towards the tail
    a = lerp(.15, PI - .10, (i % 22 + (.5 if i >= 22 else 0)) / 21.5); row = i // 22; d = V(np.sin(a), 0, np.cos(a)); o = V(0, WL + .16 + .05 * row, lerp(.22, -.34, a / PI)); p, n = K.hit(o, unit(d + V(0, -.10 + .28 * row, 0)), .7); g = unit(V(.35 * np.sin(a), -.42 + .20 * row + .45 * smooth(1.6, 3.0, a), -1. + 1.1 * smooth(1.2, .2, a) * 0)); g = unit(g - n * (g @ n) * .8); L = lerp(.20, .40, smooth(.3, 2.6, a)) * (1 - .15 * row); C = catmull([p - g * .03 - n * .01, p + g * L * .4 + n * .018, p + g * L * .8 + n * .022, p + g * L + n * .026 + V(0, .008, 0)], 9); C[:, 1] = np.maximum(C[:, 1], WL + .012); S.ribbon(('c5', 'c4')[row], C, n, ('even', .066), 'chest' if a < 1.2 else 'spine' if a < 2.2 else 'hips', cup=-.22, k=4, mirror=True)
for i in range(9):                     # tail: a small open fan that points up
    s_ = i / 8 * 2 - 1; d = unit(V(.55 * s_, .50 - .10 * abs(s_), -.80)); p = V(.055 * s_, WL + .275, -.58); C = catmull([p, p + d * .16, p + d * .30 + V(0, .03, 0), p + d * .40 + V(0, .085, 0)], 9); S.ribbon('p1' if i % 2 else 'p2', C, V(0, 1, .6), ('quill', .058), 'tail0', cup=.1, k=5)
from forge import grads, field
DN = unit3(grads(K.base, DP)); DF = unit3(_flow(DP, DN)); DF = unit3(DF - DN * (DF * DN).sum(1, keepdims=True)); DH, DU = _hd(DP), _u(DP); rd = np.random.default_rng(8); DW = smooth(1.45, .80, np.linalg.norm((DP - h(0, .01, -.01)) / V(.125, .125, .165), axis=1)); NW = hats(['chest', 'neck', 'neck1', 'neck2'], DU, [0, .14, .45, .76], .07); dw = lambda i: [('head', float(DW[i]))] + [(q, float(w[i] * (1 - DW[i]))) for q, w in NW if w[i] > 1e-3]
def onskin(P, z): N = unit3(grads(K.base, P)); P = P - N * field(K.base, P)[:, None]; N = unit3(grads(K.base, P)); return P - N * field(K.base, P)[:, None] + N * z, N
DL = _ln(DP, DN) * rd.uniform(.94, 1.08, len(DP)); DF = unit3(DF + np.cross(DN, DF) * rd.normal(0, .045, len(DP))[:, None]); D3 = [onskin(DP + DF * (DL * q)[:, None], z) for q, z in ((0., .0004), (.5, .0014), (1., .0013))]
for i in range(len(DP)): S.ribbon(('d0', 'd0', 'd1', 'd2')[rd.integers(4)], np.array([q[0][i] for q in D3]), np.array([q[1][i] for q in D3]), np.full(3, DL[i] * .40), dw(i), cup=-.10, k=3, mirror=True)
# crown: soft plumes that lie back in the wind
for i, (s_, L, a) in enumerate(((0, .36, 1.05), (.45, .33, .98), (-.45, .33, .98), (.9, .28, .84), (-.9, .28, .84), (.25, .24, 1.22), (-.25, .24, 1.22))):
    p, n = K.hit(h(0, .02, -.035), V(.30 * s_, 1., -.42 - .10 * abs(s_)), .4); d = unit(V(.26 * s_, np.sin(a), -np.cos(a))); C = catmull([p - d * .015, p + d * L * .35 + V(0, .012, 0), p + d * L * .70 + V(.02 * s_, .002, -.02), p + d * L + V(.05 * s_, -.045, -.05)], 12)
    for q in (0, 1): S.ribbon('plume', C, V(1., .1, .25 * (1 if q else -1) + .5 * s_) if q else V(.25 * s_, .4, 1), ('quill', .046), 'head', cup=.2, k=5)
# motes that rise along the edge of the heart, above and below
VO = vane(1.)
for i in range(24): u = (i * .618) % 1; p = VO[int(u * 39)] if i % 3 else ad[int(u * 120)]; p = p + V(0, .05 + .06 * rg.random(), 0) + V(*rg.normal(0, .03, 3)); p = FL(p) if i % 2 else p; S.card('mote', p, (.018, .026, .020, .038)[i % 4], 'veil0' if i % 2 else 'spine', dirs=((.93, .1, .37), (.37, .1, -.93)))
# ================================================================ the coat
nT = cKDTree(nl)
def m_water(A, N, q, P):
    """The light of the mirror climbs into her from below."""
    w = noise3(P * V(1, 2.2, 1), 5., 3) - .5; s_ = np.clip((P[:, 1] - WL) / .34 + .35 * w + .25 * np.clip(N[:, 1], 0, 1), 0, 1); return smooth(1., .1, s_) * .95, ramp(['#a9d2fb', '#d3e4ff', '#f6ecf8', '#fffafa'], s_), .30 * smooth(.6, 0., s_)
def m_blush(A, N, q, P): d, j = nT.query(P); u = j / 79.; return .55 * smooth(.02, .20, u) * smooth(.62, .34, u) * smooth(-.2, .7, N[:, 2]), '#ffd3e0', .03
def m_mask(A, N, q, P):
    """The bare dark skin of a swan between bill and eye, ends in a point at the corner of the eye."""
    Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; C = catmull([V(.022, .018, .150), V(.058, .022, .110), V(.084, .024, .082), V(.094, .024, .064)], 200); d, j = cKDTree(C).query(Q); t = j / 199.; w = np.interp(t, [0, .3, .6, .85, 1], [.034, .034, .026, .014, .002]); fr = smooth(.112, .124, q[:, 2] - .30 * np.abs(q[:, 1] - .0)); return np.maximum(smooth(1.12, .88, d / w), fr), PLUM, 0.
K.coat('#fbfaff', '#ffffff', '#f3f5ff', 'feather', .030, .22, tone=.03, gap=.10, mouthc='#5a2a4c', marks=[m_blush, m_water, m_mask, K.m_dots('#ffd9a0', [(.0, .098, .100)], [.010], .5, head=True)])
# ================================================================ pose: the neck turns, only the neck; she looks at you over the lily
K.pose = dict(hips=[0, 0, -.17], neck=[0, .12, 0], neck1=[0, .20, 0], neck2=[0, .20, 0], head=[.08, .22, .03], veil3=[0, .15, 0], veil4=[0, .25, 0]); K.lift = .22
from wonder import wonder
S.install(); wonder(K, power='orb0', reach=.30)
K.save(tris=20000)
