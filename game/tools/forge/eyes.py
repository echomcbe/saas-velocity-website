"""Living eyes: takes the flat, plastic look out of a painted eye. Depth in the iris, a soft pupil, the shadow of the lid, a wet lower rim, a soft window of light instead of a hard white dot.

In a creature file (x, y as in eye_paint: x -1.5..1.5 outward, y -1.1..1.1 up):
    from eyes import alive
    def my_eye(x, y, shape, **k): c, e = hero_paint(x, y, shape, **k); return alive(c, e, x, y, iris=(.1, .0, .62), pupil=(.3, .5))
On a finished model (no new build):
    bl/bin/python tools/forge/eyes.py model.glb iris=.10,.0,.62 pupil=.3,.5 [light=-.32,.36] [fibre=1] [shadow=1] [glow=.5] [glint=1] [calm=0] [out=other.glb]
    bl/bin/python tools/forge/eyes.py model.glb show=pic.png iris=...      # only a picture, old eye left, new eye right
iris: middle x, y and radius. pupil: half width and half height as parts of the iris radius (leave out: no pupil). calm=1 keeps a drawn iris (flower, sun, ripples) as it is and adds only light, shadow and wetness.
"""
import sys, io, os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, label, distance_transform_edt, binary_dilation
mix1 = lambda a, b, t: a + (b - a) * t
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
srgb = lambda c: (lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055))(np.clip(c, 0, 1))
mix = lambda a, b, t: a + (b - a) * (t[..., None] if np.ndim(t) == 2 else t)
blur = lambda c, s: np.dstack([gaussian_filter(c[..., i], s) for i in range(c.shape[2])]) if c.ndim == 3 else gaussian_filter(c, s)

def fibres(a, r, seed=3):
    """fine threads from pupil to rim, in two sizes, never even"""
    g = np.random.default_rng(seed); f = np.zeros(a.shape); w = 0
    for n, k in ((23, 1.), (47, .8), (90, .5)):
        t = (a / (2 * np.pi) % 1) * n + .55 * np.sin(r * 5 + n); i = np.floor(t).astype(int); q = t - i; v = g.random(n + 1); L = g.uniform(.45, 1.1, n + 1); q = q * q * (3 - 2 * q); f += k * ((v[i % n] * (1 - q) + v[(i + 1) % n] * q) * smooth(1.25, .55, r / (L[i % n] * (1 - q) + L[(i + 1) % n] * q))); w += k
    return f / w

