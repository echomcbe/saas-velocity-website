"""The people of the twelve valleys. python cast.py OUT.glb with env WHO=<npc id>. Body, colours and age come from data/npcs.json; what makes each of them themselves is written here."""
from wardrobe import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
NPC = json.load(open(ROOT + '/data/npcs.json')); NPC = NPC.get('npcs', NPC)
SIGN = dict(goldgrass='wheat', bloomvale='flower', elderwood='leaf', mirefen='bubble', cogspire='bolt', sunscar='zig', coral='wave', stormbreak='feather', cinderhorn='flame', frostmantle='snow', skyshards='star', duskmoor='moon')
EYES = ['#5a3a20', '#6d4a26', '#3f7a52', '#4a86a0', '#7a6a34', '#5f7f8c', '#3b2618', '#8a5a2a']
def face_of(who, look, pro):
    """Sliders from the person's name, so nobody shares a face, then age and build."""
    r = np.random.default_rng(sum(ord(c) * (i + 7) for i, c in enumerate(who)) + 5); u = lambda a, b: float(r.uniform(a, b)); age = look['age']; b = look.get('build', 'medium'); she = pro == 'she'; he = pro == 'he'; o = float(smooth(42, 78, age)); kid = float(smooth(15, 7, age))
    F = dict(jaw=u(.92, 1.08), chin=u(.94, 1.10), nose=u(.9, 1.22), nosew=u(.9, 1.16), lip=u(.92, 1.14), lipw=u(.94, 1.06), eye=u(1.0, 1.08), tilt=u(2.5, 7), cheek=u(.97, 1.08), browt=u(.9, 1.2), long=u(.93, .985), hook=u(0, .5), ear=u(.95, 1.1), smile=u(.014, .024), brow_a=u(-.1, .35), bridge=u(.85, 1.2), au=u(24, 27), crease=u(6.5, 8))
    if she: F.update(jaw=F['jaw'] * .94, chin=F['chin'] * .93, neck=.88, lash=1.1 if age < 55 else .95, browt=F['browt'] * .82, lip=F['lip'] * 1.10, brow=.85)
    elif he: F.update(neck=1.05, lash=.65, adam=.6 if 18 < age else 0, browt=F['browt'] * 1.12, brow=1.15, lip=F['lip'] * .96)
    else: F.update(neck=.95, lash=.9)
    if b == 'round': F.update(fat=.75, jaw=F['jaw'] * 1.05, neck=F['neck'] * 1.10)
    if b == 'broad': F.update(jaw=F['jaw'] * 1.05, neck=F['neck'] * 1.10, fat=.15)
    if b == 'slim': F.update(jaw=F['jaw'] * .96)
    if o > 0: F.update(old=o * .85, au=F['au'] - 2.5 * o, crease=F['crease'] - .8 * o, ear=F['ear'] + .10 * o, nose=F['nose'] + .08 * o, browt=F['browt'] * (1 + .15 * o), lip=F['lip'] * (1 - .14 * o))
    if kid > 0: F.update(jaw=lerp(F['jaw'], .90, kid), chin=lerp(F['chin'], .84, kid), long=lerp(F['long'], .89, kid), eye=lerp(F['eye'], 1.17, kid), nose=lerp(F['nose'], .78, kid), hook=F['hook'] * (1 - kid), fat=lerp(F.get('fat', 0), .55, kid), neck=lerp(F['neck'], .80, kid), ear=lerp(F['ear'], 1.10, kid), adam=0, lash=max(F['lash'], .85), nosey=.008 + .012 * kid, bridge=lerp(F['bridge'], .75, kid), eyex=.134 + .008 * kid, au=lerp(F['au'], 27.5, kid))
    return F
