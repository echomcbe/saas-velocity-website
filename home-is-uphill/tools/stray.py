# Makes the free first island, The Stray: two green tables of black rock joined by a bar of stones, sea stacks, the Head with its lighthouse, and the Teeth in the north.
# python3 tools/stray.py [picture folder]  ->  assets/isles/stray/land.png, land.json, way.png, face.webp
import numpy as np, sys, os, json
from PIL import Image
TOOLS = os.path.dirname(os.path.abspath(__file__)); src = open(TOOLS + '/terrain.py').read(); exec(src[:src.index('\nM = 512;')]); sys.path.insert(0, TOOLS); import trail as W
N, S = 1024, 2.0; OUT = TOOLS + '/../assets/isles/stray/'; os.makedirs(OUT, exist_ok=True); PRE = sys.argv[1] if len(sys.argv) > 1 else None
X, Z = np.meshgrid((np.arange(N) - N / 2) * S, (np.arange(N) - N / 2) * S)
near = lambda x, z: np.hypot(X - x, Z - z)
wx = fbm(N, 7, 5, 11) * 46 + fbm(N, 26, 3, 12) * 9; wz = fbm(N, 7, 5, 21) * 46 + fbm(N, 26, 3, 22) * 9; A, B = X + wx, Z + wz
def blob(x, z, a, b, p=2.4): r = (np.abs((A - x) / a) ** p + np.abs((B - z) / b) ** p) ** (1 / p); return (1 - r) * min(a, b)
def join(a, b, k): h = np.clip(.5 + .5 * (a - b) / k, 0, 1); return b * (1 - h) + a * h + k * h * (1 - h)     # two shapes grown together
def take(a, x, z, r, k): return -join(-a, -(near(x, z) - r), k)                                              # a round bite out of a shape
west = join(join(blob(-330, 10, 235, 185), blob(-200, 70, 130, 110), 40), blob(-430, 110, 120, 105), 40); east = join(blob(300, 20, 200, 150), blob(395, -120, 115, 105), 40)
west = take(west, -352, 292, 92, 26); west = take(west, -262, 268, 48, 20); east = take(east, 170, 158, 46, 14)                          # the cove, and the bay with the blowhole
crk = fbm(N, 20, 4, 61, True, .5, 30); cr2 = fbm(N, 9, 3, 66, True, .5, 60); jag = (30 * np.clip(crk - .5, 0, 1) + 34 * np.clip(cr2 - .62, 0, 1)) * smooth(50, 130, np.minimum(near(-104, 40), near(106, 50))) * smooth(60, 120, near(-345, 262)); west = west - jag * smooth(110, 20, west); east = east - jag * smooth(110, 20, east) * smooth(20, 70, near(170, 104))
for gx, gz, ga, gl, gw in ((-452, -138, -2.3, 60, 8), (-206, -142, -1.2, 46, 8), (330, -236, 1.75, 60, 8), (424, 96, .55, 46, 8), (-544, 62, 3.0, 50, 8)):       # narrow clefts the sea has cut
    u = (X - gx) * np.cos(ga) + (Z - gz) * np.sin(ga); v = -(X - gx) * np.sin(ga) + (Z - gz) * np.cos(ga) + 5 * np.sin(u * .08); q = np.maximum(np.abs(v) - gw * (1 - .5 * smooth(-gl, gl * .2, -u)), np.abs(u) - gl); west = -join(-west, -q, 9); east = -join(-east, -q, 9)
