"""VASTARYN, the Space Between (myth_space). STEP 1: four outlines and rough bodies on one sheet; the detailed build follows after the choice.
The impossible thing: a giant whose joints are little worlds, and between them nothing but starlight.
Power: the dark moon (head).
Run: small.sh python -I creatures/myth_space.py OUT.png"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from myth_space_kit import *
from PIL import Image, ImageDraw, ImageFont
W = World; VIO, BLU, ROS = '#a48cff', '#7fa6ff', '#e0a8ff'
def link(a, b, n=1500, bend=(0, 0, 0), c=VIO, mid=.55, k=.55): m = (a.c + b.c) / 2 + V(*bend); return ([a.c, m, b.c], a.r * k, min(a.r, b.r) * mid, b.r * k, n, c)

def chain(P, R, kinds, special={}): return [W(c, r, k, **special.get(i, {})) for i, (c, r, k) in enumerate(zip(P, R, kinds))]
def out_(a, b, C, n=1500, by=.16, **kw): m = (a.c + b.c) / 2; d = m - V(*C); return link(a, b, n, unit(d) * np.linalg.norm(a.c - b.c) * by, **kw)      # a stream that bows away from C

def leaning(): # it bends over you like a sky with a weight: high back, two long unequal slopes, the head hangs deepest in the middle
    top = W((1.5, 33.5, -12), 3.3, 'sand', cut=(.8, .45, .1), gap=.24); l1 = W((-7.4, 28.2, -7), 2.7, 'storm', ring=(1.4, 2.05, (.3, .85, .42))); l2 = W((-12.6, 18.6, 0), 2.2, 'sea'); l3 = W((-14.2, 8.6, 6), 1.7, 'storm'); r1 = W((9.8, 28.0, -12), 2.4, 'sea'); r2 = W((14.6, 19.6, -12), 1.5, 'ember'); r3 = W((17.4, 11.8, -12), .9, 'ice'); r4 = W((18.8, 6.0, -12), .45, 'ice'); h = W((-2.4, 12.4, 7), 4.4, 'moon', light=(-.22, -.80, -.56)); C = (0, 14, 0)
    S = [out_(top, l1, C, 1900), out_(l1, l2, C, 2100), out_(l2, l3, C, 1700), out_(top, r1, C, 1700), out_(r1, r2, C, 1400), out_(r2, r3, C, 900), out_(r3, r4, C, 500)]
    return View((0, 1.6, 46), (.6, 17.9, 0), 56), [top, l1, l2, l3, r1, r2, r3, r4, h], S, dict(window=((4.4, 21.6, -11), 4.6, 4.2), man=(1.2, 27), ground=25)

def crescent(): # the whole body is the same crescent as its face
    C = V(-.4, 17.2, 0); R = 12.6; A = np.radians([58, 31, 0, -36, -80, -127, -168, -200, -226]); r = [.55, 1.35, 2.5, 3.7, 4.5, 3.8, 2.6, 1.4, .6]; z = [8, 4.5, 1, -1.5, -2.5, -1.5, 1, 4.5, 8]; P = [C + V(np.cos(a) * R, np.sin(a) * R, q) for a, q in zip(A, z)]; b = chain(P, r, ['ice', 'storm', 'ember', 'sea', 'storm', 'sand', 'sea', 'ice', 'storm'], {5: dict(ring=(1.3, 1.62, (.25, .80, .55))), 2: dict(), 1: dict(cut=(.6, .7, .1), gap=.22)}); h = W((2.6, 21.4, 3), 4.0, 'moon', light=(-.58, -.60, -.56)); S = [out_(b[i], b[i + 1], C, 2100, .20, k=.75, mid=.95) for i in range(8)]
    return View((0, 1.6, 48), (0, 16.6, 0), 46), b + [h], S, dict(window=((-3.4, 15.0, -5), 4.4, 4.2), man=(-.5, 28), ground=26)

def near(): # tall as a tower and hardly there: one world stands beside you, all others climb away to a small moon that looks down
    G = W((5.2, 8.6, 10), 6.0, 'sea', light=(-.80, .52, .22)); P = [(-6.2, 14.6, 0), (-7.6, 22.0, -5), (-1.6, 28.6, -9), (6.2, 33.2, -11), (7.4, 40.4, -10)]; b = chain(P, [2.4, 2.9, 2.5, 1.7, 1.0], ['ember', 'storm', 'sand', 'sea', 'ice'], {1: dict(ring=(1.4, 2.2, (-.35, .85, .40))), 2: dict(cut=(.8, .5, .1), gap=.24)}); h = W((1.2, 44.6, -8), 2.7, 'moon', light=(-.12, -.82, -.56))
    S = [link(G, b[0], 1900, (-1.5, -4.5, 0), k=.45, mid=.8), link(b[0], b[1], 1700, (-2, 0, 0)), link(b[1], b[2], 1700, (-1.5, 2, 0)), link(b[2], b[3], 1500, (1, -.8, 0)), link(b[3], b[4], 1100, (2.2, 0, 0), mid=.8), link(b[4], h, 900, (0, 2.0, 0), mid=.8)]
    return View((-1, 1.6, 56), (0, 21.5, 0), 48), [G] + b + [h], S, dict(window=((.6, 20.6, -8), 4.2, 3.9), man=(-3.2, 34), ground=32)

def eclipse(side=False): # its worlds are strewn over the sky; only from where YOU stand do they become a gaze
    eye = V(0, 1.6, 48); c0 = V(0, 17.5, 0); axis = unit(c0 - eye); up = unit(V(0, 1, 0) - axis * axis[1]); rt = np.cross(axis, up)
    def at(x, y, d): k = d / np.linalg.norm(c0 - eye); return eye + axis * d + (rt * x + up * y) * k, k
    def wo(x, y, d, r, kind, **kw): P, k = at(x, y, d); return W(P, r * k, kind, **kw)
    h = wo(.9, .4, 38, 3.4, 'moon', light=axis * .42 - up * .62 - rt * .62); I = wo(.6, .5, 92, 5.6, 'storm', light=axis * .15 + up * .75 - rt * .6); lids = [[wo(-15.2, -3.4, 30, .45, 'ice'), wo(-9.6, 5.0, 70, 1.7, 'sea'), wo(-2.6, 9.0, 44, 2.7, 'sand'), wo(6.2, 8.4, 100, 2.1, 'ember'), wo(12.2, 3.9, 56, 1.2, 'storm', ring=(1.4, 2.1, (.3, .85, .4))), wo(16.4, -1.4, 34, .4, 'ice')], [wo(-15.2, -3.4, 30, .45, 'ice'), wo(-6.2, -7.2, 84, 1.3, 'storm', cut=(.7, .6, .1), gap=.22), wo(3.2, -7.6, 52, 1.9, 'sea'), wo(16.4, -1.4, 34, .4, 'ice')]]
    S = []
    for r, s in zip(lids, (1, -1)):
        for a, b in zip(r[:-1], r[1:]): S.append(link(a, b, 420 if side else 1500, up * s * np.linalg.norm(a.c - b.c) * (.09 if s > 0 else .06), k=.6, mid=.8))
    v = View(eye, c0, 47) if not side else View((100, 30, 6), (0, 24, -22), 44, 176, 176); return v, lids[0] + lids[1][1:-1] + [I, h], S, dict(halo=(h.c, h.r)) if side else dict(man=(0, 28), ground=26, halo=(h.c, h.r))

BACK = [(.632, .345, .085), (.560, .262, .100), (.450, .228, .106), (.335, .262, .100), (.255, .350, .085), (.235, .450, .072), (.640, .445, .066), (.622, .540, .048), (.570, .618, .032), (.500, .672, .020)]
def lens(): # no worlds, no edge: a bowed back as wide as the sky, seen only because the stars stand in the wrong place
    return bent(BACK, (.262, .515, .080))
def lens_worlds(): # the same giant with its joints: few night worlds hang in the bent sky, nothing holds them
    return bent(BACK, (.262, .515, .080), worlds=[(.262, .345, .040, 'storm', True, 2.), (.455, .222, .054, 'sea', False, 5.), (.622, .330, .036, 'ember', False, 1.), (.634, .470, .026, 'sand', False, 4.), (.560, .625, .013, 'ice', False, 3.)])

if __name__ == '__main__':
    cols = [(leaning, 'A  The One Who Leans In', 'It bends over you like a second sky,', 'and its face hangs down to look at you.'), (crescent, 'B  The Crescent', 'The whole body is the same crescent as its face,', 'open towards you, and the moon looks out of it.'), (near, 'C  The World Too Near', 'One world stands right beside you; all the others', 'climb away to a small moon looking down.'), (eclipse, 'D  The Alignment (own idea)', 'Worlds strewn over the whole sky: only from where', 'YOU stand do they become a gaze.'), (lens, 'E  The Bent Stars (idea: leaf)', 'No body at all: a giant you only see because', 'the stars behind it stand in the wrong place.'), (lens_worlds, 'F  The Bent Stars with worlds', 'The same giant; its joints are little worlds,', 'and between them really nothing but starlight.')]
    only = sys.argv[2] if len(sys.argv) > 2 else 'ABCDEF'; w, h = 540, 680; sh = Image.new('RGB', (w * len(only) + 20 * (len(only) + 1), h * 2 + 190), '#e9e7f0'); dr = ImageDraw.Draw(sh)
    try: F, f = [ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % b, z) for b, z in (('-Bold', 23), ('', 18))]
    except OSError: F = f = ImageFont.load_default()
    for i, (fn, name, l1, l2) in enumerate([c for c in cols if c[1][0] in only]):
        wo = []; pic, line = fn() if fn in (lens, lens_worlds) else (lambda q: (wo.extend(q[1]), trace(q[0], q[1], q[2], **q[3]))[1])(fn()); x = 20 + i * (w + 20); L = Image.fromarray((np.clip(line, 0, 1) * 255).astype('uint8')); dr.text((x, 14), name, '#1c1542', F); dr.text((x, 46), l1, '#3a3360', f); dr.text((x, 70), l2, '#3a3360', f); sh.paste('#ffffff', (x, 104, x + w, 104 + h)); sh.paste(L, (x, 104)); ys, xs = np.where(line < .5); cr = L.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); s = 60 / cr.height; sm = cr.resize((max(1, int(cr.width * s)), 60), Image.LANCZOS); sh.paste(sm, (x + 14, 104 + h - 80)); dr.text((x + 14, 104 + h - 106), '60 px', '#8a84a8', f); sh.paste(Image.fromarray((pic * 255).astype('uint8')), (x, 124 + h))
        if fn is eclipse: v, wo, st, kw = fn(True); p2, _ = trace(v, wo, st, **kw); q = Image.fromarray((p2 * 255).astype('uint8')); sh.paste('#cfc8ff', (x + 6, 104 + 2 * h - q.height, x + 10 + q.width, 108 + 2 * h)); sh.paste(q, (x + 8, 106 + 2 * h - q.height)); dr.text((x + 16, 110 + 2 * h - q.height), 'from the side', '#ffffff', f)
        if wo: print(name, 'worlds', len(wo), 'from', round(min(q.c[1] - q.r for q in wo), 1), 'to', round(max(q.c[1] + q.r for q in wo), 1), 'm')
    sh.save(sys.argv[1])
