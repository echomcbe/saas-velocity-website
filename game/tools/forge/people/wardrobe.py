"""Wardrobe: everything the people of the valleys put on. Built from the parts in wear.py; each piece takes its colours and leaves room for one idea of its own.
Order of dressing: trousers, boots, shirt or tunic, vest or coat, apron, belt, then collar, scarf, hat and small things."""
from wear import *

# ------------------------------------------------------------------ borders: every village has a sign that its people sew on their hems. u along the hem, v across it (-1..1), both in units of the band height
def _zig(u, v): return np.abs(v - (np.abs(u % 1 - .5) * 4 - 1) * .62) < .34
MOTIF = dict(
    wheat=lambda u, v: np.minimum(np.hypot((u % 1 - .5) * 1.9 - .28 * v, v % 1.0 * 1.5 - .75), np.hypot((u % 1 - .5) * 1.9 + .28 * v, v % 1. * 1.5 - .75)) < .42,
    flower=lambda u, v: (np.hypot((u % 1 - .5) * 2, v) < .52 + .22 * np.cos(5 * np.arctan2(v, (u % 1 - .5) * 2))) & (np.hypot((u % 1 - .5) * 2, v) > .20),
    leaf=lambda u, v: (np.hypot(((u % 1 - .5) * 2 - v * .5) * 1.9, v) < .82) & (np.abs((u % 1 - .5) * 2 - v * .5) > .07),
    bubble=lambda u, v: (np.abs(np.hypot((u % 1 - .5) * 2, v) - .55) < .17) | (np.hypot((u % 1 - .02) * 2, v - .55) < .22),
    bolt=lambda u, v: np.abs((u % 1 - .5) * 2 - np.where(v > 0, v * .6 - .28, v * .6 + .28)) < .24,
    zig=_zig, wave=lambda u, v: np.abs(v - .55 * np.sin(u * 6.283)) < .30,
    feather=lambda u, v: (np.hypot(((u % 1 - .5) * 2 - v * .8) * 2.3, v * .9) < .8) & (np.abs(((u % 1 - .5) * 2 - v * .8)) + .5 * np.abs(np.sin(v * 9)) * .12 > .09),
    flame=lambda u, v: np.abs((u % 1 - .5) * 2 + .22 * np.sin(v * 3.1)) < .52 * np.clip(.5 - v * .5, 0, 1) ** .7 * (v > -.9) + .0,
    snow=lambda u, v: (np.abs((u % 1 - .5) * 2) + np.abs(v) < .82) & (np.abs((u % 1 - .5) * 2) + np.abs(v) > .36),
    star=lambda u, v: (np.sqrt(np.abs((u % 1 - .5) * 2)) + np.sqrt(np.abs(v))) < .98,
    moon=lambda u, v: (np.hypot((u % 1 - .5) * 2, v) < .72) & (np.hypot((u % 1 - .5) * 2 - .36, v - .12) > .60), dot=lambda u, v: np.hypot((u % 1 - .5) * 2, v) < .46, ring=lambda u, v: np.abs(np.hypot((u % 1 - .5) * 2, v) - .55) < .18)
FAINT = lambda c, k: (C_(c) * (1 - k) + k * V(.5, .5, .5) * C_(c).mean() * 2)
dark = lambda c, k=.6: C_(c) * k
def light(c, k=.35): c = C_(c); return c + (V(.9, .86, .78) - c) * k