inl = np.maximum(west, east)                                                                                 # how far inland, in metres; negative is out at sea
# --- how high the tables are
r1 = fbm(N, 6, 5, 31); r2 = fbm(N, 14, 5, 41, True, .5, 40); seg = lambda ax, az, bx, bz: (lambda t: np.hypot(X - ax - (bx - ax) * t, Z - az - (bz - az) * t))(np.clip(((X - ax) * (bx - ax) + (Z - az) * (bz - az)) / ((bx - ax) ** 2 + (bz - az) ** 2), 0, 1)); shelf = np.minimum(seg(90, 50, 124, 62), seg(124, 62, 172, 106)); gap = near(-104, 40)
hw = 38 + 28 * smooth(-190, -520, X + Z * .55) + 8 * r1; he = 36 + 17 * smooth(180, 430, X - Z * .6) + 8 * r1; H = np.where(west > east, hw * (.1 + .9 * smooth(20, 165, gap)), np.maximum(he * smooth(13 + 3 * r1, 34 + 4 * r1, shelf), 2.9))
edge = 7 + 9 * (fbm(N, 18, 3, 51) + .8) * smooth(30, 140, gap) + 60 * (1 - smooth(20, 130, gap)); up_ = np.clip(inl / edge, 0, 1); cliff = up_ ** .72
h = H * cliff * (.93 + .07 * smooth(0, 120, inl)) + np.where(inl > 0, (9 * (r2 - .39) + 7 * np.exp(-(near(-300, 40) / 70) ** 2) + 5 * np.exp(-(near(330, 40) / 60) ** 2)) * smooth(4, 60, inl) * smooth(24, 60, shelf), 0)
# layers in the rock: the cliffs step back on harder beds
bed = np.floor(h / 9.5) * 9.5 + 9.5 * smooth(.16, .84, (h / 9.5) % 1); k = smooth(3, 10, inl) * (1 - smooth(24, 46, inl)) * smooth(60, 150, gap) * smooth(22, 50, shelf); h = h * (1 - .55 * k) + bed * .55 * k
# --- the sea floor, and the shallow water between the halves
out = np.maximum(0, -inl); sea = -2.2 - 30 * smooth(0, 210, out) - 10 * smooth(150, 500, out) + 1.6 * r1 + 1.2 * (r2 - .5) * smooth(0, 40, out); lag = 1 - smooth(70, 190, np.hypot(X * .9, (Z + 20) * .62)); sea = sea * (1 - lag) + np.maximum(sea, -5.5 + 1.2 * r1) * lag
h = np.where(inl > 0, np.maximum(h, np.minimum(-2.2 + inl * 1.2, 2.5)), sea)
# --- sea stacks and skerries: x, z, radius, height
STACKS = [(-560, -40, 17, 52), (-535, -96, 11, 38), (-590, 40, 9, 26), (-505, 214, 10, 30), (-452, 306, 8, 19), (-250, -232, 13, 44), (-205, -262, 8, 27), (120, 196, 9, 17), (470, 120, 12, 33), (512, 60, 8, 22), (262, 222, 7, 13), (-36, -176, 6, 9)]
for i, (x, z, r, t) in enumerate(STACKS):
    d = np.hypot(X - x + wx * .16, Z - z + wz * .16) / r; q = t * (1 - np.clip((d - .5) / .62, 0, 1) ** 1.5) - 10 * np.clip(d - 1.1, 0, 3) + 1.5 * (r2 - .5); h = np.where(d < 2, np.maximum(h, q), h)
TEETH = [(-150, -520, 9, 5), (-20, -590, 12, 8), (95, -545, 8, 4), (205, -610, 11, 9), (300, -560, 8, 5), (410, -625, 13, 11), (40, -680, 9, 6), (-95, -655, 7, 3), (320, -690, 9, 7)]
for x, z, r, t in TEETH:
    d = np.hypot(X - x + wx * .2, Z - z + wz * .2) / r; q = (t + 6) * (1 - np.clip(d / 1.5, 0, 1) ** 1.3) - 6; h = np.where(d < 2.4, np.maximum(h, q), h); sh = -3.4 - 7 * np.clip(d / 6, 0, 1); h = np.where(d < 6, np.maximum(h, sh), h)
