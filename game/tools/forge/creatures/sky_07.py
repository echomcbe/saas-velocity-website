# PAUSED in its second round (the accepted first version is still what is packed). DONE: smaller soft eye, wet ink at the shoulders, golden coast going on through the air (material "coast", bones veil1, veil2), a ship on its own bone "ship", feathers over the root of the bill, pose more open to the viewer, foldMove .35.
# NEXT: look at the full build (W/sky_07_b/hero.png, face.png; build with DIR=sky_07_b): ship readable? coast looks like a coast and not like lightning? then W/try.sh, preview, final.
"""SKY 7. ALBATLAS, the bird the oldest sea chart was drawn from. Size 8 m.
Power: the growing edge of the map, beyond its wingtips in the open air, where a golden point still draws the coast, Long Wing / Low Pass.

One idea: it has flown round the whole world, and its wings remember. Their skin is a living sea chart, coasts, shoals and the dotted line of its own way; towards the tips the chart runs out into blank white, and there it is still being drawn.
Real animal, still readable at once: an albatross, by the longest and narrowest wings of all, the heavy hooked bill and the small dark eye under its brow.
What cannot be: the coast does not end at the wingtip. It is drawn on into the empty air, a drop of light at its end, and on the chart of the right wing a small ship is sailing.
The whole bird is made of it: the blue of its back is the ink the chart was drawn with, and at the shoulders it still runs, wet, into the paper.
Motif: the line. Big: wings. Medium: bill, mantle. Small: the coasts.
Colour: 60 sail white, 25 slate and ink blue, 10 parchment, 5 amber gold, the only thing that shines."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from skykit2 import *
from chicks import Bird, legs
from fairykit2 import lid_line
import darkkit as dk
from forge import field, grads
K = Sky('sky_07'); b = K.b; B = b.bone
def beakart(P, t, x, c, e):
    q = (P - K.hc) / K.H; y, z = q[:, 1], q[:, 2]; o = ramp(['#e29a7e', '#eab08a', '#f2c890', '#f6d8a4'], np.clip((z - .09) / .26 + .22 * (noise3(P * np.array([1, 1, .25]), 38., 3) - .5), 0, 1)); o = mix(o, hexc('#f8e4c4'), .45 * smooth(.012, .040, y) * smooth(.34, .28, z)); nail = smooth(.362, .374, z + .35 * (y + .02)); o = mix(o, ramp(['#d99a62', '#b9713f'], np.clip((.02 - y) / .09, 0, 1)), .85 * nail)
    for d in (y - np.interp(z, [.08, .20, .30, .38], [.020, .012, -.002, -.010]), (z + .35 * (y + .02) - .368) * 1.): o = mix(o, hexc('#8d4a3a'), .75 * smooth(.0026, .0009, np.abs(d)) * smooth(.105, .15, z) * smooth(.40, .37, z))
    o = mix(o, hexc('#f3e6da'), .9 * smooth(.200, .130, z + .02 * np.sin(y * 260))); return o, o * .03
def beak2art(P, t, x, c, e): o, l = beakart(P + np.array([0, .16, 0]) * K.H, t, x, c, e); return mix(o, hexc('#d58a6a'), .35), l
# ---- the chart: drawn like a real one on four sheets (above and below, right and left), 1 mm to the pixel, and every feather paints its piece of it
UW, ZT, ZB = 2.74, .27, -.57; EL, WR = V(.86, .543, .085), V(1.58, .547, .180); SH = V(.135, .505, .185)
LEAD = catmull([SH, V(.48, .529, .150), EL + Z_ * .03, V(1.22, .547, .165), WR + Z_ * .03, V(1.96, .527, .125), V(2.32, .485, -.06), V(2.60, .430, -.33)], 500); LX = LEAD[:, 0]; lead = lambda x: np.array([np.interp(x, LX, LEAD[:, k]) for k in range(3)])
mid = lambda u, k=.20: np.interp(u, LX, LEAD[:, 2]) - k * np.interp(u, [0, 1.6, 2.3, 2.6], [1.05, 1., .80, .5])
NEWC = [(u, float(mid(u, .19)) + .046 * np.sin(8.5 * u + 1.) + .017 * np.sin(29 * u) + .006 * np.sin(71 * u)) for u in np.linspace(1.36, 2.56, 240)]      # the coast that is being drawn just now
AIR = [V(2.42, .462, -.330), V(2.66, .432, -.52), V(2.90, .425, -.86), V(3.00, .450, -1.30), V(2.86, .500, -1.78), V(2.52, .560, -2.15)]; AW = .30; AEND = .90      # and its way on through the empty air: middle line, half width, where the pen is now
shore = lambda t: (.24 * np.sin(8.2 * t + .5) + .17 * np.sin(23 * t + 1. + 1.1 * np.sin(17 * t)) + .10 * np.sin(51 * t + 1.6 * np.sin(29 * t)) + .035 * np.sin(131 * t + 2 * np.sin(61 * t))) * smooth(.0, .16, t) * (1 - .35 * smooth(.75, .95, t))
def airframe(t): C = paths(AIR, t); T = unit3(np.gradient(C, axis=0)) if len(C) > 1 else None; D = unit3(np.cross(T, V(.25, 1., .1))); return C, T, D, np.cross(D, T)
_t = np.linspace(0, 1, 401); _C, _, _D, _ = airframe(_t); _i = int(AEND * 400); PEN = _C[_i] + _D[_i] * AW * float(shore(np.array([AEND]))[0])
route = lambda u: mid(u, .17) + .055 * np.sin(u * 4.1 + .6)
from PIL import ImageDraw, ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter
def sheet(sd, flip, night):
    """RGB and light of one sheet. flip: the wing on which u runs from right to left for whoever looks at it, so that ship and numbers are not mirrored."""
    M = 2000; w_, h_ = int(UW * M), int((ZT - ZB) * M); g = np.random.default_rng(int(sd * 10)); X = (lambda u: (UW - u) * M) if flip else (lambda u: u * M); pt = lambda u, z: (float(X(u)), float((ZT - z) * M)); L = {k: Image.new('L', (w_, h_), 0) for k in ('ink', 'fine', 'red', 'gold', 'none')}; D = {k: ImageDraw.Draw(q) for k, q in L.items()}; fade = lambda u, a0, a1: float(np.clip((a1 - u) / (a1 - a0), 0, 1))
    def ln(k, P, w, a=255): D[k].line([pt(*q) for q in P], fill=int(a), width=max(1, int(w * M)), joint='curve')
    def dot(k, u, z, r, a=255): x, y = pt(u, z); D[k].ellipse([x - r * M, y - r * M, x + r * M, y + r * M], fill=int(a))
    def art(k, u, z, size, strokes, w, a=255):      # a little pen drawing in its own upright frame, never mirrored
        x, y = pt(u, z)
        for q in strokes: D[k].line([(x + i * size * M, y - j * size * M) for i, j in q], fill=int(a), width=max(1, int(w * M)), joint='curve')
    def text(u, z, t, a, k='ink'): x, y = pt(u, z); D[k].text((x, y), t, fill=int(a), font=FONT if u < 1.45 else FONT2, anchor='mm')
    FONT, FONT2 = [ImageFont.load_default(size=int(q * M)) for q in (.034, .046)]; H2, W2 = h_ // 4, w_ // 4; uu, zz = np.meshgrid((np.arange(W2) + .5) / 500, ZT - (np.arange(H2) + .5) / 500); n = uu.size; avoid = [(.62, float(mid(.62, .215)), .125), (1.06, float(route(1.06)), .085), (1.37, float(mid(1.37, .23)), .095)]; free = lambda u, z_, r=0.: all(np.hypot(u - q[0], z_ - q[1]) > q[2] + r for q in avoid)
    for u in np.arange(.18, 2.4, .16): ln('fine', [(u + .03 * np.sin(z_ * 3), z_) for z_ in np.linspace(ZT, ZB, 12)], .0030, 190 * fade(u, 1.7, 2.45))      # the net of longitude and latitude
    for z0 in np.arange(-.54, .26, .085):
        for i in range(56): u0, u1 = .1 + i * .042, .1 + (i + 1) * .042; ln('fine', [(u0, z0 + .05 * np.sin(u0 * 1.4)), (u1, z0 + .05 * np.sin(u1 * 1.4))], .0030, 190 * fade(u0, 1.7, 2.45))
    cu, cz, cr = avoid[0]      # the rose of the winds: straight points in two tones inside a fine double ring
    for r in (.86, .93): D['ink'].ellipse([pt(cu, cz)[0] - cr * r * M, pt(cu, cz)[1] - cr * r * M, pt(cu, cz)[0] + cr * r * M, pt(cu, cz)[1] + cr * r * M], outline=235, width=int(.0030 * M))
    x0, y0 = pt(cu, cz)
    for ring_, (r1, wd) in enumerate(((.46, .10), (.66, .14), (.92, .17))):
        for i in range((8, 4, 4)[ring_]):
            b_ = (i + .5) * PI / 4 if ring_ == 0 else i * PI / 2 + (PI / 4 if ring_ == 1 else 0); tp = (x0 + np.sin(b_) * r1 * cr * M, y0 - np.cos(b_) * r1 * cr * M)
            for sg_, k_, v_ in ((-1, 'ink', 245), (1, 'ink', 60)): c_ = b_ + sg_ * PI / 8 * (1 if ring_ else .5); D[k_].polygon([(x0, y0), tp, (x0 + np.sin(c_) * wd * 1.5 * cr * M, y0 - np.cos(c_) * wd * 1.5 * cr * M)], fill=v_, outline=245)
    if not night:
        P = np.c_[uu.ravel(), zz.ravel(), np.full(n, sd)]; q = np.c_[noise3(P + 5., 1.8, 2), noise3(P + 9., 1.8, 2)] - .5; f = noise3(P + np.c_[q * .34, np.zeros(n)], 2.7, 6, .56).reshape(H2, W2); f = f - sum(.16 * np.exp(-(np.hypot(uu - q_[0], zz - q_[1]) / (q_[2] * 1.15)) ** 4) for q_ in avoid) - .30 * smooth(1.42, 1.72, uu); lv = np.quantile(f[(uu > .25) & (uu < 1.45) & (np.abs(zz - mid(uu)) < .17)], .68)
        from scipy.ndimage import distance_transform_edt as edt
        big = np.asarray(Image.fromarray(gaussian_filter(f, .8).astype(np.float32)).resize((w_ // 2, h_ // 2), Image.BICUBIC)); on = big > lv; dl = (edt(on) - edt(~on)) / 1000.; dl = gaussian_filter(dl, .8)      # metres from the coast, + is land
        def dl_at(u, z_): return float(dl[int(np.clip((ZT - z_) * 1000, 0, h_ // 2 - 1)), int(np.clip(u * 1000, 0, w_ // 2 - 1))])
        for i in range(900):      # mountains as an old hand draws them, and little trees
            u, z_ = g.uniform(.2, 1.6), g.uniform(ZB, ZT)
            if dl_at(u, z_) > .024 and all(np.hypot(u - q[0], z_ - q[1]) > .030 for q in avoid[3:]): avoid.append((u, z_, 0.)); art('ink', u, z_, .021, [[(-.6, -.4), (0, .55), (.6, -.4)], [(0, .55), (.10, .1), (.02, -.35)], [(.2, .2), (.24, -.35)], [(.38, -.05), (.40, -.35)]], .0026, 215)
        marks = 0
        for i in range(4000):      # soundings
            u, z_ = g.uniform(.24, 2.30), g.uniform(ZB, ZT); d_ = dl_at(u, z_)
            if d_ < -.024 and abs(z_ - route(u)) > .026 and free(u, z_, .02) and (u < 1.40 or min(np.hypot(u - q[0], z_ - q[1]) for q in NEWC) > .046): avoid.append((u, z_, .034 if u < 1.4 else .052)); text(u, z_, str(int(np.clip(-d_ * 420 * g.uniform(.7, 1.3), 3, 98))), 245 * fade(u, 1.95, 2.45)); marks += 1
        print('soundings', marks)
        su, sz = 1.06, float(route(1.06)); art('ink' if sd != 3.7 else 'none', su, sz, .058, [[(-.95, -.30), (.95, -.30), (.70, -.72), (-.70, -.72), (-.95, -.30)], [(0, -.30), (0, 1.05)], [(-.55, -.30), (-.55, .72)], [(.55, -.30), (.55, .72)], [(.08, .95), (.52, .55), (.08, .05), (-.02, .95)], [(-.48, .66), (-.08, .34), (-.48, -.10), (-.55, .66)], [(.62, .64), (.98, .32), (.62, -.10)], [(0, 1.05), (-.30, 1.0)], [(-1.2, -.86), (-.8, -.76), (-.4, -.88), (0, -.76), (.4, -.88), (.8, -.76), (1.2, -.86)]], .0036)
        mu, mz = 1.37, float(mid(1.37, .23)); arc = lambda x, r, h0=0.: [(x + r * np.cos(b_), h0 + r * 1.25 * np.sin(b_)) for b_ in np.linspace(PI, 0, 14)]; art('ink', mu, mz, .070, [arc(-.72, .26), arc(-.72, .13), arc(-.12, .32), arc(-.12, .17), [(.34, 0), (.42, .45), (.62, .74), (.90, .72), (1.10, .56), (.84, .52), (.70, .36), (.62, 0)], [(.62, .74), (.56, .92), (.72, .80)], [(-1.02, 0), (-1.20, .30), (-1.36, .34), (-1.22, .16)], [(-1.4, -.10), (-1., -.02), (-.6, -.12), (-.2, -.02), (.2, -.12), (.6, -.02), (1.1, -.12)]], .0036)      # the sea serpent
        for i in range(48): u0 = .26 + i * .040; ln('red', [(u0, float(route(u0))), (u0 + .022, float(route(u0 + .022)))], .0070, 255 * fade(u0, 1.85, 2.25) * (abs(u0 - 1.05) > .085))
    else:      # below: the chart of the night sky that it steers by
        S_ = []
        for i in range(5000):
            u, z_ = g.uniform(.24, 2.10), g.uniform(ZB, ZT)
            if abs(z_ - mid(u, .18)) < .16 and free(u, z_, -.01) and all(np.hypot(u - q[0], z_ - q[1]) > .072 for q in S_): S_.append((u, z_))
        for i, (u, z_) in enumerate(S_):
            r = g.choice([.0050, .0075, .0120], p=[.5, .35, .15]); dot('ink', u, z_, r, 255 * fade(u, 1.7, 2.3))
            if i % 9 < 6:
                q = sorted(S_, key=lambda q_: np.hypot(q_[0] - u, q_[1] - z_))[1 + (i % 2)]
                if np.hypot(q[0] - u, q[1] - z_) < .15: ln('ink', [(u, z_), q], .0030, 170 * fade(u, 1.6, 2.1))
        for u, z_ in zip(g.uniform(.2, 2.2, 700), g.uniform(ZB, ZT, 700)): dot('ink', u, z_, g.uniform(.0012, .0026), 170 * fade(u, 1.6, 2.4))
        for r in (.55, .80, 1.12, 1.50): ln('fine', [(.62 + r * np.cos(b_), .55 - r * np.sin(b_)) for b_ in np.linspace(.2, PI - .2, 90)], .0032, 190)
    N_ = len(NEWC); cu_ = np.linspace(0, 1, N_)      # the new coast: ink that is dry, then a line of light up to the point
    for i in range(N_ - 1): ln('ink', NEWC[i:i + 2], .0110, 255 * float(smooth(.0, .06, cu_[i]) * smooth(.52, .34, cu_[i]))); ln('gold', NEWC[i:i + 2], .0100 + .0060 * cu_[i], 255 * float(smooth(.30, .56, cu_[i])))
    for o_, a_ in ((.020, 230), (.037, 170), (.056, 120)):
        for i in range(int(N_ * .62)): ln('fine' if not night else 'ink', [(NEWC[i][0], NEWC[i][1] - o_), (NEWC[i + 1][0], NEWC[i + 1][1] - o_)], .0028, a_ * 1.4 * float(smooth(.62, .30, cu_[i])))
    A = {k: np.asarray(q.resize((w_ // 2, h_ // 2), Image.LANCZOS), np.float32) / 255 for k, q in L.items()}; hal = np.clip(gaussian_filter(A['gold'], 11) * 1.6 + gaussian_filter(A['gold'], 30) * 2.0, 0, 1); hh, ww = A['ink'].shape; u1 = (np.arange(ww) + .5) / 1000; u1 = (UW - u1) if flip else u1; U1 = np.tile(u1, (hh, 1)); z1 = ZT - (np.arange(hh) + .5) / 1000; Z1 = np.tile(z1[:, None], (1, ww)); fl = lambda q: q[:, ::-1] if flip else q; no = np.asarray(Image.fromarray(noise3(np.c_[uu.ravel(), zz.ravel(), np.full(n, sd + 3.)], 3.2, 4).reshape(H2, W2).astype(np.float32)).resize((ww, hh), Image.BILINEAR)); mx = lambda c, col, k: c * (1 - k[..., None]) + np.asarray(hexc(col), np.float32) * k[..., None]; ga = lambda cs, t: ramp(cs, np.clip(t, 0, 1).ravel()).reshape(*t.shape, 3).astype(np.float32)
    if not night:
        c = ga(['#efdcb6', '#f3e6cb', '#f1ebdd', '#eeeae2'], U1 / 2.1 + .5 * (no - .5)); dl = fl(dl); ws = smooth(1.75, 1.25, U1 + .8 * (no - .5)); sea = dl < 0
        c = mx(c, '#7fb6d0', .80 * ws * sea * smooth(.050, .0, -dl)); c = mx(c, '#b9d8df', .45 * ws * sea * smooth(.13, .03, -dl)); c = mx(c, '#ecc98a', .62 * ws * ~sea * (.6 + .8 * (no - .3))); c = mx(c, '#c48d4e', .55 * ws * ~sea * smooth(.020, .0, dl)); hat = smooth(.36, .20, np.abs(((U1 + Z1 * .6) / .0075) % 1 - .5)); c = mx(c, '#7a5230', .55 * ws * ~sea * hat * smooth(.016, .004, dl))
        c = mx(c, '#a98455', .62 * A['fine'])
        for o_, w1, k in ((.012, .0013, .55), (.024, .0012, .38)): c = mx(c, '#2f5f88', k * ws * smooth(1.4, .5, np.abs(dl + o_) / w1))
        k = smooth(1.35, .6, np.abs(dl) / .0026) * smooth(1.75, 1.45, U1); c = mx(c, '#1b2f55', k); c = mx(c, '#1b2f55', A['ink'] * .95); c = mx(c, '#cf4526', A['red']); lit = np.zeros_like(U1)
        c = mx(c, '#ffd58a', .45 * hal); c = mx(c, '#eb9a12', A['gold']); lit = .55 * A['gold'] + .16 * hal
    else:
        c = ga(['#1d2f58', '#24407a', '#3d62a4', '#8fb0dc', '#c4d8f0'], (U1 - .2) / 2.2 + .35 * (no - .5)); c = mx(c, '#7fa6dc', .55 * A['fine']); c = mx(c, '#fff1cf', A['ink']); c = mx(c, '#ffe0a0', .5 * hal); c = mx(c, '#ffab30', A['gold']); lit = 1.5 * A['gold'] + .42 * hal
        lit = lit + .45 * A['ink']
    return np.dstack([c, lit]).astype(np.float32), flip
SHEETS = {}
def chart(P, night=False):
    """Colour, light at points of the wing."""
    o = np.zeros((len(P), 4))
    for right in (True, False):
        m = (P[:, 0] >= 0) == right
        if not m.any(): continue
        key = (right, night)
        if key not in SHEETS: SHEETS[key] = sheet({(True, False): 3.7, (False, False): 11.2, (True, True): 5.1, (False, True): 8.3}[key], right != night, night)
        I, fl_ = SHEETS[key]; u = np.abs(P[m, 0]); xx = ((UW - u) if fl_ else u) * 1000 - .5; yy = (ZT - P[m, 2]) * 1000 - .5; o[m] = np.stack([map_coordinates(I[..., k], [yy, xx], order=1, mode='nearest') for k in range(4)], 1)
    return o[:, :3], o[:, 3]
GOLD = hexc('#ffb82e')
def wet(P):      # the ink of the back, still wet: it runs out along the feathers in tongues and leaves a dark rim where it stopped. -> how much ink, the rim
    a = np.abs(P[:, 0]); q = np.c_[a * 1.2, P[:, 2] * 3.4, np.sign(P[:, 0]) * 3.]; n = noise3(q + 7., 2.2, 4) - .5; f = noise3(np.c_[a * 2.5, P[:, 2] * 13., np.sign(P[:, 0]) * 5.] + 3., 1.6, 4) - .5; d = .53 + .85 * n + .60 * f - a      # > 0: ink
    return d, smooth(-.02, .16, d), np.exp(-((d - .012) / .016) ** 2)
def ink(o, P, t, x):
    d, k, rim = wet(P); c = ramp(['#8fc0dc', '#5d93c2', '#3a669c', '#41597c', '#566b8a'], np.clip(d / .42, 0, 1)); c = c * (.88 + .22 * np.clip(t, 0, 1))[:, None]; o = mix(o, hexc('#9ecbe0'), .55 * smooth(-.16, .0, d)); o = mix(o, c, np.clip(.72 * k + .28 * smooth(.10, .30, d), 0, 1)); return mix(o, hexc('#1f3a68'), .70 * rim), k
def curves(P, o, lo, hi, amt):      # the lines of depth go on over the whole body
    q = noise3(P * V(1., .8, .8) + 4., 5.2, 3); g = np.abs(((q * 11) % 1) - .5); return mix(o, ramp([lo, hi], smooth(.4, .6, q)), amt * smooth(.13, .05, g))
def wingart(P, t, x, c, e, night=False):      # flight feathers: the chart, a clean slate hem behind
    o, l = chart(P, night); o, wk = (o, l * 0) if night else ink(o, P, t, x); l = l * (1 - wk); tip = smooth(.885, .905, t) * smooth(1.85, 1.45, np.abs(P[:, 0])); o = mix(o, ramp(['#4a607f', '#34486a'], t), tip); o = o * (1 - .12 * smooth(.88, 1., x) - .07 * np.exp(-(x / .05) ** 2))[:, None]; return o, GOLD * (l * (1 - tip))[:, None] + o * (.22 if night else .05)
def covart(P, t, x, c, e): o, l = chart(P); o = o * (1 - .09 * smooth(.84, 1., np.maximum(x, smooth(.88, 1., t))))[:, None]; o, k = ink(o, P, t, x); return o, GOLD * (l * (1 - k))[:, None] + o * .05
def uwingart(*a): return wingart(*a, night=True)
def ucovart(P, t, x, c, e): o, l = chart(P, True); o = o * (1 - .09 * smooth(.84, 1., np.maximum(x, smooth(.88, 1., t))))[:, None]; return o, GOLD * l[:, None] + o * .22
def edgeart(P, t, x, c, e):      # the front edge: mantle blue at the shoulder, bare paper at the tip
    a = np.abs(P[:, 0]); up = np.clip(.30 + .55 * t + .15 * x, 0, 1); o = mix(ramp(['#40536f', '#5a7090', '#8a9db6'], up), ramp(['#dfe4e8', '#f6f4ee', '#ffffff'], up), smooth(1.45, 2.05, a + .10 * (t - .5))); return o, o * .05
def shade(P):      # the soft grey shadow in front of and above the eye
    e = K.ball_; D = P * np.array([1., 1, 1]); D[:, 0] = np.abs(D[:, 0]); D = D - e['c']; X, Y = D @ e['u'] / e['z'], D @ e['v'] / e['z']; f_ = np.sign(e['u'][2]); X = X * f_; r = np.hypot((X - .30) / 1.35, (Y - .22) / 1.0); return .34 * smooth(2.3, .7, r) * (D @ e['d'] > 0)
def headart(P, t, x, c, e):      # white face, and the captain's cap: a slate crown with a dark peak drawn down over the eye
    q = (P - K.hc) / K.H; y, z = q[:, 1], q[:, 2]; ln = np.interp(z, [-.22, -.12, -.03, .05, .10, .15], [.092, .070, .062, .060, .062, .066]); d = y - ln + .005 * (noise3(P, 60., 2) - .5); k = smooth(-.022, .034, d); cap = ramp(['#7f91aa', '#5d7392', '#495f80', '#5a7192'], np.clip(.25 + d / .075, 0, 1)); o = c * (1 - .10 * smooth(.85, 1., t))[:, None]
    o = mix(o, hexc('#66758e'), shade(P)); return mix(o, cap * (.85 + .25 * t)[:, None], k), o * 0
def coatart(P, t, x, c, e):      # storm mantle above, sail white below, a soft border between
    d = (P[:, 1] - .415) / .15 - .95 * smooth(.20, .42, P[:, 2]) + .7 * smooth(.14, .30, np.abs(P[:, 0])) * (P[:, 1] > .480) + .16 * (noise3(P, 9., 3) - .5); k = smooth(.12, .62, d); m = ramp(['#3a4a66', '#52678a', '#7f93ae'], np.clip(.15 + .75 * t + .25 * x, 0, 1)); m = mix(m, hexc('#a9bace'), .30 * smooth(.80, 1., np.maximum(x, t)))
    w = ramp(['#dfe5ec', '#f4f5f4', '#fbfaf7'], np.clip(.35 + t, 0, 1)); m = curves(P, m, '#8fb3d6', '#cfe2ee', .55); w = curves(P, w, '#9fc3da', '#bcd2dd', .60); return mix(w, m, k), c * 0
K.colour('prim', ['#f8f8f4'], art=wingart, rough=.75); K.colour('wcov', ['#f8f8f4'], art=covart, rough=.75); K.colour('ucov', ['#24407a'], art=ucovart, rough=.75); K.colour('uprim', ['#24407a'], art=uwingart, rough=.75); K.colour('edge', ['#485e7e'], art=edgeart, rough=.75); K.colour('uedge', ['#5a6f94', '#8197ba', '#b4c5dd'], under=.05, rough=.75); K.colour('hull', ['#1b2f55', '#2c4a7c', '#3f639a'], rough=.8); K.colour('sail', ['#e8c98e', '#f7ecd2', '#fffaf0'], under=.15, rough=.8); K.colour('spark', ['#f5a312', '#ffb825', '#ffd257'], glow=(.55, .55), rough=.6)
K.colour('back', ['#2b3a54', '#50658a', '#93a8c4'], under=.28, edgec='#b9c8da', rough=.8); K.colour('mid', ['#7f93ae', '#b9c7d8', '#e8eef4'], under=.22, rough=.8); K.colour('belly', ['#e6e9ee', '#f4f5f4', '#fbfaf7'], under=.05, barbs=.08, rough=.8); K.colour('face', ['#e9eaec', '#f6f6f3', '#fbfaf7'], under=.05, art=headart, rough=.8); K.colour('coat', ['#ffffff'], art=coatart, rough=.8); K.colour('cap', ['#1f2b42', '#33456a', '#5d759c'], under=.25, rough=.8)
K.colour('tail', ['#eceff2', '#ffffff', '#ffffff', '#4a5f7e', '#32435f'], under=.18, rough=.75); K.colour('beak', ['#d98560', '#eda76c', '#f5c98a', '#f7d9a4', '#dd9a66'], art=beakart, rough=.46); K.colour('beak2', ['#c9785a', '#e09a68', '#efc08a'], art=beak2art, rough=.46); K.colour('tube', ['#d9907a', '#e9b08a', '#8d4a3a'], rough=.72); K.colour('gape', ['#33232c', '#4a3038'], rough=.8); K.colour('web', ['#c98a86', '#dca79c', '#e9c2b0'], under=.1, rough=.6); K.colour('claw', ['#6a5560', '#a58c8c'], rough=.6)
# ---- body: a long deep hull, the neck drawn in, the head heavy
c = V(0, .415, 0); H = 1.06; hc = V(0, .505, .560); T0 = V(0, .43, -.60); N0 = V(0, .46, .36); K.H, K.hc, K.S, K.L = H, hc, .415, .4; K.nk, K.nb, K.tail = [N0, hc], N0, [T0, T0 - Z_ * .3]; h = K.h
for n_, p_, o_ in (('root', None, [0, 0, 0]), ('hips', 'root', V(0, .415, -.20)), ('spine', 'hips', c), ('chest', 'spine', V(0, .415, .14)), ('neck', 'chest', N0), ('head', 'neck', hc + V(0, -.05, -.10) * H), ('jaw', 'head', hc + V(0, -.05, .08) * H), ('tail0', 'hips', V(0, .42, -.34)), ('tail1', 'tail0', V(0, .427, -.48))): B(n_, p_, o_)
b.ell('spine', c + V(0, -.004, .02), [.150, .142, .30], .09); b.ell('chest', c + V(0, -.018, .17), [.176, .166, .235], .10); b.cap('hips', c - Z_ * .12, V(0, .418, -.32), .134, .106, .07); b.cap('tail0', V(0, .418, -.32), V(0, .427, -.46), .106, .066, .06); b.cap('tail1', V(0, .427, -.46), T0, .066, .024, .05); b.cap('neck', V(0, .445, .31), hc + V(0, -.015, -.05), .142, .118, .11)
e_, cc = K._e, K._c; e_('head', (0, .008, -.035), (.120, .108, .165), .06); e_('head', (0, -.006, .070), (.082, .080, .105), .06); e_('head', (.044, -.044, .020), (.066, .056, .100), .05); K.nz = .4
def eyepaint(x, y):
    """Small, dark, patient: umber that turns to amber below, one soft spark."""
    S = x.shape; dx, dy = x, y + .04; r = np.hypot(dx, dy) / .94; an = np.arctan2(dy, dx); st = noise3(np.stack([np.cos(an) * 3, np.sin(an) * 3, r * .4], 2).reshape(-1, 3), 5., 3).reshape(S) - .5
    C = ramp(['#8a5a34', '#5e3a22', '#3a2416', '#22150e', '#150d0a'], np.clip((dy.ravel() + .75) / 1.35 + .10 * st.ravel(), 0, 1)).reshape(*S, 3); C = C * (1 + .35 * st)[..., None]; C = mix(C, hexc('#0b0708'), .92 * smooth(.95, .25, np.hypot(dx, dy - .10) / .80)); E = C * (.22 * smooth(.45, .75, r) * smooth(.10, -.45, dy))[..., None]
    o, g = alive(C, C * .03 + E, x, y, iris=(0., -.04, .94), pupil=(.40, .40), calm=.3, glow=.2, top=.60, light=(-.24, .20), shadow=1.2, glint=0.); k = .85 * smooth(.15, .07, np.hypot(x + .26, y - .26)); o[..., :3] = mix(o[..., :3], hexc('#fff8ee'), k); g[..., :3] = g[..., :3] + k[..., None] * .5; return o, g
K.eyerim = -.085; K.eyeball((.098, .016, .050), (.84, .03, .55), 0,   .045, 1.30, [(-.84, .0), (-.72, .42), (-.38, .70), (.04, .78), (.44, .68), (.76, .40), (.85, .0), (.74, -.44), (.42, -.74), (0, -.84), (-.42, -.74), (-.74, -.44)], sink=-.008, hollow=(1.30, 1.20, .60), lift=.28, rim=(.0020, .0050), paint=eyepaint)
b.cap('head', h(.046, .078, .092), h(.104, .080, .000), .011 * H, .010 * H, .06 * H)      # the brow, a captain's cap drawn down over the eye
for q, s_ in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('wa' + s_, 'chest', SH * m); B('wb' + s_, 'wa' + s_, EL * m); B('wc' + s_, 'wb' + s_, WR * m); B('veil1' + s_, 'wc' + s_, AIR[0] * m); B('veil2' + s_, 'veil1' + s_, _C[200] * m)
b.slab('waR', SH - X_ * .06, V(.48, .521, .125), .066, .040, Y_, .60, .06); b.slab('waR', V(.48, .521, .125), EL, .040, .028, Y_, .60, .04); b.slab('wbR', EL, WR, .028, .020, Y_, .60, .03); b.slab('wcR', WR, V(2.15, .5, .01), .020, .007, Y_, .60, .02)
# ---- legs: short, webbed; in the air they trail under the tail
J = [V(.084, .335, -.060), V(.104, .235, .010), V(.104, .130, -.070), V(.108, .024, -.020)]; TOE = ((-30, .170, .0150), (3, .195, .0160), (36, .170, .0150)); claws = legs(K, J, [.072, .040, .022, .019], TOE, foot=.026, thigh=([.082, .315, -.050], [.068, .080, .092], .05), base=0.); K.freeze(); claws(.7)
for (a0, l0, _), (a1, l1, _) in zip(TOE[:-1], TOE[1:]):      # the webs
    A_ = V(.108, .017, -.020); X = np.linspace(0, 1, 7); t = np.linspace(.12, 1, 8); G = np.stack([np.stack([A_ + V(np.sin(rad(lerp(a0, a1, q))), 0, np.cos(rad(lerp(a0, a1, q)))) * lerp(l0, l1, q) * .97 * (1 - .20 * np.sin(PI * q) * s_) * s_ + Y_ * (.012 * (1 - s_) - .003 * np.sin(PI * q)) for s_ in t]) for q in X]); K.grid(G, t, np.linspace(-1, 1, 7), Y_, 'web', 'bdR', th=.0025)
# ---- bill: long, deep, hooked, with the tube of a sea bird along its side
Bird.loft(K, [(.040, .085), (.040, .165), (.020, .250), (.012, .325), (.014, .380), (-.006, .424), (-.050, .444), (-.076, .438)], [(-.034, .100), (-.036, .165), (-.040, .250), (-.044, .325), (-.048, .370), (-.056, .400), (-.072, .424), (-.080, .440)], [.060, .050, .037, .031, .031, .026, .012, .002], 'beak', 'head', n=34)
Bird.loft(K, [(-.036, .096), (-.038, .165), (-.042, .250), (-.046, .325), (-.052, .386)], [(-.070, .085), (-.071, .165), (-.070, .250), (-.070, .325), (-.060, .392)], [.050, .042, .031, .024, .006], 'beak2', 'jaw', ridge=-.30)
K.yarn([h(.044, .016, .135), h(.042, .016, .168), h(.036, .012, .195), h(.031, .008, .222)], lambda t: .0075 * H * pch([0, .4, .85, 1.], [.7, 1., .9, .5])(t), 'tube', 'head', plies=1, m=14, seg=8, mirror=True)
GP = [h(.0525, -.036, .112), h(.045, -.038, .165), h(.034, -.042, .250), h(.027, -.046, .325), h(.022, -.051, .372)]; K.yarn(GP, lambda t: .0040 * H * pch([0, .2, .8, 1.], [.5, 1., .8, .1])(t), 'gape', 'head', plies=1, m=20, seg=6, mirror=True)
BP = [(0, .044), (.022, .042), (.041, .034), (.053, .016), (.058, -.006), (.057, -.030), (.052, -.052), (.036, -.068), (.013, -.074)]      # round the root of the bill, from the ridge to the chin
gb = np.random.default_rng(21); BC = catmull([V(*q, 0) for q in BP], 200)
for r, (z0, n_, L0) in enumerate(((.150, 25, .030), (.140, 25, .031), (.130, 24, .032), (.120, 24, .034), (.108, 23, .038), (.094, 22, .042))):      # the face grows out over the bill in rows of tiny pointed feathers, furthest on the cheek and on the ridge
    for j in range(n_):
        q = (j + .5 * (r % 2) + .25) / n_; x_, y_, _ = BC[int(np.clip(q, 0, .999) * 199)]; w_ = np.exp(-((q - .55) / .17) ** 2) + .8 * np.exp(-(q / .12) ** 2); n = unit(V(x_ + .004, (y_ + .014) * .75, 0)); L_ = L0 * gb.uniform(.80, 1.25) * H; K.quill(h(x_ * 1.01, y_ * 1.01, z0 - .020 + (.030 - .003 * r) * w_ + gb.uniform(-.004, .004)) + n * (.0006 * (5 - r) - .0010), V(-.10 * n[0] + gb.uniform(-.1, .1), -.10 * n[1] - .08 + gb.uniform(-.1, .1), 1.), n, L_, .0058 * H * gb.uniform(.9, 1.15), 'face', 'head' if q < .62 else 'jaw', 'cov', bend=-.03, camber=.12, m=6, nx=3, back=False)
# ---- feathers: one coat from the bill to the tail, tiny on the face, broad on the back; round the eye they follow the lid
eye = K.ball_; g_ = np.random.default_rng(12); Q = g_.uniform((0, .195, -.64), (.80, .715, .76), (1100000, 3)); Q = Q[np.abs(field(K.base, Q)) < .03]
for _ in range(8): Q = Q - grads(K.base, Q) * field(K.base, Q)[:, None] * .9
Q = Q[(np.abs(field(K.base, Q)) < .002) & (Q[:, 1] > .235)]; QN = grads(K.base, Q); QT = cKDTree(Q); dead = np.zeros(len(Q), bool); cnt = 0
E_ = lambda q: ((q - eye['c']) @ eye['u'] / eye['z'], (q - eye['c']) @ eye['v'] / eye['z']); at = lambda x, y: float(poly(np.array([x]), np.array([y]), eye['shape'])[0])
for i in range(len(Q)):
    if dead[i]: continue
    p, n = Q[i], unit(QN[i]); z = p[2]; hd = float(smooth(.30, .50, z)); face = float(smooth(.52, .62, z)); L_ = lerp(lerp(.120, .062, hd), .034, face) * float(lerp(.80, 1., smooth(-.56, -.36, z))); dead[QT.query_ball_point(p, L_ * lerp(.27, .30, face))] = True; u = (p - hc) / H; e0 = 9.
    if p[0] < .003 or (z > hc[2] + .110 * H and abs(u[1] + .016) < .052 and u[0] < .056) or (p[0] > .20 and p[2] < lead(p[0])[2] - .11) or (p[1] < .325 and np.linalg.norm((p - J[0]) * V(1, 0, 1)) < .060): continue
    arm = float(smooth(.16, .24, p[0])); d_ = lerp(V(n[0] * .12, -.10 * hd, -1.), V(.75, 0, -.8), arm); f = unit(d_ - n * (d_ @ n))
    if (p - eye['c']) @ eye['d'] > 0:
        x, y = E_(p); e0 = at(x, y)
        if e0 < .17: continue      # the lids themselves are bare soft skin in the same grey
        L_ *= lerp(.62, 1., float(smooth(.4, 1.2, e0)))
        gr = V(at(x + .02, y) - e0, at(x, y + .02) - e0, 0); gr = gr / (np.hypot(*gr[:2]) + 1e-9); r_ = eye['u'] * gr[0] + eye['v'] * gr[1]; tg = eye['v'] * gr[0] - eye['u'] * gr[1]; tg = tg * (np.sign(tg @ f) or 1.); w_ = tg + r_ * .30; w_ = unit(w_ - n * (w_ @ n)); f = unit(lerp(f, w_, float(smooth(.9, .25, e0))))
    bk = 0
    pn = 'face' if z > .47 else 'coat'; bk = p[1] > .475
    bone = 'waR' if p[0] > .20 else 'head' if z > .47 else 'neck' if z > .345 else 'chest' if z > .07 else 'spine' if z > -.11 else 'hips' if z > -.31 else 'tail0' if z > -.46 else 'tail1'
    K.hug(p, f, n, L_ * g_.uniform(.92, 1.12), L_ * lerp(.205 if bk else .25, .30, face), pn, bone, 'cov' if face > .5 else 'petal', .0016, lerp(.0040 if bk else .0006, .0008, face), lerp(.07 if bk else .008, .01, face), m=5 if face > .5 else 6, nx=3); cnt += 1
    if face > .5: G_, O__, t_, *R_ = K.hugs[-1]; K.hugs[-1] = (G_, np.stack([.0010 + .0020 * float(smooth(1.0, .4, e0)) + .0007 * t_ + .0009 * (1 - x_ * x_) - .0022 * (1 - smooth(0, .25, t_)) for x_ in R_[0]]), t_, *R_)
print('coat feathers', cnt)
# ---- the wings: four times the body. LEAD is the front edge, every flight feather hangs from it at a right angle to its bone
RND = pch([0, .08, .45, .84, .94, .985, 1.], [.5, .85, 1., .96, .74, .38, .05])
FL = []      # (root, tip, bone) from the body outwards
for x in np.linspace(.21, .82, 9): FL.append((lead(x) - Z_ * .030, V(x - .010, .5 + .03 * x, lead(x)[2] - lerp(.395, .345, (x - .21) / .61)), 'waR'))
for x in np.linspace(.90, 1.53, 12): FL.append((lead(x) - Z_ * .026, V(x + .010, .527, lead(x)[2] - lerp(.342, .325, (x - .9) / .63)), 'wbR'))
TPS = catmull([V(1.615, .527, -.140), V(1.80, .521, -.165), V(2.02, .507, -.205), V(2.26, .481, -.285), V(2.48, .447, -.395), V(2.655, .415, -.520)], 90)
for i in range(11): FL.append((lead(lerp(1.60, 2.18, (i / 10) ** .9)) - Z_ * .020, TPS[int(i / 10 * 89)], 'wcR'))
NF = len(FL); FR, FT = np.array([q[0] for q in FL]), np.array([q[1] for q in FL])
def feather(i, a1, off, w, pal, prof='cov', back=True, sg=1, tw=.07, **k):
    j = int(min(i, NF - 1.001)); q = i - j; r0, tp = lerp(FR[j], FR[j + 1], q), lerp(FT[j], FT[j + 1], q); g = np.linspace(0, 1, 7)[:, None] * a1; L = np.linalg.norm(tp - r0); u = unit(tp - r0); out = V(-u[2], 0, u[0]); C = r0 + (tp - r0) * g + out * L * .05 * 4 * g * (1 - g) + Y_ * L * .10 * g * (1 - g) * 1.
    K.vane(C, Y_ * sg, w, pal, FL[int(round(min(i, NF - 1)))][2], prof, off=off, back=back, twist=tw, camber=.08, **k)
for i in range(NF):
    for sg, pn in ((1, 'prim'), (-1, 'uprim')): feather(i, 1., .003, .064 if i < 21 else lerp(.064, .042, (i - 21) / 10), pn, RND if i < 24 else 'prim', back=False, sg=sg, m=10)
for sg in (1, -1):
    for r, (f, w, n_) in enumerate(((.74, .066, 29), (.40, .062, 30)) if sg > 0 else ((.72, .066, 29), (.38, .062, 30))):
        for j in range(n_): i = j / (n_ - 1) * (NF - 1); o_ = smooth(21, 31, i); feather(i, f * lerp(1., .62, float(o_)), .0065 * (r + 1), w * lerp(1., .62, float(o_)), 'wcov' if sg > 0 else 'ucov', 'petal', back=False, sg=sg, m=7, nx=3)
    for r, (n_, w1, bk_, dz) in enumerate(((40, .025, .165, .0),)):      # small long feathers run along the front edge, each far over the next
        for j in range(n_): x = lerp(.19, 2.44, j / (n_ - 1)); a = lead(x) + Z_ * dz * (1 - .5 * x / 2.4); d = unit(lead(x + .05) - lead(x)); K.vane([a - d * .02 + V(0, sg * (.010 - .002 * r), .004), a + d * bk_ * .45 + V(0, sg * (.016 + .002 * r), -.002), a + d * bk_ + V(0, sg * (.011 + .003 * r), -.018)], unit(Y_ * sg + Z_ * (.5 - .4 * r)), w1 * lerp(1.1, .6, j / n_), 'edge' if sg > 0 else 'uedge', 'waR' if x < .84 else 'wbR' if x < 1.55 else 'wcR', 'petal', back=False, camber=.10, m=7, nx=3)
s_ = np.linspace(0, PI, 9); q_ = np.linspace(0, 2 * PI, 13)[:-1]; ball = np.array([V(np.sin(a) * np.cos(q), np.cos(a), np.sin(a) * np.sin(q)) for a in s_ for q in q_]) * .034 + PEN; bf = np.array([t for i in range(8) for j in range(12) for t in ([i * 12 + j, i * 12 + (j + 1) % 12, (i + 1) * 12 + j], [i * 12 + (j + 1) % 12, (i + 1) * 12 + (j + 1) % 12, (i + 1) * 12 + j])]); K.parts.append(((ball, bf, np.c_[np.repeat(s_ / PI, 12) * 0 + .35 + 2 * K.T('spark') * 1, np.zeros(len(ball))]), 8, 'veil2R', True))      # the point of light that draws
for r in range(3):      # the mantle: three rows of slim shoulder feathers run from the body out over the wing root
    for j in range(11): q = (j + .5 * (r % 2)) / 11; p, n = K.hit(V(0, .435, lerp(.22, -.17, q)), V(1., (.75, 1.10, 1.6)[r], 0), .5); K.quill(p - n * .010, V(lerp(.60, .22, q), .0, -1), V(.35, 1, 0) + n * .5, lerp(.24, .19, q), .024, 'coat', 'chest' if p[2] > .05 else 'spine', 'petal', bend=-.02, camber=.05, twist=.05, m=7, nx=3)
for i, (x1, L_) in enumerate(((0., .30), (.055, .30), (.115, .285), (.175, .255))): K.vane([T0 + V(.010 * i, .006 - .004 * i, .11), T0 + V(.012 * i + x1 * .35, -.004 * i, -.08), T0 + V(x1, -.008 * i, -L_)], Y_, .050, 'tail', 'tail1', RND, mirror=i > 0, m=10)
# ---- pose: the slow turn of a very big bird, the back and both charts towards you
CAM, RT = unit(V(.5, .16, .87)), V(.87, 0, -.5); W = Pose(K); fwd = unit(-.78 * unit(RT) + .30 * CAM - .34 * Y_); upb = V(*(.10 * unit(RT) + .42 * Y_ + .90 * CAM)); upb = unit(upb - fwd * (upb @ fwd)); sd_ = np.cross(fwd, upb); sd_ = sd_ * np.sign(sd_[1]); upb = upb * np.cos(rad(12)) + sd_ * np.sin(rad(12)); print('back towards the viewer', round(float(upb @ CAM), 2),'span in the picture', np.round([np.cross(upb, fwd) @ q for q in (unit(RT), Y_, CAM)], 2))
bow = lambda a: (fwd * np.cos(rad(a)) + upb * np.sin(rad(a)), upb * np.cos(rad(a)) - fwd * np.sin(rad(a))); W.set('hips', *bow(2)); W.set('spine', *bow(4)); W.set('chest', *bow(7)); W.set('tail0', *bow(-2)); W.set('tail1', *bow(-6))
hf = unit(-.74 * RT + .66 * CAM - .10 * Y_); xn = unit(np.cross(Y_, hf)); W.set('neck', unit(fwd + hf), unit(upb + Y_)); W.set('head', hf, Y_ * np.cos(rad(9)) + xn * np.sin(rad(9)))
for s_ in 'RL': W.set('ba' + s_, *bow(-52)); W.set('bb' + s_, *bow(-64)); W.set('bc' + s_, *bow(-60)); W.set('bd' + s_, *bow(-108))
K.lay()
dk.use(K)
def airchart(bn, bi, one, S_):
    m, nx = 44, 9; t = np.linspace(0, 1, m); X = np.linspace(-1, 1, nx); C, T, D, N = airframe(t); N = N * np.sign(N[:, 1:2]); G = np.stack([C + D * (AW * x) + N * (.05 * (.4 - x * x) + .018 * np.sin(t * 15 + x * 2))[:, None] for x in X]); v1 = G.reshape(-1, 3); n1 = np.tile(N, (nx, 1)); uv = np.c_[np.repeat(X, m) * .4985 + .5, np.tile(.002 + .996 * t, nx)]; f = np.array([q for i in range(nx - 1) for j in range(m - 1) for q in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])])
    Z = 1024; ty = ((np.arange(Z) + .5) / Z)[:, None]; x = (((np.arange(Z) + .5) / Z) * 2 - 1)[None]; ln = shore(ty[:, 0])[:, None]; L_ = 2.4; sl = np.gradient(ln[:, 0], ty[:, 0])[:, None] * AW / L_; d = (x - ln) * AW / np.sqrt(1 + sl ** 2)      # metres from the shore, + is sea
    on = smooth(AEND + .004, AEND - .004, ty); nn = noise3(np.stack([ty * 9 * np.ones_like(x), x * 1.3 * np.ones_like(ty), 0 * x * ty], 2).reshape(-1, 3), 2.4, 4).reshape(Z, Z); fr = smooth(1., .80, np.abs(x)) * smooth(0, .05, ty); w_ = .0050 * (1 + .30 * np.sin(ty * 60)); line = smooth(w_ + .0022, w_ - .0010, np.abs(d)) * on * smooth(0, .03, ty); glow = .55 * np.exp(-(d / .022) ** 2) * on * fr
    dry = smooth(AEND, .30, ty); land = smooth(.0, -.006, d) * np.clip(1.15 * np.exp(d / .16) * dry * (.55 + 1.1 * (nn - .25)), 0, .94) * fr; hat = smooth(.32, .18, np.abs(((ty * 55 + x * 6) % 1) - .5)) * smooth(-.040, -.006, d) * (d < 0) * dry * .75 * on; sea = sum(a_ * smooth(.0030, .0012, np.abs(d - o_)) * smooth(AEND - .10 - .12 * i, .55 - .12 * i, ty) for i, (o_, a_) in enumerate(((.022, .85), (.044, .65), (.070, .45)))) * fr
    col = np.ones((Z, Z, 3)) * hexc('#f6e3bb'); al = land; col = mix(col.reshape(-1, 3), hexc('#a5672c'), (hat / (hat + al + 1e-4)).ravel()).reshape(Z, Z, 3); al = np.maximum(al, hat); col = np.where((sea > al)[..., None], hexc('#eef8ff'), col); al = np.maximum(al, sea); g_ = np.clip(.50 * glow, 0, 1); col = col + (hexc('#ffc447') - col) * (g_ / (g_ + al * (1 - g_) + 1e-4))[..., None] * (glow > .02)[..., None]; al = np.maximum(al, g_); col = col + (hexc('#f7ab1a') - col) * line[..., None]; al = np.maximum(al, line); al = np.where(al < .03, 0, al)
    em = col * (.62 * line + .30 * g_ + .22 * (sea > .05))[..., None]; I = np.eye(len(bn), dtype=np.float32); k = np.tile(smooth(.25, .75, t), nx)[:, None]; mx = np.array([-1., 1, 1]); wt = lambda q: I[[bi['veil1' + q]]] * (1 - k) + I[[bi['veil2' + q]]] * k
    return dict(name='coast', v=np.vstack([v1, v1 * mx]), n=np.vstack([n1, n1 * mx]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v1)]), w=np.vstack([wt('R'), wt('L')]).astype(np.float32), color=dk.rgba_(col, al), emit=dk.img_(em), rough=.95, double=True, blend=True, groups=[(0, 2 * len(f))])
# ---- the ship that sails on the right wing, on a bone of its own
SO = V(1.06, .575, float(route(1.06))); B('ship', 'wbR', SO); su_ = unit(V(-.50, .74, -.22)); sf = V(-.25, 0, 1.); sf = unit(sf - su_ * (sf @ su_)); ss = np.cross(su_, sf); sp = lambda a, b_, c_=0.: SO + (sf * a + su_ * b_ + ss * c_) * .200
for sg in (1, -1):      # hull: two boards that meet at bow and stern
    t = np.linspace(-1, 1, 9); G = np.stack([np.stack([sp(a * (.62 + .22 * r) + .05 * r, -.12 + .34 * r + .13 * a * a * r, sg * (.03 + .23 * r ** .6) * (1 - a ** 4) + 1e-4 * sg) for a in t]) for r in np.linspace(0, 1, 5)]); K.grid(G, (t + 1) / 2, np.linspace(-1, 1, 5), ss * sg, 'hull', 'ship', mirror=False, th=.002)
for a, h0, h1, w0, w1 in ((-.34, .34, 1.05, .30, .22), (.20, .36, 1.42, .40, .26)):      # masts and square sails full of wind
    K.yarn([sp(a, .1), sp(a + .01, .8), sp(a + .03, h1 + .22)], lambda t: .0055 * (1 - .5 * t), 'hull', 'ship', plies=1, m=5, seg=6)
    t = np.linspace(0, 1, 8); X = np.linspace(-1, 1, 7); G = np.stack([np.stack([sp(a + .05 + .24 * np.sin(PI * (.12 + .80 * q)) * (1 - .55 * x * x), lerp(h0, h1, q) + .05 * x * x * (1 - q), x * lerp(w0, w1, q)) for q in t]) for x in X]); K.grid(G, t, X, sf, 'sail', 'ship', mirror=False, th=.0025)
G = np.stack([np.stack([sp(lerp(.24, lerp(.95, .30, x), q), lerp(1.30, lerp(.34, .42, x), q), .06 * np.sin(PI * q) * np.sin(PI * x)) for q in np.linspace(0, 1, 7)]) for x in np.linspace(0, 1, 4)]); K.grid(G, np.linspace(0, 1, 7), np.linspace(-1, 1, 4), ss, 'sail', 'ship', mirror=False, th=.002)
def crownskin(A, N, q, P): h_ = (A - K.hc) / K.H; ln = np.interp(h_[:, 2], [-.22, -.12, -.03, .05, .10, .15], [.092, .070, .062, .060, .062, .066]); return smooth(-.022, .034, h_[:, 1] - ln) * smooth(.40, .46, A[:, 2]), '#54688a', 0.
def eyeskin(A, N, q, P): return shade(A), '#66758e', 0.
K.ball = K.ball_; 
def LID(A, N, q, P):      # a soft dark rim, even all round: it follows the opening as it is seen from the front of the eye, not the edge of the ball deep under the skin
    D = A - eye['c']; e0 = poly(D @ eye['u'] / eye['z'], D @ eye['v'] / eye['z'], eye['shape']); return np.maximum(.92 * smooth(.11, .04, e0), .30 * smooth(.42, .10, e0)) * (D @ eye['d'] > 0) * (np.linalg.norm(D, axis=1) < 2.2 * eye['z']), '#232b3e', 0.

K.coat('#7d8fa8', '#8496b0', '#f8f8f4', 'feather', .036, under=lambda A, N: np.maximum(smooth(.25, -.25, N[:, 1]), smooth(.36, .48, A[:, 2])), marks=[crownskin, K.m_region('#50658a', (.55, .535, .1), (.45, .06, .25)), K.m_region('#dfa79a', (.100, .110, .02), (.09, .165, .26)), eyeskin, LID], tone=.06, gap=.25); K.headr = .20; K.shade = (.70, .76, .92); K.alive = .05; K.lift = 0.
K.texw = [(('prim', 'wcov', 'uprim', 'ucov'), 2.0), (('coat', 'web', 'tail', 'face', 'edge', 'uedge'), .6)]
dk.ready(); dk.extras([airchart])
from wonder import wonder
wonder(K, into='mist', colors=['#50658a', '#dbe8f8', '#ffffff'], power=tuple(float(q) for q in PEN), reach=.34)
K.save(tris=22000)