class Dress(Wear):
    motif = 'ring'
    # -------------------------------------------------------------- weights
    def cloak(s, m, y=.965, stiff=.80, wd=.014, mid=.085):
        """Weights for clothes that hang below the hips: they follow both legs softly and never split like trousers."""
        def w(P):
            G = m.groups(P); W = s.weigh(P, G, m.gn, wd); tr = G[:, m.gn.index('torso')]; ar = G[:, m.gn.index('arm')] if 'arm' in m.gn else tr + 9; t = (smooth(y, y - .22, P[:, 1]) * stiff * smooth(-.008, .008, ar - tr))[:, None]; hp = (smooth(y + .03, y - .02, P[:, 1]) * smooth(-.008, .008, ar - tr))[:, None]
            x = smooth(-mid, mid, P[:, 0])[:, None]; f = lambda c: s.chainw(P, ['hips', 'ba' + c, 'bb' + c], [0, .09, .12]); L = f('R') * x + f('L') * (1 - x); W = W * (1 - hp) + s.one(len(P), 'hips') * hp; return W * (1 - t) + L * t
        return w
    def inside(s, d=.004):
        """keep function: throws away faces that lie under what is already... to be called before the outer layer exists."""
        F_ = list(s.layers); return lambda c: np.min([f(c) for f in F_], 0) + d
    def covered(s, m, d=.006, part=None, zone=None, front=None):
        """Remove faces of earlier cloth parts that are buried under garment m."""
        for p in (part or [p for p in s.parts if p['mat'] in ('cloth', 'skin')]):
            c = p['v'][p['f']]; q = m(c.reshape(-1, 3)).reshape(-1, 3).max(1); k = q > -d
            if p['mat'] == 'skin' and not k.all(): k = k | (c[:, :, 1].max(1) > 1.36)
            if zone is not None and p['mat'] == 'cloth' and k.any(): k &= ~((q < .05) & zone(c.mean(1)))  # shirt tails and hips that would show through a coat
            if front is not None and p is getattr(s, 'slackp', None): k = k | (c[:, :, 2].mean(1) < front)
            p['f'] = p['f'][k]
            if p['mat'] == 'cloth' and len(p['f']):  # what stays close under the edge is tucked in, so nothing pokes through when the body moves
                u = np.unique(p['f']); q = m(p['v'][u]); w_ = np.clip(q + .010, 0, .010) * smooth(.006, -.002, q) * smooth(1.22, 1.14, p['v'][u][:, 1]); p['v'][u] -= p['n'][u] * w_[:, None]
        s.parts = [p for p in s.parts if len(p['f'])]
    # -------------------------------------------------------------- border painter
    def border(s, base, mark, y0, h, motif=None, raise_=.0006, round_=.155, both=True):
        """Trims for fabric(): a band at the hem from y0 to y0 + h with the village sign in it."""
        M = MOTIF[motif or s.motif]; band = lambda P, N: smooth(y0 + h + .0008, y0 + h - .0008, P[:, 1])
        def fig(P, N): a = np.arctan2(P[:, 0], P[:, 2]); u = a * round_ / (h * .92); u = u * (np.round(2 * np.pi * round_ / (h * .92)) / (2 * np.pi * round_ / (h * .92))); v = (P[:, 1] - y0 - h * .5) / (h * .40); return (M(u, v) & (np.abs(v) < 1)).astype(float)
        edge = lambda P, N: line(P[:, 1] - y0 - h, .0014)
        return ((band, base, raise_), (fig, mark, .0004), (edge, mark, .0008))
    def cuffs(s, end, h=.030, r=.09):
        """Trim function: the last h metres of a sleeve that ends at share end."""
        L = np.linalg.norm(s.E - s.S) + np.linalg.norm(s.W - s.E); return lambda P, N: smooth(end * L - h - .0008, end * L - h + .0008, s.armt(P)[0]) * (s.armt(P)[1] < r) * (np.abs(P[:, 0]) > .17)
    # -------------------------------------------------------------- body
    def slacks(s, col, y0=.335, patch=None, r=None, dirt=.5, tris=1250, hide=.972, stripe=None):
        tr = []
        if patch: k = lambda P: (lambda y, r_, a: np.hypot((y - s.K[1] - .004) * .92, a * .062) * np.where(np.cos(a) > 0, 1, 9))(*s.legt(P)); sq = lambda P: (lambda y, r_, a: np.maximum(np.abs(y - s.K[1] - .004) * .9, np.abs(a) * .062))(*s.legt(P)); d = sq; tr = [(lambda P, N: smooth(.050, .0485, d(P)), patch, .0012), (lambda P, N: stitch(d(P) - .0455, P[:, 1] + P[:, 0]), light(col, .7), .0006)]
        if stripe is not None: tr.append((lambda P, N: (lambda y, r_, a: smooth(.0065, .0055, np.abs(np.abs(a) - 1.65) * r_))(*s.legt(P)), stripe, .0006))
        L = s.b['limb'] ** .4; s.trousers(fabric(col, vary=.12, dirt=dirt, dirty=.30, trims=tr), r=r or (.086 * L, .063, .046), y1=.99, y0=y0, tris=tris, keep=lambda c: hide - c[:, 1]); s.slackp = s.parts[-1]
    def under(s, y0, d=.13):
        """Trouser legs high up under a dress are never seen: take them away, so that nothing comes through."""
        p = getattr(s, 'slackp', None)
        if p is not None: p['f'] = p['f'][p['v'][p['f']][:, :, 1].max(1) < max(y0 + d, .56)]
    def tuck(s, y0, deep=.012, most=.045, m=None):
        """The waist of the trousers goes under a hem at y0."""
        p = getattr(s, 'slackp', None)
        if p is None or not len(p['f']): return
        m = m or s.layers[-1]; v = p['v']; u = np.where(v[:, 1] > y0 - .045)[0]
        if not len(u): return
        for _ in range(2):
            P = v[u] * V(1, 0, 1) + V(0, 1, 0) * np.maximum(v[u][:, 1:2], y0 + .034); q = m(P); g = grad(m, P) * V(1, 0, 1); g /= np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-6); v[u] -= g * (np.clip(q + deep, 0, most) * smooth(y0 - .040, y0 + .004, v[u][:, 1]))[:, None]
    def shoes(s, col, top=.30, cuff=None, sole='#33261d', r=.064, tris=1700, toe=None, strap=None, dirt=0, slouch=1.):
        """cuff: None or a colour (fleece when it is light). toe: colour of the toe cap."""
        T = []
        if toe is not None: cp = lambda P, N: (lambda x, y, z: smooth(.074, .080, z - .012 * np.cos(x * 40)) * (y > .02))(*s.footxy(P)); cl = lambda P, N: (lambda x, y, z: line(z - .012 * np.cos(x * 40) - .074, .0016) * (y > .024))(*s.footxy(P)); T += [(cp, leather(toe, wear=.5), .0012), (cl, dark(toe, .5), -.0012)]
        T += [(lambda P, N: (lambda x, y, z: line(y - .034, .0014) * (z > -.2))(*s.footxy(P)), dark(col, .55), -.0008), (lambda P, N: smooth(.0235, .0215, P[:, 1]), leather(sole, .8, wear=.2))]
        if cuff is not None: T.append((lambda P, N: smooth(top - .046, top - .042, P[:, 1]), fleece(cuff) if C_(cuff).mean() > .35 else leather(cuff, wear=.4)))
        if dirt: mud = lambda P, N: smooth(dirt, dirt * .55, P[:, 1] + .06 * (noise3(P, 14., 3) - .5)) * .8; T.append((mud, '#5b4630', .0006))
        s.boots(leather(col, wear=.4, trims=T), top=top, r=r, cuff=.010 if cuff is not None else 0, cuffh=.040, tris=tris, slouch=slouch)
        if strap is not None:
            for sg in (1, -1): c = s.A + V(0, .028, 0); C = np.array([c + V(np.sin(a) * .056, .010 * np.cos(a), np.cos(a) * .058) for a in np.linspace(0, 2 * np.pi, 13)[:-1]]); Q = onto(s.bootm, C, .0025) * V(sg, 1, 1); D = unitn(Q - c * V(sg, 1, 1)) * V(1, 0, 1); s.band(Q[::sg], D[::sg], .009, .0026, 'bb' + 'LR'[sg > 0], leather(strap), 18)
    # -------------------------------------------------------------- upper clothes
    def shirt(s, col, trim=None, y0=.93, sleeve=.94, wide=0., collar=None, under=.004, tris=2300, hem=None, flare=.0, pat=None, cuffh=.028, neck=1.40, belt=None, folds=1., keep=None, long=False, placket=None, warm=None, armhole=None, thick=0., motif=None, weave=1., cufft=None, shoulder=None):
        """Shirt, tunic, smock, jumper or dress: one body with sleeves down to y0. sleeve: share of the arm it covers. hem: height of the trimmed border."""
        b = s.b; D = b['dp']; e = .008 + under + thick; m = Mix(.026); rows = []
        if y0 < .93: rows = [(y0, b['hi'] + .030 + flare, .140 * D + flare * .85 + b['belly'] * .35, -.006 + b['belly'] * .2), (.90, b['hi'] + .022 + flare * .25, .132 * D + flare * .2 + b['belly'] * .55, -.004 + b['belly'] * .3)]
        elif belt is None: rows = [(y0, max(b['hi'], b['wa']) + e + .004, .118 * D + e + b['belly'] * .7, -.004 + b['belly'] * .4), (1.02, max(lerp(b['hi'], b['wa'], .5), b['wa']) + e + .008, .108 * D + e + b['belly'] * .9, b['belly'] * .5)]
        m.add(s.torso(e, y0, neck + .010, rows=rows)); L = np.linalg.norm(s.E - s.S) + np.linalg.norm(s.W - s.E)
        if sleeve: m.add(s.sleeve(.061 + thick, .050 + thick + wide * .35, .041 + thick + wide, sleeve), 'arm'); m.also(s.elbow_folds(.0034 * folds, None, .036, .045)); m.also(s.elbow_folds(.0024 * folds, .085, .040, .05, 6.))
        if sleeve and sleeve < .8: m.also(lambda P: .0050 * smooth(.030, .024, np.abs(s.armt(P)[0] - sleeve * L + .022)) * (s.armt(P)[1] < .09) * (np.abs(P[:, 0]) > .17))  # rolled up
        if y0 < .93: m.also(s.pleats(1.0, y0, 8, .010 + flare * .10, 3.)); m.also(s.gather(.975, .0028, 22, .022))
        elif belt is None: m.also(s.gather(y0 + .03, .0030 * folds, 14, .035)); m.also(lambda P: .0030 * folds * np.sin((P[:, 1] + .03 * (noise3(P, 7., 2) - .5) + .012 * np.abs(P[:, 0])) / .046 * 6.283) * np.exp(-((P[:, 1] - 1.05) / .07) ** 2))
        T = []; tc = trim if trim is not None else dark(col, .7)
        if pat is not None: T.append(pat)
        if shoulder is not None: T.append((lambda P, N: smooth(-.001, .001, P[:, 1] - 1.315 - .02 * np.cos(np.clip(P[:, 0] * 14, -3.1, 3.1)) * np.where(P[:, 2] < 0, -1., .5)) * (s.armt(P)[0] < .05), shoulder, .0008))
        if placket is not None: T += [(lambda P, N: smooth(.0135, .0120, np.abs(P[:, 0])) * (P[:, 2] > 0) * (P[:, 1] > placket), tc, .0008), (lambda P, N: line(np.abs(P[:, 0]) - .0105, .0011) * (P[:, 2] > 0) * (P[:, 1] > placket), dark(tc, .6), -.0006)]
        if hem: T += list(s.border(tc, light(tc, .75) if C_(tc).mean() < .42 else dark(tc, .45), y0, hem, motif))
        elif y0 < 1.1: T += [(lambda P, N: line(P[:, 1] - y0 - .016, .0013) * (np.abs(P[:, 0]) < .30), dark(col, .55), -.0008)]
        if sleeve and cuffh: T += [(s.cuffs(sleeve, cuffh), cufft or tc, .0008), (lambda P, N: line(s.armt(P)[0] - sleeve * L + cuffh, .0014) * (s.armt(P)[1] < .09) * (np.abs(P[:, 0]) > .17), dark(tc, .6), -.0008)]
        X = s.S[0] + .30; lo, hi = (-X, min(y0, .84 if sleeve > .8 else y0) - .02, -.24 - b['belly']), (X, neck + .03, .24 + b['belly'] * 1.6); w = s.cloak(m) if y0 < .93 else None; s.garment(m, fabric(col, vary=.11, trims=T, warm=warm, weave=weave), lo, hi, tris, w=w, keep=keep, res=.0044); s.top = m = s.layers[-1]; s.y0 = y0
        if .84 < y0 < 1.0: s.tuck(y0)
        elif y0 <= .84: s.under(y0)
        if collar: s.collar(collar if not isinstance(collar, bool) else col)
        return m
    def opening(s, w):
        """Front opening as half widths per height: list of (y, half width)."""
        w = np.array(sorted(w), float); return lambda y: np.interp(y, w[:, 0], w[:, 1])
    def outer(s, col, trim, y0, open_, sleeve=.95, thick=.012, flare=.02, wide=0., tris=3300, split=None, lapel=None, hem=None, tab=None, folds=1., yoke=None, pat=None, back=True, pockets=None, motif=None, warm=None, ragged=0., armr=.050, patches=(), stiff=.80, piping=.0060, cuffh=.040, bulk=0., neck=1.412, leath=False):
        """Vest, jacket, coat or open robe that hangs over a shirt. open_: opening() of the front; sleeve 0 makes it a vest."""
        b = s.b; D = b['dp']; m = Mix(.028); be = b['belly']; bu = b.get('bust', 0); rows = [(y0, b['wa'] + .022 + thick, .104 * D + thick + .006 + be, be * .6)] if y0 > .98 else [(y0, b['hi'] + .030 + thick + flare, .128 * D + thick + flare + be * .55, -.010 + be * .25), (.92, b['hi'] + .018 + thick, .122 * D + thick + .004 + be * .75, -.006 + be * .4)]
        if .98 >= y0: rows.append((1.02, lerp(b['hi'], b['wa'], .62) + thick + .014, .106 * D + thick + be * .9, be * .55))
        if .98 >= y0: rows = [r for r in rows if not (r[0] == .92 and y0 > .90)]
        m.add(s.torso(.008 + thick, y0, neck, rows=[*rows, (neck, .078, .070, -.026)])); L = np.linalg.norm(s.E - s.S) + np.linalg.norm(s.W - s.E); w = open_
        if sleeve: m.add(s.sleeve(.060 + thick * .7, armr + thick * .5, .043 + thick * .5 + wide, sleeve), 'arm')
        else:
            sh_ = s.top if hasattr(s, 'top') else None; xl = lambda y: s.S[0] + np.interp(y, [1.16, 1.20, 1.25, 1.31, 1.36, 1.41], [.040, .012, -.012, -.022, -.030, -.040])
            if sh_ is not None: m.add(lambda P: sh_(P) - .0075 + .08 * smooth(1.25, 1.19, P[:, 1]), 'torso', .012)
            m.cut(lambda P: xl(P[:, 1]) - np.abs(P[:, 0]), .006)
        if w is not None: m.cut(lambda P: np.maximum(np.abs(P[:, 0]) - w(P[:, 1]), -P[:, 2]), .006)
        if split: m.cut(lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - .034 * np.clip((split - P[:, 1]) / max(split - y0, .01), 0, 1), P[:, 1] - split), P[:, 2]), .006)
        if ragged: m.cut(lambda P: np.where(s.armt(P)[1] > .075, P[:, 1] - y0 - ragged * np.clip(noise3(P * V(1, .2, 1), 17., 2) * 1.6 - .3, 0, 1), .05), .003)
        if sleeve: m.also(s.elbow_folds(.0038 * folds, None, .038, .048)); m.also(s.elbow_folds(.0028 * folds, .085, .042, .05, 6.))
        if y0 < .90: m.also(s.pleats(1.0, y0, 7, .013, 5.)); m.also(s.gather(1.0, .0026, 16, .03))
        elif y0 < 1.02: m.also(s.gather(y0 + .03, .0024, 14, .035))
        if bulk: m.also(lambda P: bulk * np.abs(np.sin((P[:, 1] + .010 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 3)) / .062 * np.pi)) * smooth(.13, .10, np.where(np.abs(P[:, 0]) > .16, 1, 0) * s.armt(P)[1]) - bulk * .5)  # quilted down
        T = []; tc = trim; P_ = piping
        if pat is not None: T.append(pat)
        if yoke is not None: yk = lambda P: P[:, 1] - 1.300 + .028 * np.cos(np.clip(P[:, 0] * 14, -3.1, 3.1)) * np.where(P[:, 2] < 0, 1., -.55); T += [(lambda P, N: smooth(-.001, .001, yk(P)) * (s.armt(P)[0] < .055), yoke, .0010), (lambda P, N: line(yk(P), .0016) * (s.armt(P)[0] < .055), dark(yoke, .5), -.0008)]
        for (px, py, pr, pc, bk) in patches: d_ = lambda P, px=px, py=py, pr=pr: np.maximum(np.abs(P[:, 0] - px + .15 * (P[:, 1] - py)), np.abs(P[:, 1] - py) * .9) - pr; on = lambda P, bk=bk: (P[:, 2] < 0) if bk else (P[:, 2] > 0); T += [(lambda P, N, d_=d_, on=on: smooth(.0008, -.0008, d_(P)) * on(P), pc, .0012), (lambda P, N, d_=d_, on=on: stitch(d_(P) + .0045, P[:, 0] + P[:, 1]) * on(P), light(pc, .7), .0008)]
        if hem: T += list(s.border(tc, light(tc, .75) if C_(tc).mean() < .42 else dark(tc, .45), y0, hem, motif, round_=.18))
        elif y0 < 1.2: T += [(lambda P, N: line(P[:, 1] - y0 - .020, .0013) * (s.armt(P)[1] > .08), dark(col, .5), -.0008)]
        if w is not None and P_: T.append((lambda P, N: smooth(P_ + .001, P_ - .0005, np.abs(P[:, 0]) - w(P[:, 1])) * (P[:, 2] > 0) * (P[:, 1] < 1.40), tc, .0012))
        if pockets: x, y, sz = pockets; T += [(lambda P, N: line(np.maximum(np.abs(np.abs(P[:, 0]) - x) - sz, np.abs(P[:, 1] - y) - sz * 1.05), .0015) * (P[:, 2] > 0), dark(col, .5), -.0010), (lambda P, N: smooth(.0008, -.0008, np.maximum(np.abs(np.abs(P[:, 0]) - x) - sz * 1.05, np.abs(P[:, 1] - y - sz * .95) - sz * .30)) * (P[:, 2] > 0), dark(col, .82), .0018)]
        if sleeve and cuffh: T += [(s.cuffs(sleeve, cuffh), tc, .0010), (lambda P, N: line(s.armt(P)[0] - sleeve * L + cuffh, .0016) * (s.armt(P)[1] < .10) * (np.abs(P[:, 0]) > .17), dark(tc, .6), -.0010)]
        X = s.S[0] + .31; lo = (-X, min(y0, .84 if sleeve > .8 else y0) - .02, -.26 - be); hi = (X, neck + .02, .26 + be * 1.6); zn = (lambda P: (P[:, 1] < 1.12) & (P[:, 1] > y0 + .035) & (np.abs(P[:, 0]) < s.S[0] + .035) & np.where(P[:, 2] > 0, np.abs(P[:, 0]) > (w(P[:, 1]) if w is not None else 0) + .020, np.abs(P[:, 0]) > (.055 if split else -1))); s.tuck(y0, most=.022, m=m) if .84 < y0 < 1.0 else None; s.covered(m, zone=zn if y0 < 1.0 else None); wt = s.cloak(m, stiff=stiff) if y0 < .93 else None; s.garment(m, (leather if leath else fabric)(col, trims=T, **(dict(wear=.5) if leath else dict(vary=.13, warm=warm, fade=.16))), lo, hi, tris, w=wt, res=.0044, keep=lambda c: np.where((np.abs(c[:, 0]) < .056) & (c[:, 1] > neck - .016), -1, 1)); s.out = s.layers[-1]; s.y0 = y0; s.wv = w; return s.out
    def skirt(s, col, trim=None, y0=.34, y1=1.03, flare=.09, tris=1300, hem=.05, pat=None, n=9, amp=.014):
        b = s.b; D = b['dp']; m = Mix(.02); m.add(loft([(y0, b['hi'] + .045 + flare, .150 * D + flare * .9, -.012), (.62, b['hi'] + .040 + flare * .45, .146 * D + flare * .4 + b['belly'] * .2, -.010), (.86, b['hi'] + .022, .128 * D + b['belly'] * .5, -.006 + b['belly'] * .2), (.97, lerp(b['hi'], b['wa'], .4) + .014, .112 * D + b['belly'] * .8, b['belly'] * .45), (y1, b['wa'] + .016, .106 * D + b['belly'] * .95, b['belly'] * .55)])); m.also(s.pleats(.95, y0, n, amp, 3., 1.2)); m.also(s.gather(.985, .003, 26, .03)); T = list(s.border(trim if trim is not None else dark(col, .7), light(trim if trim is not None else col, .7), y0, hem, round_=.20)) if hem else []
        if pat is not None: T.insert(0, pat)
        X = b['hi'] + flare + .09; s.under(y0); s.covered(m); s.garment(m, fabric(col, vary=.12, trims=T), (-X, y0 - .02, -.30 - flare * .3), (X, y1 + .02, .30 + flare * .3 + b['belly']), tris, w=s.cloak(m, .97, .86), res=.0046); s.sk = m; return m
    def belt(s, col, y=1.008, w=.0165, buckle='ring', tilt=-.006, edge=None, metal='#d9a441', t=.0036):
        C, D = s.skinline(y, 26, tilt, .0042, wide=w * .85); C = sum(np.roll(C, k_, 0) for k_ in (-1, 0, 1)) / 3; s.band(C, D, w, t, s.follow(), leather(col, wear=.5, trims=((lambda P, N: line(np.abs(P[:, 1] - y - tilt * np.cos(np.arctan2(P[:, 0], P[:, 2]))) - w * .74, .0010), edge if edge is not None else light(col, .5), .0004),)), 26); s.beltC, s.beltD = C, D; i = int(np.argmin(np.abs(np.arctan2(C[:, 0], C[:, 2])))); p, n = C[i] * V(0, 1, 1) + D[i] * .0045, unit(D[i] * V(.3, 1, 1))
        if buckle == 'ring': s.ringclasp(p, n, w * 1.35, .0042, brass(metal), wt='hips'); s.strap([p + V(-.004, 0, 0), p + V(.028, -.001, -.002), p + V(.050, -.004, -.006)], w * .5, .0022, 'hips', leather(dark(col, .8)), 7, .0065)
        elif buckle == 'plate': q = Sdf(g='hips', mir=False, k=.004); q.slab(p - V(.010, 0, 0), p + V(.010, 0, 0), w * 1.05, w * 1.05, n, .28); s.garment(q, brass(metal), p - .05, p + .05, 160, .0028, 1.2)
        return C, D
    def sash(s, col, y=1.02, h=.040, ends=True, knot=-.45):
        C, D = s.skinline(y, 26, -.008, .003); C = sum(np.roll(C, k_, 0) for k_ in (-1, 0, 1)) / 3; fo = lambda P, N: line(((P[:, 1] + .012 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 2)) / .017 % 1 - .5) * .017, .0026); s.band(C, D, h, .0060, s.follow(), fabric(col, trims=((fo, dark(col, .62), -.0014),)), 26, prof=[(-1, -1), (1, -1), (.82, .9), (0, 1.2), (-.82, .9)]); s.beltC, s.beltD = C, D
        if ends:
            i = int(np.argmin(np.abs(np.arctan2(C[:, 0], C[:, 2]) - knot))); p = C[i] + D[i] * .008; s.ball(p, .021, 'hips', fabric(col), n=8, sq=(1, 1, 1))
            for dx, L in ((-.018, .24), (.014, .19)): f = s.hull; Q = np.array([p + V(dx * t * 1.4, -L * t, .004) for t in (0, .25, .6, 1.)]); Q = onto(f, Q, .008); Q[0] = p; s.swept('cloth', sweep2(Q, flatp(1, 1), 8, D[i], w=[.010, .017, .021, .023], h=[.006, .0035, .003, .003]), 'hips' if L < .1 else (lambda v: s.group(v, 'skirt')), fabric(col, trims=((lambda P, N, e=Q[-1][1]: smooth(e + .020, e + .017, P[:, 1]), light(col, .6)),)))
    def apron(s, col, bib=True, y0=.56, w=.150, trim=None, pocket=True, leath=False, strap=None, stain=None, tris=900):
        """A flat front piece over what is worn: bib, neck strap, waist tie and one big pocket."""
        b = s.b; D = b['dp']; F_ = list(s.layers); base = loft([(y0, b['hi'] + .055, .158 * D + b['belly'] * .4, -.004), (.80, b['hi'] + .034, .142 * D + b['belly'] * .6, -.002 + b['belly'] * .2), (1.0, b['hi'] + .010, .108 * D + b['belly'], b['belly'] * .5)]); body = lambda P: np.min([f(P) for f in F_], 0); bw = s.opening([(y0, w + .020), (.95, w), (1.03, w * .92), (1.06, w * .72), (1.29, w * .56), (1.4, w * .54)]); top = 1.285 if bib else 1.03
        reg = lambda P: smax(smax(np.abs(P[:, 0]) - bw(P[:, 1]), P[:, 1] - top, .02), smax(y0 - P[:, 1] + .10 * (np.abs(P[:, 0]) / w) ** 4 * .4, .02 - P[:, 2], .01), .01); sh = lambda P: np.where(P[:, 1] > 1.02, body(P) - .010, smin(body(P) - .010, base(P), .012)); m = Mix(); m.add(lambda P: smax(sh(P), reg(P), .005)); m.also(s.pleats(1.0, y0, 6, .008, 8.)); tc = trim if trim is not None else light(col, .35)
        T = [(lambda P, N: line(reg(P) + .008, .0022) * (P[:, 2] > .03), tc, .0006)]
        if pocket: T += [(lambda P, N: line(np.maximum(np.abs(P[:, 0]) - .078, np.abs(P[:, 1] - .845) - .055), .0018) * (P[:, 2] > 0), dark(col, .55), -.0012), (lambda P, N: line(P[:, 0], .0014) * (np.abs(P[:, 1] - .845) < .055), dark(col, .55), -.0010)]
        if stain is not None: T.append((lambda P, N: smooth(.58, .70, noise3(P + 3, 17., 3)) * .55, stain))
        X = w + .06; s.covered(m, .004, front=.04); s.garment(m, (leather if leath else fabric)(col, trims=T), (-X, y0 - .02, .0), (X, top + .03, .32 + b['belly'] * 1.5), tris, w=s.cloak(m, 1.0), res=.0042); st = leather(strap or dark(col, .7))
        for sg in (1, -1):
            if bib: s.strap([V(sg * w * .52, top - .012, .13), V(sg * .080, 1.355, .07), V(sg * .072, 1.405, -.02), V(sg * .040, 1.34, -.12), V(-sg * .03, 1.18, -.14), V(-sg * .10, 1.04, -.12)], .0100, .0028, s.near, st, 16, .004)
        C, D_ = s.skinline(1.020, 22, 0, .003); s.band(C, D_, .0085, .0026, s.follow(), st, 22)
        return m
    # -------------------------------------------------------------- necks
    def collar(s, col, h=.030, r=.074, open_=.30, y=1.404, flap=.0, trim=None, wt='chest', fur=False):
        """Stand-up collar with a gap at the front; flap > 0 folds it down over the shoulders."""
        a = np.linspace(open_, 2 * np.pi - open_, 15); nk = lerp(1., s.F['neck'], .5); q = r * nk * .84; C = np.array([V(np.sin(t) * q * 1.04, y - .020 * np.cos(t) + .006, -.022 + np.cos(t) * q * .96) for t in a]); out = unitn((C - V(0, 0, -.022)) * V(1, 0, 1)); pt = fleece(col) if fur else fabric(col, trims=((lambda P, N: 0 * P[:, 0], '#000000'),) if trim is None else ((lambda P, N: line(s._cl(P) - h * .86, .003), trim, .0006),))
        s._cl = lambda P: P[:, 1] - (y - .020 * np.cos(np.arctan2(P[:, 0], P[:, 2] + .022)) + .006)
        if fur:
            Q = np.array([V(np.sin(t) * q * 1.32, y - .036 * np.cos(t) - .002, -.022 + np.cos(t) * q * 1.32) for t in a]); Q = lerp(Q, onto(s.hull, Q, .009), .85); Q = np.vstack([Q[:1], (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4, Q[-1:]]); m = sweep2(Q, circle(8), 20, (0, 1, 0), w=np.r_[.020, np.full(6, .032), .020], h=np.r_[.018, np.full(6, .028), .018]); return s.swept('cloth', m, wt, pt, tex=1.2)
        o_ = len(s.parts)
        if not flap: s.swept('cloth', s._collar_mesh(C, out, h, .15, .0052), wt, pt, tex=1.2); s.collars = getattr(s, 'collars', []) + s.parts[o_:]; return s.parts[-1]
        s.swept('cloth', s._collar_mesh(C, out, h, .20, .0050), wt, pt, tex=1.2); C2 = C + out * (.0060 + h * .20) + V(0, h * .98, 0); s.swept('cloth', s._collar_mesh(C2, out, -flap, .70, .0050, taper=.8), wt, pt, tex=1.2); s.collars = getattr(s, 'collars', []) + s.parts[o_:]; return s.parts[-1]
    def _collar_mesh(s, C, out, h, lean, t, taper=1.):
        """A band that stands on the line C: height h (down when negative), leaning outwards in a soft curve."""
        n = len(C); e = np.minimum(np.linspace(0, 1, n), np.linspace(1, 0, n)); k = lerp(taper, 1., smooth(0, .18, e))[:, None] if h > 0 else lerp(1.30, 1., smooth(0, .22, e))[:, None]; us = (0, .4, .75, 1.); L_ = [C + V(0, 1, 0) * h * k * u + out * abs(h) * lean * k * (np.sin(u * np.pi / 2) if h < 0 else u ** 1.6) for u in us]
        if h > 0: bk = smooth(.35, -.35, out[:, 2])[:, None]; L_[0] = L_[0] - V(0, .024, 0) * bk + out * .012 * bk  # at the nape the band goes down under the coat
        r = L_ + [q + out * t * (.7 if i in (0, 3) else 1.) for i, q in reversed(list(enumerate(L_)))]; m = len(r); v = np.stack(r, 1).reshape(-1, 3); f = []
        for i in range(n - 1):
            for j in range(m): a, b_, c, d = i * m + j, i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m; f += [[a, b_, c], [b_, d, c]]
        for i in (0, n - 1): q = [i * m + j for j in range(m)]; z_ = [[q[j], q[j + 1], q[m - 2 - j]] for j in range(3)] + [[q[j], q[m - 2 - j], q[m - 1 - j]] for j in range(3)]; f += z_ if i else [w[::-1] for w in z_]
        f = np.array(f); vn = normals(v, f); mid = np.repeat(np.stack(r, 1).mean(1), m, 0); f = f if (vn * (v - mid)).sum() > 0 else f[:, ::-1]; z = np.zeros(len(v)); return v, f, np.repeat(np.linspace(0, 1, n), m), z
    def lapels(s, col, w=.050, y0=1.18, y1=1.385, sg_=(1, -1)):
        """Turned-back front edges of a coat."""
        ys = np.linspace(y0, y1, 11)
        for sg in sg_:
            f = s.out; A = []; B_ = []
            for i, y in enumerate(ys): x = s.wv(y) + .003; k = np.interp(i / 2, range(6), (.10, .55, .9, 1.0, .80, .62)) * w; p, n = s.front(sg * x, y, f, .0045); q, n2 = s.front(sg * (x + k), y + .012 * (i > 5), f, .0125); A.append(p); B_.append(q)
            A, B_ = np.array(A), np.array(B_); v = np.stack([A, B_, B_ - V(0, 0, .006), A - V(0, 0, .004)], 1).reshape(-1, 3); F_ = []
            for i in range(10):
                for j in range(4): a, b_, c, d = i * 4 + j, i * 4 + (j + 1) % 4, (i + 1) * 4 + j, (i + 1) * 4 + (j + 1) % 4; F_ += [[a, b_, c], [b_, d, c]]
            F_ += [[0, 2, 1], [0, 3, 2], [40, 41, 42], [40, 42, 43]]; F_ = np.array(F_); nn = normals(v, F_); F_ = F_ if nn[0::4, 2].sum() + nn[1::4, 2].sum() > 0 else F_[:, ::-1]; s.swept('cloth', (v, F_, np.zeros(len(v)), np.zeros(len(v))), 'chest', fabric(col, trims=()), tex=1.2)
    def buttons(s, ys, x=.0, col='#d9a441', r=.0068, f=None, wt=None, metal=True, back=False):
        for y in ys: p, n = s.front(x, y, f or s.layers[-1], .0015, back); z = unit(np.cross(n, V(0, 1, 0))); m = lathe(p, n, [(.0005, -.002), (r, -.002), (r * .95, .0022), (r * .55, .0030), (.0005, .0024)][::1], 9); s.swept('cloth', m, wt or s.near, brass(col) if metal else flat_(col, .5), tex=.9)
    def scarf(s, col, tip=None, loops=2, big=1., tail=(1,), L=.30, clasp=None, tris=1300, pat=None):
        """Soft loops round the neck, tails on bones that swing."""
        nk = s.F['neck'] * .5 + .5; Sc = Sdf(g='sc', mir=False, k=.010); sets = [(1.398, .094 * nk, .026, -.012, -.022, 0), (1.426, .080 * nk, .024, -.020, -.020, .5)][:loops]
        for y, r, th, z, tilt, ph in sets: a = np.linspace(0, 2 * np.pi, 15); Sc.chain([V(np.sin(q + ph) * r, y + tilt * np.cos(q + ph), z + np.cos(q + ph) * r * 1.02) for q in a], [th * big * (1 + .08 * np.sin(i * 2.1)) for i in range(15)], .014)
        fo = lambda P: (lambda a, n: .0030 * np.sin((P[:, 1] + .012 * np.sin(a * 2 + 1) + n * .022) / .0265 * 2 * np.pi))(np.arctan2(P[:, 0], P[:, 2] + .012), noise3(P, 10., 2) - .5); M = Mix(); M.add(Sc, 'chest'); M.also(fo); c0, c1 = C_(col), C_(tip if tip is not None else dark(col, .6))
        def pt(P, N, a): n1 = noise3(P, 22., 3); g_ = fo(P) / .0030; c = mix(np.tile(c0, (len(P), 1)), np.tile(dark(col, .55), (len(P), 1)), smooth(.35, 1.1, .5 - .5 * g_ + .25 * (n1 - .5)) * .55) * (1 + .16 * (n1 - .5))[:, None]; return c.clip(0, 1), (noise3(P, 300., 2) - .5) * .0004, np.full(len(P), .84)
        def sw(v): t = smooth(1.395, 1.455, v[:, 1])[:, None] * .75; return s.one(len(v), 'chest') * (1 - t) + s.one(len(v), 'neck') * t
        s.garment(M, pt, (-.18, 1.31, -.19), (.18, 1.50, .17), tris, .0036, 1.1, w=sw); s.scm = M = s.layers[-1]
        for p in getattr(s, 'collars', []): p['f'] = p['f'][p['v'][p['f']].mean(1)[:, 1] > (1.428 if loops == 1 else 1.452)]  # a collar under a scarf shows above it only
        s.parts = [p for p in s.parts if len(p['f'])]
        for i, sg in enumerate(tail):
            p, n = s.front(sg * .035, 1.385, M, .004); f = s.hull; Q = np.array([p, p + V(sg * .012, -.045, .0)] + [V(p[0] + sg * (.018 + .010 * t), p[1] - .045 - L * t, .12) for t in (.35, .7, 1.)]); Q[2:] = onto(f, Q[2:], .019); bn = [f'scarf{i * 3 + j}' for j in range(2)]; s.bone(bn[0], 'chest', Q[1]); s.bone(bn[1], bn[0], Q[3]); w1 = .034 * big; m = sweep2(Q, flatp(1, 1), 14, (0, 0, 1), w=[.016, .024 * big, .030 * big, w1, w1], h=[.010, .0065, .0050, .0045, .0042])
            def tl(P, N, a, e=Q[-1]): t = a[:, 0]; n1 = noise3(P, 20., 3); c = mix(np.tile(c0, (len(P), 1)), np.tile(c1, (len(P), 1)), smooth(.45, .75, t)) * (1 + .14 * (n1 - .5))[:, None]; c = mix(c, light(col, .75), np.maximum(line(t - .93, .010), line(t - .80, .006))); return c.clip(0, 1), (noise3(P, 300., 2) - .5) * .0004, np.full(len(P), .84)
            s.swept('cloth', m, lambda v, bn=bn: s.chainw(v, ['chest', *bn], [0, .02, .05]), tl)
        if clasp is not None: p, n = s.front(.0, 1.392, M, .0075); s.ringclasp(p, unit(n * V(1, .3, 1)), .020, .0046, brass(clasp), seg=18)
    def shawl(s, col, trim, y=1.17, tris=1500, fringe=True, pin=None, point=.10, hem=.026, thick=.014, motif=None):
        """Cloth round the shoulders, pointed at the back."""
        m = Mix(.03); m.add(s.torso(.020 + thick, y - .16, 1.425, rows=[(1.425, .078, .070, -.026)])); m.add(s.sleeve(.074 + thick * .4, .070, .066, .46, cap=.072), 'torso'); e = lambda P: P[:, 1] - (y + .050 * smooth(.10, .26, np.abs(P[:, 0])) - .020 * smooth(.12, .0, np.abs(P[:, 0])) - point * smooth(.17, .0, np.abs(P[:, 0])) * (P[:, 2] < -.02)); m.cut(lambda P: e(P), .005); m.also(s.pleats(1.38, y - .06, 6, .010, 9.)); m.also(lambda P: .0026 * np.sin((P[:, 1] + .9 * np.abs(P[:, 0]) * .5 + .02 * noise3(P, 9., 2)) / .034 * 6.283) * smooth(1.42, 1.30, P[:, 1]))
        def w(P): a = s.group(P, 'arm'); t = (smooth(.05, .16, s.armt(P)[0]) * smooth(.14, .20, np.abs(P[:, 0])) * .75)[:, None]; return s.group(P, 'torso') * (1 - t) + a * t
        M = MOTIF[motif or s.motif]; fig = lambda P, N: (M(np.arctan2(P[:, 0], P[:, 2]) * .24 / (hem * .95), (e(P) - hem * .5) / (hem * .42)) & (np.abs(e(P) - hem * .5) < hem * .42)).astype(float); T = [(lambda P, N: smooth(hem + .0008, hem - .0008, e(P)), trim, .0008), (fig, light(trim, .75) if C_(trim).mean() < .4 else dark(trim, .4), .0004)]
        s.covered(m, .006); X = s.S[0] + .20; s.garment(m, fabric(col, vary=.15, weave=1.6, trims=T), (-X, y - .20, -.27), (X, 1.44, .27), tris, .0046, w=w, keep=lambda c: np.where((np.hypot(c[:, 0], c[:, 2] + .026) < .066) & (c[:, 1] > 1.408), -1, 1)); s.shw = s.layers[-1]
        if fringe:
            for a in np.linspace(-np.pi, np.pi, 27)[:-1]:
                d = V(np.sin(a), 0, np.cos(a)); q = None
                for yy in np.arange(y - .16, y + .10, .004):
                    r = np.linspace(.40, .06, 60); P = V(0, yy, -.01) + d * r[:, None]; i = np.nonzero(m(P) < 0)[0]
                    if len(i): q = P[i[0]]; break
                if q is not None: s.swept('cloth', sweep2([q + V(0, .006, 0) - d * .003, q - V(0, .026, 0) + d * .001], circle(4), 2, (0, 0, 1), w=[.0030, .0018], h=[.0030, .0018]), w, fabric(trim), tex=.6)
        if pin is not None: p, n = s.front(0, 1.365, m, .006); s.ringclasp(p, n, .017, .0040, brass(pin), seg=16)
    # -------------------------------------------------------------- heads
    def hatline(s, front=.215, slope=.16): return lambda P: (lambda q: q[:, 1] - front - slope * (q[:, 2] - .30))((P - s.hc) / s.H)  # head units above the brim
    def crop(s, f, d=.004):
        """Hair under a hat goes away."""
        for p in s.parts:
            if p['mat'] == 'hair': c = p['v'][p['f']].mean(1); p['f'] = p['f'][f(c) > -d]
        s.parts = [p for p in s.parts if len(p['f'])]
    def frame_(s, front, slope): c = s.h(0, front + slope * (-.05 - .30), -.045); up = unit(V(0, 1, -slope)); fw = unit(np.cross(V(1, 0, 0), up)); return c, up, fw
    def hat(s, kind, col, band=None, **o):
        H = s.H; col2 = band if band is not None else dark(col, .5); s.hatk = kind
        if kind in ('wide', 'straw', 'cone', 'sun'):
            fr, sl = o.get('front', .235), o.get('slope', .20); c, up, fw = s.frame_(fr, sl); R = np.stack([V(1, 0, 0), up, fw]); lc = lambda P: (P - c) @ R.T / H; B = o.get('brim', .74 if kind != 'sun' else .80); tall = o.get('tall', .30); cw = o.get('crown', .385)
            def f(P):
                q = lc(P); a = np.arctan2(q[:, 0], q[:, 2]); r = np.hypot(q[:, 0] / 1.0, (q[:, 2] - .01) / 1.10); wob = .030 * np.cos(2 * a) * smooth(.4, .8, r) + .014 * np.sin(3 * a + 1) * smooth(.4, .8, r) - o.get('droop', .06) * smooth(.40, .80, r) ** 2
                if kind == 'cone': y = tall * (1 - r / B) + .01; return smax(np.abs(q[:, 1] - y) - .016, r - B, .015) * H
                br = smax(np.abs(q[:, 1] - wob) - .013, r - B, .016); t = np.clip(q[:, 1] / tall, 0, 1); rr = cw * (1 - .16 * t ** 2); dent = .06 * np.exp(-(q[:, 0] / .10) ** 2) * o.get('dent', 1.); cr = smax(r - rr, np.abs(q[:, 1] - (tall - dent) * .5) - (tall - dent) * .5, .07); return smin(br, cr, .03) * H
            cut = lambda P: smax(s.hs(P) - .012 * H, lc(P)[:, 1] * H - .10 * H, .01); m = Mix(); m.add(f, 'head'); m.cut(lambda P: np.maximum(np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.10) - cw * .88, np.maximum(lc(P)[:, 1] - tall * .55, -lc(P)[:, 1] - .3)) * H, .004) if kind != 'cone' else None
            wv = lambda P: (lambda q: np.sin(np.arctan2(q[:, 0], q[:, 2]) * 64 * np.where(np.hypot(q[:, 0], q[:, 2]) > .5, 1.5, 1.)) * np.sin((np.hypot(q[:, 0], q[:, 2]) + q[:, 1]) / .026 * np.pi))(lc(P)); T = []
            if kind != 'cone': T = [(lambda P, N: smooth(.092, .088, lc(P)[:, 1]) * smooth(.012, .018, lc(P)[:, 1]) * (np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.1) < cw * 1.10), col2, .0010)]
            if kind in ('straw', 'cone', 'sun'):
                def pt(P, N, a): z = fabric(col, trims=T, weave=.3)(P, N, a); q = wv(P); k = np.ones(len(P)) if not T else 1 - T[0][0](P, N); return (z[0] * (1 + .16 * q * k)[:, None]).clip(0, 1), z[1] + .0012 * q * k, np.full(len(P), .8)
            else: pt = (leather if o.get('leather') else fabric)(col, trims=T)
            X = B * H * 1.15; s.crop(lambda P: np.where(lc(P)[:, 1] > .0, -1, 1) if kind != 'cone' else np.where(lc(P)[:, 1] > tall * (1 - np.hypot(lc(P)[:, 0], lc(P)[:, 2]) / B) - .02, -1, 1)); s.garment(m, pt, c - V(X, .16 * H + .02, X * 1.1), c + V(X, tall * H * 1.35 + .03, X * 1.1), o.get('tris', 1500), .0036, 1.0, w='head'); s.hatf = m; s.hatc = (c, R)
            if kind == 'cone':
                for sg in (1, -1): s.swept('cloth', sweep2([c + R.T @ (V(sg * .36, .04, .06) * H), s.h(sg * .30, -.20, .06), s.h(sg * .10, -.46, .16)], circle(5), 8, (0, 0, 1), w=.0022, h=.0022), 'head', fabric(col2))
        elif kind == 'cap':  # captain or guard: soft crown, hard band, short visor
            fr, sl = .185, .12; c, up, fw = s.frame_(fr, sl); R = np.stack([V(1, 0, 0), up, fw]); lc = lambda P: (P - c) @ R.T / H; m = Mix(); bh = o.get('band_h', .105)
            def f(P): q = lc(P); r = np.hypot(q[:, 0], (q[:, 2] - .0) / 1.14); band = smax(np.abs(r - .355) - .012, np.abs(q[:, 1] - bh * .5) - bh * .5, .01); top = smax((np.sqrt((r / .455) ** 2 + ((q[:, 1] - bh - .055 - .05 * smooth(-.3, .4, q[:, 2])) / .115) ** 2) - 1) * .115, -(q[:, 1] - bh * .8), .02); return smin(smax(r - .366, np.abs(q[:, 1] - bh * .5) - bh * .5, .01), top, .015) * H
            def vis(P): q = lc(P); r = np.hypot(q[:, 0] / .37, (q[:, 2] - .22) / .37); return smax(np.abs(q[:, 1] + .010 + .9 * np.maximum(q[:, 2] - .36, 0) ** 1. * .42 + .35 * q[:, 0] ** 2) - .012, smax((r - 1) * .37, .33 - q[:, 2] - .30 * np.abs(q[:, 0]) * 0, .01), .010) * H
            m.add(f, 'head'); m.add(vis, 'head', .003); m.cut(lambda P: np.maximum(np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.14) - .335, np.maximum(lc(P)[:, 1] - bh, -lc(P)[:, 1] - .2)) * H, .003); T = [(lambda P, N: smooth(bh + .004, bh - .004, lc(P)[:, 1]) * (np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.14) < .372), col2, .0006), (lambda P, N: smooth(.40, .41, lc(P)[:, 2]) * smooth(.03, .01, lc(P)[:, 1]), leather('#1d1a1f', .32)), (lambda P, N: line(lc(P)[:, 1] - bh, .012) * (np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.14) < .385), o.get('cord', '#d9b13a'), .0010)]
            X = .60 * H; s.crop(lambda P: np.where(lc(P)[:, 1] > .0, -1, 1)); s.garment(m, fabric(col, trims=T), c - V(X, .20 * H, X), c + V(X, .42 * H, X * 1.25), 1300, .0032, 1.2, w='head'); s.hatc = (c, R); p = c + R.T @ (V(0, bh * .62, .425) * H); s.swept('cloth', torus(p, unit(fw), .016, .0035, 14, 6), 'head', brass()); s.ball(p, .008, 'head', brass(), n=7)
        elif kind == 'wrap':  # cloth wound round the head
            fr, sl = o.get('front', .235), o.get('slope', .30); y = s.hatline(fr, sl); fat = o.get('fat', .060); tw = lambda P: (lambda q: np.sin((q[:, 1] * 1.0 + .42 * q[:, 0] * np.where(q[:, 2] > -.1, 1, -1) + .10 * q[:, 2]) / .105 * 2 * np.pi + 1.5 * noise3(P, 9., 2)))((P - s.hc) / H); up_ = o.get('tall', .06)
            f = lambda P: smax(s.hs((P - s.hc) * V(1, 1 / (1 + up_), 1) + s.hc) - (fat + .020 * tw(P) * smooth(0., .10, y(P)) + .018 * np.exp(-((y(P) - .04) / .05) ** 2)) * H, -y(P) * H, .02 * H); m = Mix(); m.add(f, 'head'); ear = lambda P: s.hs(P)
            s.crop(lambda P: np.where(y(P) > .015, -1, 1)); s.garment(m, fabric(col, vary=.12, trims=((lambda P, N: smooth(.0, -.7, tw(P)) * .55 * smooth(0., .05, y(P)), dark(col, .55)), (lambda P, N: smooth(.050, .044, np.abs(y(P) - .045)), col2, .0008))), s.h(-.56, -.10, -.66), s.h(.56, .84, .52), 1500, .0038, 1.1, w='head', keep=lambda c: s.hs(c) - .002); s.hatf = m
            if o.get('knot'):  # tied at the back or on top
                k = s.h(*o['knot']); s.ball(k, .040 * H / .27, 'head', fabric(col), n=9)
                for dx in (-1, 1): s.swept('cloth', sweep2([k, k + V(dx * .035, .030 if o['knot'][1] > .3 else -.045, -.012), k + V(dx * .055, .040 if o['knot'][1] > .3 else -.11, -.010)], flatp(1, 1), 6, (0, 0, 1), w=[.012, .021, .009], h=.005), 'head', fabric(col))
        elif kind == 'fur':  # flaps down
            y = s.hatline(.19, .10); m = Mix(); ph = lambda P: (lambda q: np.abs(np.arctan2(q[:, 0], q[:, 2])))((P - s.hc) / H); low = lambda P: y(P) + .46 * smooth(.95, 1.35, ph(P)) * smooth(2.35, 1.95, ph(P)) + .16 * smooth(2.0, 2.6, ph(P)); m.add(lambda P: smax(s.hs(P) - (.085 + .03 * smooth(.12, .0, y(P)) + .014 * noise3(P, 40., 2)) * H, -low(P) * H, .035 * H), 'head'); br = lambda P, N: smooth(.13, .115, y(P)); s.crop(lambda P: np.where(low(P) > .0, -1, 1)); s.garment(m, fabric(col, trims=((br, fleece(col2), .0015), (lambda P, N: line(y(P) - .125, .010), dark(col, .5), -.001))), s.h(-.60, -.52, -.68), s.h(.60, .80, .56), 1500, .0040, 1.1, w='head', keep=lambda c: s.hs(c) - .002)
        elif kind == 'helmet':
            fr, sl = .20, .14; c, up, fw = s.frame_(fr, sl); R = np.stack([V(1, 0, 0), up, fw]); lc = lambda P: (P - c) @ R.T / H; m = Mix(); big = o.get('big', 1.); f = lambda P: (lambda q, r: smin(smax((np.sqrt((r / (.455 * big)) ** 2 + (q[:, 1] / (.47 * big)) ** 2) - 1) * .44, -q[:, 1], .01), smax(np.abs(q[:, 1] + .02 * np.cos(2 * np.arctan2(q[:, 0], q[:, 2]))) - .015, r - .56 * big, .012), .03))(lc(P), np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.10)) * H; m.add(f, 'head'); m.cut(lambda P: (lambda q, r: np.maximum(np.sqrt((r / (.42 * big)) ** 2 + (q[:, 1] / (.43 * big)) ** 2) - 1, -9))(lc(P), np.hypot(lc(P)[:, 0], lc(P)[:, 2] / 1.10)) * .42 * H, .004); rid = lambda P, N: line(np.abs(lc(P)[:, 0]) - .035, .010) * (lc(P)[:, 1] > .05); X = .68 * H * big
            m.also(lambda P: .022 * H * np.exp(-(lc(P)[:, 0] / .045) ** 2) * smooth(.05, .14, lc(P)[:, 1])); pt = (lambda P, N, a: (lambda z: (z[0], z[1] - .0008 * rid(P, N), z[2], z[3], z[4] * .75))(brass(col, .40)(P, N, a))) if o.get('metal', 1) else leather(col, .45, trims=((rid, dark(col, .6), -.001),)); s.crop(lambda P: np.where(lc(P)[:, 1] > .0, -1, 1)); s.garment(m, pt, c - V(X, .12 * H, X * 1.15), c + V(X, .62 * H * big, X * 1.15), 1200, .0036, 1.1, w='head')
            if o.get('lamp'): p = c + R.T @ (V(0, .20, .47 * big) * H); q = unit(fw + V(0, .1, 0)); s.swept('cloth', lathe(p, q, [(.0005, -.012), (.022, -.012), (.026, .012), (.026, .018), (.021, .018)], 12), 'head', brass('#b98a3c'), tex=1.1); s.swept('cloth', lathe(p, q, [(.0215, .014), (.0205, .020), (.012, .025), (.0005, .027)], 12), 'head', flat_('#ffe2a0', .2, 0, '#f0b050'), tex=1.)
        elif kind == 'goggles': s.goggles(col, o.get('up', 1))
        elif kind == 'crown':
            c, up, fw = s.frame_(.30, .10); R = np.stack([V(1, 0, 0), up, fw]); a = np.arange(28) / 28 * 2 * np.pi; r = .425; base = np.array([c + R.T @ (V(np.sin(t) * r, 0, np.cos(t) * r * 1.10) * H) for t in a]); out = unitn((base - c)); hh = np.where(np.arange(28) % 4 == 0, .24, np.where(np.arange(28) % 2 == 1, .15, .08)) * H; v = np.concatenate([base, base + up * hh[:, None] + out * .02 * H, base + out * .0024, base + up * hh[:, None] + out * (.02 * H + .0024)]); F_ = []
            for i in range(28): j = (i + 1) % 28; F_ += [[i, i + 28, j], [j, i + 28, j + 28], [i + 56, j + 56, i + 84], [j + 56, j + 84, i + 84], [i + 28, i + 84, j + 28], [j + 28, i + 84, j + 84], [i, j, i + 56], [j, j + 56, i + 56]]
            F_ = np.array(F_); nn = normals(v, F_); F_ = F_ if (nn[56:84] * out).sum() > 0 else F_[:, ::-1]; s.swept('cloth', (v, F_, np.zeros(len(v)), np.zeros(len(v))), 'head', fabric(col, weave=.2, trims=((lambda P, N: smooth(.062, .055, np.abs(((np.arctan2((P - c) @ R[0], (P - c) @ R[2]) / (2 * np.pi) * 7 + .5) % 1 - .5)) + np.abs((P - c) @ up / H - .075) * 1.2), '#c4452e', .0006),)))
        elif kind == 'towel':  # a folded towel on the crown
            p = ray(s.hs, s.h(0, .1, -.02), (0, 1, 0), .6 * H); q = Sdf(g='head', mir=False, k=.006); [q.box(p + V(.004 * i, .018 + .021 * i, 0), [.070 - .004 * i, .010, .050], .008, None, rot(-4, 8 + 5 * i, 3)) for i in range(3)]; m = Mix(); m.add(q, 'head'); s.garment(m, fabric(col, weave=2.2, trims=((lambda P, N: smooth(.0055, .0045, np.abs(np.abs(P[:, 0]) - .045)), col2, .0004),)), p - V(.10, .02, .08), p + V(.10, .11, .08), 420, .0034, 1.1, w='head')
    def goggles(s, col='#c98f3a', up=1, lens='#7fc4d6', strap='#4a2f22'):
        H = s.H; y = .305 if up else .0; f = s.hs; pts = [s.h(np.sin(a) * .5, .20 - .02 * np.cos(a) if up else .02, np.cos(a) * .55 - .03) for a in np.linspace(0, 2 * np.pi, 21)[:-1]]; hair = [p for p in s.parts if p['mat'] == 'hair']; allv = np.vstack([p['v'] for p in hair]) if hair else np.zeros((1, 3)); C = []
        for a in np.linspace(0, 2 * np.pi, 25)[:-1]:
            d = V(np.sin(a), 0, np.cos(a)); o = s.h(0, (.215 + .09 * smooth(-.2, .9, np.cos(a))) if up else .03, -.04); q = o + d * .30 * H
            for _ in range(20): q = q - d * (f(q[None])[0] - .008 * H) * .9
            k = (allv - o) @ d; near = (np.linalg.norm(allv - o - k[:, None] * d, axis=1) < .035 * H) & (k > 0); C.append(o + d * max(np.linalg.norm(q - o), k[near].max() + .002 if near.any() else 0))
        C = np.array(C); A_ = sum(np.roll(C, i, 0) for i in (-1, 0, 1)) / 3; c0 = s.h(0, .2, -.04); C = np.where((np.linalg.norm((A_ - c0) * V(1, 0, 1), axis=1) > np.linalg.norm((C - c0) * V(1, 0, 1), axis=1))[:, None], A_, C); C = C + unitn((C - c0) * V(1, 0, 1)) * .0022; D = unitn((C - s.h(0, .2, -.04)) * V(1, .0, 1)); s.band(C, D, .0115, .0030, 'head', leather(strap), 24)
        for sg in (1, -1):
            i = int(np.argmin(np.abs(np.arctan2(C[:, 0], C[:, 2] - s.hc[2]) - sg * .42))); p = C[i] + D[i] * .010 + V(0, .002, 0); n = unit(D[i] + V(0, .25 if up else 0, 0)); s.swept('cloth', torus(p, n, .031, .0070, 18, 7), 'head', brass(col), tex=1.1); s.swept('cloth', lathe(p, n, [(.0005, .004), (.018, .002), (.028, -.003), (.029, -.010)][::-1], 14), 'head', flat_(lens, .10, .1), tex=1.1)
        q = C[0] + D[0] * .010; s.swept('cloth', sweep2([q - V(.012, 0, 0), q + V(.012, 0, 0)], circle(6), 3, (0, 1, 0), w=.005, h=.005), 'head', brass(col))
    def glasses(s, col='#c99a45', up=0, r=.112, thin=.010):
        H = s.H; y = .27 if up else -.004; pts = []
        for sg in (1, -1):
            c = s.h(sg * s.F['eyex'] * 1.02, y, .395 + (.0 if not up else -.02)); n = unit(V(sg * .18, .12 if not up else .5, 1)); s.swept('cloth', torus(c, n, r * H, thin * H, 20, 6), 'head', brass(col, .30), tex=1.); e = s.h(sg * .275, .035 + y, .06); s.swept('cloth', sweep2([c + V(sg * r * H * .94, .012 * H, -.004), s.h(sg * .30, .045 + y, .22), e], circle(5), 7, (0, 1, 0), w=.0020, h=.0020), 'head', brass(col, .30), tex=.8)
        a, b = s.h(-s.F['eyex'] * 1.02 + r * .95, y + .02, .41), s.h(s.F['eyex'] * 1.02 - r * .95, y + .02, .41); s.swept('cloth', sweep2([a, (a + b) / 2 + V(0, .012 * H, .012 * H), b], circle(5), 7, (0, 0, 1), w=.0020, h=.0020), 'head', brass(col, .30), tex=.8)
    def beard(s, kind='short', L=1.):
        """Full beard as one soft mass in clumps that follows the jaw; kind long adds locks to the chest; moustache only the upper lip."""
        H = s.H
        if kind in ('short', 'long'):
            q = lambda P: (P - s.hc) / H; th = .070 * L; m0 = s.m0
            def mask(P): p = q(P); x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; top = lerp(-.10, m0 + .055, smooth(.30, .09, x)); a = smooth(.02, -.05, y - top - .20 * smooth(.285, .325, x)); a = a * smooth(-.10, .02, z + .10 * smooth(-.2, -.45, y)) * smooth(-.70, -.52, y); hole = np.hypot(x / (s.lw * 1.05), (y - m0 - .004) / .036); return a * smooth(.85, 1.25, hole)
            gr = lambda P: (lambda p: np.sin((np.arctan2(p[:, 0], p[:, 2]) * 9 + 1.4 * noise3(P, 12., 2)) * 2) * .5 + .5)(q(P)); f = lambda P: s.shell(P) - (th * mask(P) * (.72 + .36 * gr(P)) * (1 + .7 * smooth(-.34, -.50, q(P)[:, 1])) - .008) * H; p = s.solid('hair', f, s.h(-.44, -.78, -.22), s.h(.44, .06, .56), .0030, 1500, s.wt, None, node='body', ao=False, keep=lambda c: mask(c) - .10); v = q(p['v']); a = np.arctan2(v[:, 0], v[:, 2]); p['uv'] = np.c_[a * .9, (np.clip((.0 - v[:, 1]) / .62, 0, 1) * .84 + .06 + 1 * (gr(p['v']) < .35)) / 4]; p['col'] = (lerp(.62, 1.04, gr(p['v']))[:, None] * np.ones(3)).clip(0, 1)
        if kind == 'long':
            r = np.random.default_rng(3)
            for i, x in enumerate((-.13, .13, -.07, .07, 0., -.10, .10, 0)): z = .27 if i < 5 else .33; y0 = -.36 - .03 * (i % 2); l = (.34 + .16 * (abs(x) < .09) + .05 * r.random()) * L; C = np.array([s.h(x * .9, y0, z - .05), s.h(x * 1.05, y0 - l * .35, z + .045), s.h(x * .80, y0 - l * .75, z + .035), s.h(x * .45 + .02 * np.sin(i * 2), y0 - l * 1.1, z + .02)]); s.lock(C, .075, .55, band=i % 3, node='body', bone='jaw', prof=(.7, 1., .95, .6, .06), up=V(0, 0, 1), n=8)
        if kind != 'none':
            for sg in (1, -1): y = s.m0 + .052; C = np.array([s.h(sg * .004, y + .010, .405), s.h(sg * .055, y + .002, .392), s.h(sg * .115, y - .036, .345), s.h(sg * .160, y - .062 - (.03 if kind == 'moustache' else 0), .300)]); C = onto(s.shell, C, .006 * H / .27); s.lock(C, .034 * (1.3 if kind == 'moustache' else 1.), .8, band=0, node='body', prof=(.8, 1.1, 1., .7, .1), n=8)
    # -------------------------------------------------------------- things they always wear
    def pouch(s, ang, sz=1., col='#8a5530', drop=.036, y=None):
        C, D = s.beltC, s.beltD; i = int(np.argmin(np.abs(np.arctan2(C[:, 0], C[:, 2]) - ang))); c = C[i] + D[i] * .017 * sz + V(0, -drop * sz, 0); R = np.stack([unit(np.cross(V(0, 1, 0), D[i])), V(0, 1, 0), D[i]], 1); q = Sdf(g='hips', mir=False, k=.008); q.box(c, np.array([.030, .034, .018]) * sz, .013 * sz, None, R); q.box(c + V(0, .014 * sz, 0) + D[i] * .003, np.array([.0325, .020, .020]) * sz, .010 * sz, .0015, R); s.garment(q, leather(col, wear=.55, trims=((lambda P, N: line(P[:, 1] - c[1] + .006 * sz, .0014), dark(col, .5), -.0014),)), c - .055 * sz, c + .055 * sz, 220, .0032, 1.2); s.ball(c + D[i] * .024 * sz, .0050 * sz, 'hips', brass(), n=7); s.layers.pop(); return c, D[i]
    def beltpt(s, ang): C, D = s.beltC, s.beltD; i = int(np.argmin(np.abs(np.arctan2(C[:, 0], C[:, 2]) - ang))); return C[i], D[i]
    def vials(s, angs, cols, r=.0085, h=.050, wt='hips'):
        """Little bottles in a row."""
        for a, c in zip(angs, cols): p, d = s.beltpt(a); p = p + d * (r + .003) + V(0, -.012, 0); s.swept('cloth', lathe(p, (0, 1, 0), [(.0005, -h * .55), (r, -h * .5), (r, h * .15), (r * .5, h * .30), (r * .5, h * .42)], 9), wt, flat_(c, .15, 0, C_(c) * .25), tex=1.); s.swept('cloth', lathe(p, (0, 1, 0), [(r * .62, h * .38), (r * .62, h * .56), (.0005, h * .56)], 7), wt, wood('#b98a5a'), tex=.7)
    def bag(s, side=1, col='#9f7b35', size=1., y=.93, flap=None, clasp='ring', across=True, strapc=None, book=False):
        """Satchel on the hip, strap across the chest."""
        b = s.b; f = s.hull; X = b['hi'] + .055; d = unit(V(side * 1., 0, .10)); q0 = V(side * .30, y, .015); p = q0.copy()
        for _ in range(30): p = p - d * (f(p[None])[0]) * .8
        c = p + d * .036 * size; R = np.stack([unit(np.cross(V(0, 1, 0), d)), V(0, 1, 0), d], 1); q = Sdf(g='hips', mir=False, k=.01); q.box(c, np.array([.088, .066, .030]) * size, .018 * size, None, R); q.box(c + V(0, .020 * size, 0) + d * .004, np.array([.091, .046, .031]) * size, .016 * size, .0018, R); st = leather(strapc or dark(col, .65), wear=.4)
        if across: s.strap([c + V(0, .060, -.045) * size, V(side * b['wa'] * .9, 1.16, -.12), V(0, 1.30, -.135), V(-side * .085, 1.395, -.045), V(-side * .075, 1.345, .075), V(-.0 * side, 1.22, .14), V(side * b['wa'] * .95, 1.07, .11), c + V(0, .060, .045) * size], .0135, .0032, s.near, st, 28, .0045)
        s.garment(q, leather(col, wear=.55, trims=((lambda P, N: line(P[:, 1] - c[1] + .022 * size, .0018) * (np.abs((P - c) @ d) > .02), dark(col, .5), -.0016), (lambda P, N: stitch(P[:, 1] - c[1] + .014 * size, P[:, 2]) , light(col, .6), .0006))), c - .13 * size, c + .13 * size, 420, .0040, 1.1, w='hips'); s.layers.pop(); p = c + d * .038 * size - V(0, .020 * size, 0); s.ringclasp(p, d, .0125, .0028, wt='hips', seg=14)
        if book: q = Sdf(g='hips', mir=False, k=.004); e = c + V(0, .075, 0) * size + V(0, 0, -.02); q.box(e, [.010, .040, .050], .004, None, R @ rot(0, 0, 8)); s.garment(q, fabric('#a8452f', trims=((lambda P, N: smooth(.006, .004, np.abs((P - e) @ d)) * (N[:, 1] > .5), '#f3ead2'),)), e - .07, e + .07, 160, .0034, 1.2, w='hips'); s.layers.pop()
        s.bagc = c
    def pack(s, col='#614b30', size=1., roll=None, y=1.215, frame=False, flap=None):
        """Plain pack on the back with two shoulder straps."""
        f = s.hull; p, n = s.front(0, y, f, 0, True); c = V(0, y, p[2] - .058 * size); q = Sdf(g='chest', mir=False, k=.02); q.box(c, np.array([.125, .150, .058]) * size, .045 * size); q.box(c + V(0, .07, -.004) * size, np.array([.130, .085, .063]) * size, .045 * size, .002); q.box(c + V(0, -.07, -.066) * size, np.array([.075, .048, .024]) * size, .020 * size, .006); s.garment(q, fabric(col, vary=.14, weave=1.4, trims=((lambda P, N: smooth(-.001, .001, P[:, 1] - c[1] + .014 * size) * (P[:, 2] < c[2] - .0) * 1., leather(flap or dark(col, .8), wear=.5)), (lambda P, N: line(P[:, 1] - c[1] + .012 * size, .0018), dark(col, .4), -.001))), c - V(.17, .19, .13) * size, c + V(.17, .20, .09) * size, 700, .0046, 1.); s.layers.pop(); st = leather(dark(flap or col, .7), wear=.5)
        for sg in (1, -1): s.strap([V(sg * .095, 1.33, -.13), V(sg * .095, 1.392, -.03), V(sg * .108, 1.32, .08), V(sg * .116, 1.21, .12), V(sg * .132, 1.13, .075), V(sg * .136, 1.095, .0), V(sg * .115, 1.09, -.12)], .0130, .0032, s.near, st, 22, .0035)
        if roll is not None: r_ = c + V(0, .178, -.004) * size; g = Sdf(g='chest', mir=False, k=.01); L_ = .150 * size; g.cap(r_ - V(L_, 0, 0), r_ + V(L_, 0, 0), .044 * size, .044 * size); m = Mix(); m.add(g, 'chest'); m.cut(lambda P: -np.abs(P[:, 0]) + L_ + .004, .006); s.garment(m, fabric(roll, trims=((lambda P, N: line(((np.hypot(P[:, 1] - r_[1], P[:, 2] - r_[2]) / .012 - np.arctan2(P[:, 1] - r_[1], P[:, 2] - r_[2]) / 6.283) % 1 - .5) * .012, .002) * (np.abs(N[:, 0]) > .7), dark(roll, .5), -.001), (lambda P, N: smooth(.009, .007, np.abs(np.abs(P[:, 0]) - .08 * size)), leather('#5a3219'), .002))), r_ - V(.21, .07, .07), r_ + V(.21, .07, .07), 380, .0044, .9); s.layers.pop()
        s.packc = c
    def badge(s, x=.075, y=1.27, r=.0135, col='#d8a441', fill='#2b2f2a', f=None): p, n = s.front(x, y, f or s.layers[-1], .002); s.swept('cloth', lathe(p, n, [(.0005, -.003), (r, -.003), (r, .0020), (r * .76, .0026)], 14), 'chest', brass(col), tex=1.5); s.swept('cloth', lathe(p, n, [(r * .78, .0018), (r * .70, .0034), (.0005, .0040)], 14), 'chest', flat_(fill, .4), tex=1.5)
    def necklace(s, beads, y=1.235, col='#d9a441', r=.0055, n=17, drop=None, paint=None, w=.072):
        """Things on a cord round the neck. beads: list of radii or one radius; drop: function(point, normal) that builds the pendant."""
        f = s.hull; t = np.linspace(-1, 1, n); pts = []
        for q in t: x = np.sign(q) * abs(q) ** .8 * w; yy = y + (1.40 - y) * abs(q) ** 1.9; p, nn = s.front(x, min(yy, 1.36), f, r * .7); pts.append(lerp(p, V(x, yy, -.030), float(smooth(.55, 1., abs(q)))))
        pts = onto(f, np.array(pts), r * .7)
        if beads is None: s.swept('cloth', sweep2(pts, circle(5), n + 8, (0, 0, 1), w=.0022, h=.0022), 'chest', paint or leather('#4a2f1f'), tex=.7)
        else:
            s.swept('cloth', sweep2(pts, circle(4), n + 6, (0, 0, 1), w=.0015, h=.0015), 'chest', leather('#4a2f1f'), tex=.5); q = np.linspace(0, 1, 200); d_ = np.stack([np.interp(q, np.linspace(0, 1, n), pts[:, i]) for i in range(3)], 1); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(d_, axis=0), axis=1))]; pts = np.stack([np.interp(np.linspace(0, L_[-1], n), L_, d_[:, i]) for i in range(3)], 1)
            for i, p in enumerate(pts): beads(p, i) if callable(beads) else s.ball(p, beads, 'chest', paint or brass(col), n=7)
        if drop: p, nn = s.front(0, y - .012, f, .006); drop(p, nn)
    def tint(s, skin, hair, eye, ring=None): s.mats['skin'] = dict(size=1024, tint=hexc(skin), bake=dict(shade=(.74, .52, .48))); s.mats['eye'] = dict(size=256); s.tint_hair(hair); s.iris(eye, ring=ring)
def lamp(s, p, wt, k=1.):
    """Small lamp with a warm glass that hangs from p."""
    L = lambda y: p + V(0, y, 0) * k; pr = lambda q: [(r * k, y * k) for r, y in q]; s.swept('cloth', torus(L(-.018), V(1, 0, .3), .017 * k, .0026 * k, 14, 5), wt, brass()); s.swept('cloth', lathe(L(0), (0, 1, 0), pr(((.0005, -.126), (.034, -.126), (.036, -.120), (.030, -.114), (.0005, -.114))), 10), wt, brass()); s.swept('cloth', lathe(L(0), (0, 1, 0), pr(((.0005, -.060), (.030, -.060), (.038, -.055), (.014, -.038), (.0005, -.034))), 10), wt, brass()); s.swept('cloth', lathe(L(0), (0, 1, 0), pr(((.022, -.114), (.027, -.100), (.027, -.074), (.022, -.060))), 10), wt, flat_('#ffd890', .25, 0, '#e89a3c'))
Dress.lamp = lamp