def unspot(c, e):
    """takes out the old hard white dots and closes the holes with the colours around them"""
    hi, lo_ = c.max(2), c.min(2); m = (lo_ > .80) | ((hi - lo_ < .10 * hi) & (lo_ > .45)); k, n = label(m); S = c.shape[0]; bad = np.zeros(m.shape, bool)
    for i in range(1, n + 1):
        q = k == i; s = q.sum() / S / S
        if 2e-5 < s < .035: bad |= q
    if not bad.any(): return c, e
    big = binary_dilation(bad, iterations=max(3, S // 60)); w = (~big).astype(float); o, p, left = c.copy(), e.copy(), big.copy()
    for s in (S / 120, S / 45, S / 20, S / 8):
        b = gaussian_filter(w, s); ok = left & (b > .12); d = np.maximum(b, 1e-6)[..., None]; cc, ee = blur(c * w[..., None], s) / d, blur(e * w[..., None], s) / d; o[ok], p[ok] = cc[ok], ee[ok]; left &= ~ok
    f = smooth(0, 1, gaussian_filter(big.astype(float), S / 200)); return mix(c, blur(o, S / 260), f), mix(e, blur(p, S / 260), f)

def alive(c, e, x, y, iris=(.12, .05, .62), pupil=None, light=(-.32, .36), fibre=1., shadow=1., glow=.5, glint=1., calm=0., wet=1., top=None, aspect=1., edge=.13):
    """c: colour (RGB or RGBA, linear), e: glow. top: height of the upper lid in the middle, for round eyeballs behind real lids. aspect: how much an iris is drawn wider than high. edge: width of the drawn lash line, as in eye_paint. Returns both, alive."""
    al = c[..., 3:] if c.shape[2] == 4 else None; c = np.array(c[..., :3], float); e = np.array(e[..., :3], float); S = c.shape[0]; px = 2.2 / S; c, e = unspot(c, e); ix, iy, ir = iris; X, Y = (x - ix) / aspect, y - iy; r = np.hypot(X, Y) / ir; a = np.arctan2(Y, X); lum = c @ np.array([.3, .59, .11]); live = 1. - calm
    pm = smooth(1.12, .88, np.hypot(X / (pupil[0] * ir), Y / (pupil[1] * ir))) if pupil else np.zeros(r.shape)
    # the opening between the lids and how far inside it we are
    if al is not None and al.min() < .5:
        A = al[..., 0] > .5; f_ = distance_transform_edt(np.pad(A, 1))[1:-1, 1:-1] * px; d = gaussian_filter(f_ - edge * (.55 + .75 * smooth(-.25, .25, y)) - .012, S * .004); O = d > 0; lash = np.median(c[A & (f_ < .035)], axis=0)      # the drawn lash line is `edge` wide
        yy = np.where(O, y, np.nan); up = np.nanmax(np.where(O.any(0), yy, -9), axis=0) if O.any() else np.zeros(S); lo = np.nanmin(np.where(O.any(0), yy, 9), axis=0); up, lo = np.nan_to_num(up, nan=0.), np.nan_to_num(lo, nan=0.); tall = max(.2, float(np.percentile((up - lo)[O.any(0)], 80))) if O.any() else 1.; on = np.nonzero(O.any(0))[0]; k_ = np.arange(S); far = smooth(.02, .11, np.minimum(k_ - on[0], on[-1] - k_) / S) if len(on) else 0.; keep = lambda h: np.interp(k_, on, h[on]); fill = lambda h: mix1(gaussian_filter(keep(h), S * .003), gaussian_filter(keep(h), S * .010), far) if len(on) else h      # the lid lines without steps
        dt, db = fill(up)[None] - y, y - fill(lo)[None]; inside = smooth(-.02, .035, d)
    else:
        tall = 1.15; t_ = top if top is not None else iy + ir * .80; dt = t_ - .22 * (x - ix) ** 2 - y; db = np.full(y.shape, 9.); d = np.full(y.shape, 9.); inside = np.ones(y.shape)
    ring = smooth(1.06, .94, r) * (1 - pm); o = c.copy(); g = e * glow
    # iris: threads, a paler collar round the pupil, a dark soft rim, light that gathers at the side away from the lamp
    L = np.array(light, float); u = L / np.linalg.norm(L); side = -(X * u[0] + Y * u[1]) / ir
    if live > 0:
        f = fibres(a, r); inner = np.hypot(X / (pupil[0] * ir), Y / (pupil[1] * ir)) if pupil else r * 9; collar = np.exp(-((inner - 1.28) / .22) ** 2) * (.6 + .8 * f); o *= (1 + ring * live * fibre * (f - .52) * 1.5)[..., None]; o = mix(o, o * 1.25 + .04, ring * live * fibre * collar * .55)
    deep = lambda q: np.clip(q, 0, 1) ** 1.7 * .62      # darker and richer, never grey
    rim = smooth(.66, 1.0, r) * smooth(1.14, 1.01, r); o = mix(o, deep(o), rim * (.85 if live > 0 else .45))
    pool = smooth(.05, .95, side) * smooth(1.02, .80, r) * smooth(.25, .55, r) * (1 - pm); top_ = o.max(2, keepdims=True) + 1e-4; o = mix(o, np.clip((o / top_) ** 1.15 * np.minimum(top_ * 1.7 + .06, 1.05), 0, 1.05), pool * .75); g = g * (.30 + .95 * pool + .35 * ring)[..., None]
    # the pupil is a hole: soft edge, a breath of the iris colour deep in its lower half
    if pupil:
        near = smooth(.30, .0, np.abs(np.hypot(X / (pupil[0] * ir), Y / (pupil[1] * ir)) - 1)); o = mix(o, blur(o, S * .0075), near); g = mix(g, blur(g, S * .0075), near); col = (o * (ring > .5)[..., None]).sum((0, 1)) / max(1, (ring > .5).sum()); o = o + (col * .06)[None, None] * (pm * smooth(-.1, .8, side / max(.2, pupil[1])))[..., None]
    # ball: darker where it turns away under the skin, shadow of the upper lid with a soft lower edge
    ao = smooth(-.01, .26 * min(1., tall), d); o = mix(deep(o) * .8, o, .25 + .75 * ao); sh = smooth(.62 * tall, .0, dt) ** 1.25 * .80 * shadow; o = mix(o, deep(o) * np.array([.42, .38, .56]), sh); g *= (1 - .92 * sh)[..., None] * (.35 + .65 * ao)[..., None]
    # wet: a thin line of light on the lower lid, broken and brighter below the lamp
    if wet and al is not None: w = np.exp(-((db - .045) / .024) ** 2) * inside * smooth(-1.05, -.2, x) * smooth(1.05, .3, x) * (.55 + .45 * np.sin(x * 9 + 1.)) * wet; o = mix(o, np.array([.92, .97, 1.]), w * .30); g = g + w[..., None] * .10
    # reflections: the bright sky as a wide faint veil, one soft window crossing the edge of the pupil, a small warm echo below
    lx, ly = ix + L[0] * ir * aspect, iy + L[1] * ir; room = smooth(.02, .14, dt) if al is not None else 1.
    veil = smooth(1.0, .72, r) * smooth(-.05, .75, -side) * smooth(1.05, .35, np.abs(X / ir + .05)) * room * inside; o = mix(o, np.array([.55, .72, 1.]), veil * (.060 - .055 * pm) * glint)
    t = np.radians(-14); p, q = (x - lx) * np.cos(t) + (y - ly) * np.sin(t), -(x - lx) * np.sin(t) + (y - ly) * np.cos(t); q = q + .9 * p * p / ir; w_, h_ = .135 * ir, .175 * ir; box = ((np.abs(p) / w_) ** 3 + (np.abs(q) / h_) ** 3) ** (1 / 3); win = smooth(1.32, .66, box) * (.50 + .50 * smooth(-.9, .8, q / h_)) * inside * glint; halo = np.exp(-(np.hypot(x - lx, y - ly) / (.42 * ir)) ** 2) * inside * glint
    if al is not None: win = win * smooth(.0, .05, d)
    o = mix(o, np.array([.80, .90, 1.]), halo * (.06 - .052 * pm)); o = mix(mix(c * .95, deep(c) * .6, smooth(.015, .09, np.abs(c - lash).max(2))), o, inside) if al is not None else o      # the painted lash line keeps its own colour
    o = mix(o, np.array([.97, .985, 1.]), win * .95); g = mix(g, np.array([.80, .84, .90]), win * .8)
    ex, ey = ix - L[0] * .95 * ir * aspect, iy - L[1] * 1.05 * ir; ec = np.exp(-(((x - ex) / (.15 * ir)) ** 2 + ((y - ey) / (.075 * ir)) ** 2)) * inside * glint; o = mix(o, np.clip(o * 1.8 + .30, 0, 1), ec * .55)
    out = np.clip(o, 0, 1); out = np.dstack([out, al]) if al is not None else out; return out, np.clip(g, 0, 1)

def model(path, out=None, show=None, rows=None, **k):
    import wonder
    g, V = wonder.load(path); done = 0
    for m in g['materials']:
        if not m['name'].startswith('eye'): continue
        pb = m['pbrMetallicRoughness']; tex = [pb.get('baseColorTexture'), m.get('emissiveTexture')]; src = [None if t is None else (lambda q: q.get('source', q.get('extensions', {}).get('EXT_texture_webp', {}).get('source')))(g['textures'][t['index']]) for t in tex]
        keep = lambda i: f'{path}.eye{i}'; old = bool(m.get('extras', {}).get('alive'))      # the untouched eyes are kept beside the model, so a second run starts from them again
        if old and not all(os.path.exists(keep(i)) for i in src if i is not None): print('STOP: the eyes of', path, 'are alive already and the untouched ones are not here. Build the model again, or use an untouched copy.'); return
        raw = {i: open(keep(i), 'rb').read() if old else bytes(V[g['images'][i]['bufferView']]) for i in src if i is not None}; read = lambda i: Image.open(io.BytesIO(raw[i])); C0 = read(src[0]); has = 'A' in C0.getbands(); S = C0.size; n = rows or max(1, round(S[1] / S[0] / 1.0)); c = lin(np.asarray(C0.convert('RGBA' if has else 'RGB'), float) / 255); 
        if has: c[..., 3] = np.asarray(C0.getchannel('A'), float) / 255
        e = lin(np.asarray(read(src[1]).convert('RGB').resize(S, Image.LANCZOS), float) / 255) if src[1] is not None else np.zeros((S[1], S[0], 3)); h = S[1] // n; co, eo = c.copy(), e.copy()
        for i in range(n): yy, xx = np.mgrid[0:h, 0:S[0]].astype(float); co[i * h:(i + 1) * h], eo[i * h:(i + 1) * h] = alive(c[i * h:(i + 1) * h], e[i * h:(i + 1) * h], (xx / (S[0] - 1) - .5) * 3, (.5 - yy / (h - 1)) * 2.2, **k)
        pic = lambda c, e: Image.fromarray((srgb(np.clip(c[..., :3] * .8 + e * .55, 0, 1) * (c[..., 3:] if has else 1) + (np.array([.18, .18, .20]) * (1 - c[..., 3:]) if has else 0)) * 255 + .5).astype(np.uint8)).crop((0, 0, S[0], h)).resize((900, 660), Image.LANCZOS)
        if show: s = Image.new('RGB', (1800, 660)); s.paste(pic(c, e), (0, 0)); s.paste(pic(co, eo), (900, 0)); s.save(show); print(show, 'size', S, 'rows', n); return
        def put(i, a, mode): b = io.BytesIO(); q = Image.fromarray((a * 255 + .5).clip(0, 255).astype(np.uint8), mode); q.save(b, 'PNG'); g['images'][i]['mimeType'] = 'image/png'; V[g['images'][i]['bufferView']] = b.getvalue()
        if not old and not out: [open(keep(i), 'wb').write(raw[i]) for i in raw]
        put(src[0], np.dstack([srgb(co[..., :3]), co[..., 3:]]) if has else srgb(co), 'RGBA' if has else 'RGB')
        if src[1] is not None: put(src[1], srgb(eo), 'RGB')
        pb['roughnessFactor'] = .85 if has else .6;      # the light on the eye is painted; a glossy skin on top would grey the pupil
        m.setdefault('extras', {})['alive'] = 1; done += 1
    if not done: sys.exit('no eye material found')
    wonder.store(out or path, g, V); print('eyes alive:', out or path)

if __name__ == '__main__':
    k = {}; num = lambda v: tuple(float(q) for q in v.split(',')) if ',' in v else float(v)
    for a in sys.argv[2:]: n, v = a.split('=', 1); k[n] = v if n in ('out', 'show') else int(v) if n == 'rows' else num(v)
    model(sys.argv[1], **k)