class Cast(Dress):
    @classmethod
    def make(c, who, res=None):
        n = NPC[who]; L = n['look']; age = L['age']; kid = float(smooth(15, 6, age)); R = RECIPE.get(who, {}); b = R.get('build', L.get('build', 'medium')); F = {**face_of(who, L, n['pronoun']), **R.get('face', {})}
        if age < 14 or L.get('child'): b = 'slim'
        # shoulders, chest... of a child are smaller against the head, which grows when the whole is seen at 1.75 m
        body = dict(R.get('body', {}))
        if kid: g = lerp(1., .93, kid); q = {**BUILDS[b]}; body = {**dict(sh=q['sh'] * lerp(1, .90, kid), ch=q['ch'] * g, wa=q['wa'] * lerp(1, 1.05, kid), hi=q['hi'] * g, limb=.94, belly=.012 * kid), **body}
        s = c(who, build=b, H=R.get('H', lerp(.268, .330, kid) if kid else .268), face=F, body=body); s.n, s.L, s.kid, s.age, s.R_ = n, L, kid, age, R; s.hsz = R.get('hand', 1.0 + .06 * kid + (.05 if b == 'broad' else 0)); s.hand_frame(); s.motif = SIGN.get(n.get('region'), 'ring'); o = float(smooth(45, 78, age)); r = np.random.default_rng(len(who) * 31 + sum(map(ord, who)))
        s.skin = {**dict(blush=1.15 if kid else 1.0, age=o * .9, freckles=.9 if r.random() < .22 else 0., beard=.55 if L.get('beard') == 'stubble' else 0), **R.get('skin', {})}; s.tint(L['skin'], L['hair']['color'], R.get('eye', EYES[int(r.integers(len(EYES)))]), R.get('ring')); s.head(tris=2900, res=res or .0019)
        if C_(L['skin']).mean() < .22: s.skin.setdefault('lips', (.80, .50, .52))
        hc = C_(R.get('browc', L['hair']['color'])) * (.72 if o < .5 else .95); 
        if not R.get('nobrows'): s.brows('eye', lambda P, N, a: (np.tile(hc, (len(P), 1)) * (1 + .3 * (noise3(P, 200., 2) - .5))[:, None], np.zeros(len(P)), np.full(len(P), .75)))
        (R['dress'] if 'dress' in R else auto)(s, L); return s
    # defaults that most of them share
    def base(s, L, patch=None, top=None, cuff=None, toe=None, strap=None, dirt=0, y0=None, legs=None, bootr=.064, stripe=None, glove=None, bare=0., slouch=1.):
        lg = L['legs']; tp = top or .26 + .06 * (sum(map(ord, s.name)) % 3) / 2
        if s.kid: tp *= .92
        if lg['type'] != 'skirt' or legs: s.slacks(legs or lg['color'], y0=y0 or tp - .04, patch=patch, stripe=stripe)
        s.shoes(L['boots']['color'] if C_(L['boots']['color']).max() > .012 else light(L['boots']['color'], .12), top=tp, cuff=cuff, toe=toe, strap=strap, dirt=dirt, r=bootr, slouch=slouch)
        if s.R_.get('skiphands'): return
        if glove is not None: s.hands(paint=leather(glove, wear=.4), glove=.0035, mat='cloth', tris=1000, bare=bare)
        else: s.hands(tris=1000, slim=.95 if s.b['limb'] < .95 else 1.04, bare=bare)
    def hairdo(s, look, style=None, tris=2900, **k): st = style or look['hair']['style']; s.hair(st, 'hair_0', **(dict(tris=tris) if st != 'bald' else {}), **k)
