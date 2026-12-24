"""eyeopen.py ID [map]: how much of the drawn eye opening is really open, in a minute and without building (artist: sky).
For creatures with K.eyeball(...) from chicks.py or a copy of it. Skin that covers the rim of the ball leaves a small eye under a dark arc, which looks like a painted brow.
Good is above 80 %; the last bit is the roll of the lid. Cure: K.eyeball(..., deep=1.) from chicks.py. 'map' draws the opening with letters: o open, # covered."""
import sys, os, runpy, numpy as np
F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F,F+'/creatures']; os.chdir(F)
id_=sys.argv[1]; MAP='map' in sys.argv
import plans
class Stop(Exception): pass
orig=plans.Beast.freeze
def freeze(s,*a,**k):
    e=getattr(s,'ball',None)
    if e is None: raise Stop
    A=s.b.arrays(); g=np.linspace(-1.1,1.1,61); X,Y=[q.ravel() for q in np.meshgrid(g,g)]; ok=plans.poly(X,Y,e['shape'])<0; X,Y=X[ok],Y[ok]
    kk=e['R']/e['z']; P=e['c']+e['u']*(X*e['z'])[:,None]+e['v']*(Y*e['z'])[:,None]+e['d']*(np.sqrt(kk*kk-X*X-Y*Y)*e['z'])[:,None]; f=plans.field(A,P+e['d']*.0005)
    r=np.hypot(X,Y); M=np.full((61,61),' '); full=np.zeros(61*61,bool); full[ok]=True
    ch=np.full(61*61,' ',dtype=object); ch[ok]=np.where(f>-.0045,'o','#'); ch=ch.reshape(61,61)[::-1]
    print(id_,'open %.0f%%'%(100*(f>-.0045).mean()),'worst',round(float(f.min()),4),'z',round(e['z'],3))
    if MAP:
        for row in ch[::3]: print(''.join(row[::2]))
    raise Stop
for c in [plans.Beast]+plans.Beast.__subclasses__(): c.freeze=freeze
sys.argv=[id_]
try: runpy.run_path(F+'/creatures/'+id_+'.py',run_name='__main__')
except Stop: pass