h = erode(h.copy(), S, 120000, 26, 5, .45); h = np.where(inl > 60, h * .8 + blur(h, 2.2) * .2, h)
# --- the cove: a beach of stones under the cliffs
bx, bz = -345, 268; d = np.hypot((X - bx) * .72, Z - bz - 4); lay = 5.6 - np.clip(Z - 234 + 13 * np.clip(np.abs(X - bx) / 70, 0, 1.6) ** 2 * -1 + 5 * r1, -30, 200) * .105 - np.clip(np.abs(X - bx) - 60, 0, 99) * .02; w = (1 - smooth(54, 78, d)); low = lay; h = h * (1 - w) + low * w; sand = w * smooth(212, 224, Z)
# the causeway: a tongue of black pillars going down into the sea at the west end of the beach (js/stray/strand.js stands the pillars on it)
ca = -418 - X; cb = Z - 258 - .3 * ca; cw = 3.45 - .118 * ca - .0034 * cb ** 2 + .22 * r1; h = np.where((ca > -5) & (ca < 60), np.maximum(h, np.where(ca < 0, cw + ca * .5, cw)), h)
# --- the bar between the halves; the hump in the middle stays dry
mid = 46 + 9 * np.sin(X * .021 + .6); d = np.abs(Z - mid); bar = .55 - .22 * np.clip(d - 4, 0, 60) + .35 * smooth(60, 98, np.abs(X)) + .1 * r1; hump = 3.9 - (np.hypot((X + 2) * .8, Z - 50) / 15) ** 2 * 3.2; bar = join(bar, hump, 1.2); bar = np.where(np.abs(X) < 150, bar, -99); w = smooth(-9, -4, bar) * smooth(134, 104, np.abs(X)); h = np.where(h < bar, h * (1 - w) + bar * w, h); nk = smooth(9, 4, d) * (np.abs(X) < 96); sand = np.maximum(sand, smooth(26, 8, np.hypot(X * .8, Z - 50)) * .8)
at = lambda x, z: float(W.read(h, x, z, S))
# --- the two climbs, both facing south
HT = 24; sites = []; wide = lambda lx, a, b: smooth(b, a, np.abs(lx))
SITES = [('shore', -262.0, 214.0, 6.0, .22, .06), ('middle', 9000.0, 9000.0, 0.0, 0, 0), ('crown', 398.0, -120.0, 62.0, .5, -.05)]
for name, x, z, base, fall, rise in SITES:
    if x < 5000:
        lx, lz = X - x, Z - z; front = base - np.clip(lz - 9, 0, 99) * fall + .4 * r1; back = base + HT + np.clip(-lz - 6, 0, 99) * rise; g = np.where(lz > -3, front, back)
        if name == 'crown':                      # a block of rock on top of everything, just wide enough for a tower
            blk = np.hypot(lx * .92 + wx * .42, lz + 24 + wz * .42); body = smooth(56, 27, blk + 14 * (r2 - .4)) ** .8; g = np.where(lz > -3, front, back * 1.0); ww = np.maximum(body * (lz <= -3), wide(lx, 28, 58) * smooth(46, 20, lz) * (lz > -3)); h = h * (1 - ww) + g * ww
            rim = smooth(24, 34, blk + 4 * r1) * (lz <= -3); h = np.where((lz <= -3) & (blk < 62), h - 0 * rim, h)
        else: ww = wide(lx, 24, 52) * smooth(-40, -18, lz) * smooth(42, 22, lz); h = h * (1 - ww) + g * ww
    sites.append(dict(name=name, x=x, z=z, base=base, top=base + HT))