def auto(s, L):
    """Someone without a recipe of their own: dressed from the look alone."""
    t = L['top']; r = np.random.default_rng(sum(map(ord, s.name))); col, tr, un = t['color'], t.get('trim', dark(t['color'])), t.get('under', '#e9dcc0'); ty = t['type']; rolled = L.get('sleeves') == 'short'; sl = .60 if rolled else .94; kid = s.kid; skirt = L['legs']['type'] == 'skirt'
    s.base(L, patch=tr if kid and r.random() < .7 else None, cuff=(None, light(tr, .4), None)[int(r.integers(3))], strap=dark(L['boots']['color'], .6) if r.random() < .5 else None, toe=dark(L['boots']['color'], .75) if r.random() < .4 else None, bare=1. if rolled else 0, glove=L.get('gloves'))
    if skirt: s.skirt(L['legs']['color'], tr, y0=.36 if not kid else .47, flare=.07)
    if ty == 'tunic':
        k = int(r.integers(3)); long = k == 0 or skirt; s.shirt(col, tr, y0=.80 if long else .90, sleeve=sl, flare=.014, hem=.026 if long else .022, placket=1.16 if k else None, under=.006, collar=None)
        if L.get('scarf'): pass
        elif k == 1: s.collar(un, .026, .073, .22)
        else: s.collar(tr, .018, .073, .12)
        s.belt(dark(L['boots']['color'], .9) if C_(L['boots']['color']).max() > .02 else '#4a2f1f', buckle='ring' if k else 'plate'); s.pouch(-1.2 if k else 1.2, .9)
    elif ty == 'robe':
        s.shirt(un, tr, y0=1.0, sleeve=0, under=.002, cuffh=0); s.outer(col, tr, .13, s.opening([(.1, .02), (1.0, .003), (1.18, .010), (1.30, .034), (1.40, .062)]), sleeve=.95, wide=.030, hem=.05, flare=.030, split=.45, piping=.013, thick=.010); s.sash(tr, h=.030); s.collar(un, .024, .070, .30)
    elif ty == 'vest':
        s.shirt(un, dark(un, .75), y0=.90, sleeve=sl, placket=1.0, under=.002, hem=None, belt=1); s.collar(un, .028, .073, .24, flap=.030); s.outer(col, tr, .985, s.opening([(.98, .030), (1.1, .012), (1.2, .020), (1.33, .060), (1.40, .070)]), sleeve=0, thick=.007, pockets=(.075, 1.09, .024), tris=1700); s.buttons((1.03, 1.08, 1.13), x=.018, f=s.out)
        if not L.get('apron'): s.belt('#5a3a24', y=.985, buckle='plate')
    elif ty == 'jacket':
        s.shirt(un, dark(un, .75), y0=.93, sleeve=0, cuffh=0, under=.002, belt=1); s.outer(col, tr, .945, s.opening([(.9, .008), (1.2, .003), (1.28, .014), (1.40, .056)]), sleeve=.95, thick=.012, yoke=light(col, .18) if r.random() < .5 else None, pockets=(.088, 1.05, .028), hem=.024); s.collar(tr, .030, .078, .38, flap=.034); s.buttons((1.00, 1.07, 1.14, 1.21), x=.012, f=s.out)
    else:  # coat
        s.shirt(un, dark(un, .75), y0=.93, sleeve=0, cuffh=0, under=.002, placket=1.0, belt=1); y0 = .60 + .12 * r.random() + (.12 if kid else 0); s.outer(col, tr, y0, s.opening([(.5, .055), (.95, .020), (1.12, .010), (1.22, .022), (1.33, .052), (1.40, .062)]), sleeve=.95, thick=.012, flare=.030, split=.90, hem=.030 if r.random() < .6 else None, pockets=(.095, .93, .034)); s.lapels(light(col, .12), .044); s.collar(col, .030, .080, .42, flap=.040); s.buttons((1.02, 1.09), x=.030, f=s.out)
        if r.random() < .5: s.belt(dark(L['boots']['color'], .9) if C_(L['boots']['color']).max() > .02 else '#4a2f1f', y=1.02)
    if L.get('apron'): s.apron(L['apron'])
    if L.get('scarf'): s.scarf(L['scarf']['color'], tr)
    if L.get('pack'): s.pack(L['pack']['color'], .9, roll=tr)
    s.hairdo(L)
    if L.get('beard') in ('short', 'long'): s.beard(L['beard'])
    if L.get('glasses'): s.glasses()
    h = L.get('hat')
    if h: s.hat(h['type'], h['color'], dark(col, .7), **(dict(knot=(0, .10, -.50)) if h['type'] == 'wrap' else {}))
from recipes import RECIPE
def pose_file(K): return {**K.info, 'pose': K.pose}
if __name__ == '__main__':
    who = os.environ['WHO']; K = Cast.make(who, float(os.environ['HR']) if 'HR' in os.environ else None); K.census(8); K.build(); d = os.path.dirname(sys.argv[1]); K.write(sys.argv[1]); json.dump(pose_file(K), open(sys.argv[1] + '.json', 'w'))
    import pickle; pickle.dump((K.prims, K.mats, K.bones, K.info, K.pose), open(d + '/K.pkl', 'wb'))
