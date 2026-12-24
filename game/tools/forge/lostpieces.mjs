import fs from 'node:fs'; const G='/home/user/saas-velocity-website/game';
const C=await import(G+'/tools/parity_cam.mjs'),M=JSON.parse(fs.readFileSync(G+'/data/models.json'));
const comps=(m)=>{const out=[];for(const p of m.prims){if(/eye/i.test(p.mat)||!p.ix)continue;const n=p.P.length/3,par=Int32Array.from({length:n},(_,i)=>i),root=i=>{while(par[i]!==i)i=par[i]=par[par[i]];return i;};
 const seen=new Map();for(let i=0;i<n;i++){const k=[0,1,2].map(q=>Math.round(p.P[i*3+q]*1e4)).join();if(seen.has(k))par[root(i)]=root(seen.get(k));else seen.set(k,i);}
 for(let t=0;t<p.ix.length;t+=3){par[root(p.ix[t])]=root(p.ix[t+1]);par[root(p.ix[t+1])]=root(p.ix[t+2]);}
 const g=new Map();for(let i=0;i<n;i++){const r=root(i);(g.get(r)||g.set(r,[]).get(r)).push([p.P[i*3],p.P[i*3+1],p.P[i*3+2]]);}
 for(const v of g.values())out.push({mat:p.mat,v});}return out;};

const box=m=>{const lo=[9e9,9e9,9e9],hi=[-9e9,-9e9,-9e9];for(const p of m.prims)if(p.mat==='skin')for(let i=0;i<p.P.length;i++){lo[i%3]=Math.min(lo[i%3],p.P[i]);hi[i%3]=Math.max(hi[i%3],p.P[i]);}return[lo,hi];};
for(const a of process.argv.slice(2)){const[id,f,lf]=a.split('=');const ms=await C.load(f),ml=await C.load(lf||G+'/'+M[id].file),[sl,sh]=box(ms),[ll,lh]=box(ml);
 const H=sh[1]-sl[1],c=.006*H,grid=new Map(),K=(x,y,z)=>x+','+y+','+z,put=x=>{const k=K(...x.map(q=>Math.floor(q/c)));(grid.get(k)||grid.set(k,[]).get(k)).push(x);};
 for(const p of ml.prims){if(p.mat!=='skin')continue;const P=Array.from({length:p.P.length/3},(_,i)=>[0,1,2].map(q=>(p.P[i*3+q]-(ll[q]+lh[q])/2)*(sh[q]-sl[q])/(lh[q]-ll[q])+(sl[q]+sh[q])/2));
  for(let t=0;t<p.ix.length;t+=3){const A=P[p.ix[t]],B=P[p.ix[t+1]],D=P[p.ix[t+2]],e=Math.max(...[[A,B],[B,D],[A,D]].map(([u,v])=>Math.hypot(u[0]-v[0],u[1]-v[1],u[2]-v[2]))),n=Math.min(60,Math.max(1,Math.ceil(e/c)));for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++)put([0,1,2].map(q=>A[q]+(B[q]-A[q])*i/n+(D[q]-A[q])*j/n));}}
 const near=p=>{let b=9;const g=p.map(q=>Math.floor(q/c));for(let i=-2;i<3;i++)for(let j=-2;j<3;j++)for(let k=-2;k<3;k++)for(const q of grid.get(K(g[0]+i,g[1]+j,g[2]+k))||[])b=Math.min(b,Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2]));return b/H;};
 const small=comps(ms).filter(s=>s.mat==='skin'&&s.v.length<400);let gone=0,tip=0;const big=[];
 for(const s of small){const m=[0,1,2].map(q=>s.v.reduce((a,x)=>a+x[q],0)/s.v.length);let d=0;for(const x of s.v)d=Math.max(d,Math.hypot(x[0]-m[0],x[1]-m[1],x[2]-m[2]));const far=s.v.filter(x=>near(x)>.01).length/s.v.length;if(far>.5)gone++;if(far>.1){tip++;big.push([+(d/H).toFixed(3),+far.toFixed(2),m.map(q=>+(q/H).toFixed(2))]);}}
 big.sort((a,b)=>b[0]*b[1]-a[0]*a[1]);console.log(id,'small pieces',small.length,'| mostly gone',gone,'| partly gone',tip,'| worst',JSON.stringify(big.slice(0,4)));}