h = np.where(np.abs(X) < 5000, h, h); HX, HZ = 398.0, -152.0
h, _ = W.pad(h, X, Z, HX, HZ, 11, 9, 86.2, 0, 0, S)
# --- places: houses, camps, stations
places = []; put = lambda name, x, z, **k: places.append(dict(name=name, x=round(float(x), 1), z=round(float(z), 1), y=round(at(x, z), 2), **k)); PADS = [('hesper', -318, -52, 15, 26, None), ('corwin', 262, -8, 16, 26, None), ('westchair', -164, -70, 7, 22, None), ('eastchair', 158, -44, 7, 22, None), ('lip', 200, 64, 7, 12, None), ('hole', 170, 104, 9, 8, 3.4)]
for name, x, z, r, soft, y in PADS: h, _ = W.pad(h, X, Z, x, z, r, soft, y, S=S)
# --- trails: the five of the story, then to the rope chair on each side, and out to the sea cave
bad = np.zeros_like(h); bad[h < .3] = 1; bad[inl < 9] = np.maximum(bad[inl < 9], .35); bad[(near(-350, 250) < 90) & (h < 7)] = 0; bad[h < .3] = 1
for q in sites: bad[(np.abs(X - q['x']) < 44) & (Z - q['z'] < 6) & (Z - q['z'] > -14)] = 1
LEGS = [[(-412, 251), (-372, 247), (-306, 247), (-259, 224)], [(-262, 192), (-330, 150), (-452, 118), (-512, 24), (-436, -92), (-330, -40)], [(-306, -46), (-226, 8), (-140, 34), (-96, 40)], [(204, 58), (222, 34), (252, 2)], [(276, -14), (330, -52), (392, -86), (398, -110)],
        [(262, 0), (206, -30), (168, -42)], [(-172, -69), (-228, -66), (-306, -46)], [(334, -62), (318, -104), (312, -140), (302, -176)]]; trails = []; dist = np.full(h.shape, 1e9)
for k, leg in enumerate(LEGS):
    P = np.vstack([W.find(h, S, a, b, bad)[(1 if i else 0):] for i, (a, b) in enumerate(zip(leg, leg[1:]))]); P = W.tidy(W.unloop(W.tidy(P, wave=0), h, S))
    if k == 2: Q = np.array([(-96, 40), (-60, 41), (-22, 49), (2, 53), (28, 53.5), (64, 54.5), (92, 51), (112, 54), (124, 63), (146, 84), (163, 100)], float); P = np.vstack([P, W.tidy(Q, wave=.4)[1:]])
    if k == 2: head = P[P[:, 0] < -92]; tail = P[P[:, 0] > 94]; ds = np.minimum(seg(98, 51, 122, 61), np.minimum(seg(122, 61, 146, 84), seg(146, 84, 166, 102))); h = np.maximum(h, 2.4 - np.clip(ds - 5, 0, 60) * .55); h, d1, _ = W.cut(h, X, Z, S, head); h, d1, _ = W.cut(h, X, Z, S, head); h, d2, _ = W.cut(h, X, Z, S, tail); h, d2, _ = W.cut(h, X, Z, S, tail); D = np.full(h.shape, 1e9)
    if k == 2:
        for x, z in P: a, b = int(round(x / S + N / 2)), int(round(z / S + N / 2)); sl = (slice(b - 14, b + 15), slice(a - 14, a + 15)); D[sl] = np.minimum(D[sl], np.hypot(X[sl] - x, Z[sl] - z))
        dist = np.minimum(dist, D + np.where(np.abs(X) < 92, 3.2, 0))
    else:
        for _ in range(3): h, D, y = W.cut(h, X, Z, S, P)
        dist = np.minimum(dist, D)
    trails.append(P)
LANES = [[(-330, -40), (-322, -46), (-312, -47), (-306, -46)], [(252, 2), (262, 0), (276, -14)], [(170, 104), (163, 100)], [(204, 58), (200, 64)]]
for q in LANES:
    q = W.tidy(np.array(q, float), 1.0, wave=.6)
    if len(q) > 40: h, _, _ = W.cut(h, X, Z, S, q)
    for x, z in q: a, b = int(round(x / S + N / 2)), int(round(z / S + N / 2)); sl = (slice(b - 12, b + 13), slice(a - 12, a + 13)); dist[sl] = np.minimum(dist[sl], np.hypot(X[sl] - x, Z[sl] - z) + .35)
for name, x, z in (('cove', -412, 251), ('arch', -322, 243), ('hesper', -318, -52), ('pell', 0, 50), ('hole', 170, 104), ('lip', 200, 64), ('corwin', 262, -8), ('westchair', -141, -71), ('eastchair', 123, -46.5), ('tower', HX, HZ), ('cellar', 330, -230), ('steps', 301, -178)): put(name, x, z)
trails = [[[round(float(x), 1), round(float(z), 1)] for x, z in P] for P in trails]
way = dist; h = np.maximum(h, -40); lo, hi = -40.0, float(np.ceil(h.max() + 1)); v = np.round((h - lo) / (hi - lo) * 65535).astype(np.uint32); im = np.zeros((N, N, 3), np.uint8); im[..., 0] = v >> 8; im[..., 1] = v & 255; Image.fromarray(im).save(OUT + 'land.png', optimize=True)
q = np.zeros((N, N, 3), np.uint8); q[..., 0] = np.clip(255 - way * 12, 0, 255); q[..., 1] = np.clip(sand * 255, 0, 255); q[..., 2] = 255; Image.fromarray(q).save(OUT + 'way.png', optimize=True)
json.dump(dict(n=N, cell=S, lo=lo, hi=hi, peak=[HX, HZ, 86.2], sites=sites, trail=trails, places=places, run=[], length=0, stacks=STACKS, teeth=TEETH), open(OUT + 'land.json', 'w'))
# --- which way each patch faces, and how high the sun must be before it is lit
g = np.gradient(blur(h, .6), S); nn = np.dstack([-g[1], np.ones_like(h), -g[0]]); nn /= np.linalg.norm(nn, axis=2)[..., None]; sx, sz = np.array([-1, .55]) / np.hypot(1, .55); hor = np.zeros_like(h); J, I = np.mgrid[0:N, 0:N]; q = 2.0
while q < 420: i = np.clip(np.round(I + sx * q).astype(int), 0, N - 1); j = np.clip(np.round(J + sz * q).astype(int), 0, N - 1); hor = np.maximum(hor, (h[j, i] - h - .6) / (q * S)); q *= 1.09
hor = np.degrees(np.arctan(blur(hor, 1.0))); im = np.dstack([nn[..., 0] * .5 + .5, nn[..., 2] * .5 + .5, np.sqrt(np.clip(hor, 0, 45) / 45)]); Image.fromarray((im * 255).clip(0, 255).astype(np.uint8)).save(OUT + 'face.webp', quality=93, method=6)
print('highest', round(float(h.max()), 1), 'land', round(float((h > 0).sum() * S * S / 1e4), 1), 'ha'); [print(k, len(t), 'points', round(sum(np.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(t, t[1:]))), 'm, heights', [round(at(*t[i]), 1) for i in range(0, len(t), max(1, len(t) // 10))]) for k, t in enumerate(trails)]; print([(p['name'], p['y']) for p in places])
if PRE:
    g = np.gradient(h, S); nrm = np.dstack([-g[1], np.ones_like(h), -g[0]]); nrm /= np.linalg.norm(nrm, axis=2)[..., None]; sh = np.clip(nrm @ np.array([-.6, .6, .53]), 0, 1); c = np.where(h[..., None] < 0, np.array([.07, .22, .34]) + np.clip(h[..., None] / 30 + 1, 0, 1) * np.array([.08, .2, .2]), np.where(nrm[..., 1:2] < .74, [.36, .34, .34], np.where(sand[..., None] > .4, [.62, .58, .5], [.36, .47, .24]))); pv = (c * (.35 + .8 * sh[..., None]) * 255).clip(0, 255).astype(np.uint8)
    for t in trails:
        for x, z in t: pv[int(z / S + N / 2), int(x / S + N / 2)] = [255, 230, 120]
    for p in places: a, b = int(p['x'] / S + N / 2), int(p['z'] / S + N / 2); pv[b - 1:b + 2, a - 1:a + 2] = [255, 60, 40]
    Image.fromarray(pv).save(PRE + '/map.png'); Image.fromarray(pv[320:700, 190:800]).resize((1830, 1140), Image.LANCZOS).save(PRE + '/map2.png'); np.save(PRE + '/h.npy', h)
