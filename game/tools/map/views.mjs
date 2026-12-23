// Makes the page script for pictures of a place. node views.mjs PLACE "name:ex,ey,ez>tx,ty,tz@hour[!fov]" ...   coordinates are local to the place (y above its centre height)
//   above@13   far@19   top@10      three views that need no numbers
//   FAKE="dx,dz,r,depth,blend;..." in front of go.sh digs holes into the land for these pictures only (a cliff before the land has one)
//   room:TRADE@13                   stands inside the house whose owner, trade or name contains TRADE and looks from the door into the room (room:TRADE/back = from the back to the door)
//   spot:KIND@10                    stands 9 m in front of a spot and looks at it
const [, , place, ...V] = process.argv;
const B = { above: '70,75,95>0,0,0', far: '0,30,500>0,20,0', top: '0,150,1>0,0,0' };
const L = V.map((s) => { let fov = 58, h = 10; s = s.replace(/!([\d.]+)$/, (_, f) => (fov = +f, '')).replace(/@([\d.]+)$/, (_, f) => (h = +f, '')); let [n, r = ''] = s.split(/:(.*)/); if (n === 'room' || n === 'spot') return { n: n + '_' + r.replace(/\W+/g, '_') + '_' + h, room: n === 'room' ? r : '', spot: n === 'spot' ? r : '', h, fov: n === 'room' ? 72 : fov }; if (!r) { r = B[n]; n += '_' + h; } if (!r) { console.error('no such view: ' + n); process.exit(1); } const [e, t] = r.split('>').map((q) => q.split(',').map(Number)); return { n, e, t, h, fov }; });
L.sort((a, b) => a.h - b.h);
console.log(`
const g=game, P=g.world.places, p=P.all.find(q=>q.id===${JSON.stringify(place)}), out=[]; document.querySelectorAll('#ui,.ui,.hud').forEach(e=>e.style.display='none');
const st=document.createElement('style'); st.textContent='body>*:not(canvas):not(#view){visibility:hidden!important}'; document.head.appendChild(st);
${(process.env.FAKE || '').split(';').filter(Boolean).map((q, i) => { const [x, z, r, d, b] = q.split(',').map(Number); return `g.world.land.setPatch('fake${i}',{x:p.x+${x},z:p.z+${z},r:${r},y:p.y-${d},blend:${b}});`; }).join(' ')} g.player.pos.set(p.x,p.y+2,p.z+8); await g.world.teleport(g.player.pos.clone()); await run(1);
const s=P.on.get(${JSON.stringify(place)}); out.push('state '+s?.state+' tris '+(s?.view?.tris|0)+' lamps '+s?.view?.lamps.length+' spots '+s?.spots?.length);
let hh=-1; for(const v of ${JSON.stringify(L)}){ if(v.h!==hh){ hh=v.h; g.world.hour=v.h; g.world.settle?.(); }
 if(v.room){ const back=v.room.endsWith('/back'), w=v.room.replace('/back','').toLowerCase(), L=P.indoor.list(${JSON.stringify(place)}), q=L.find(o=>[o.R.o.owner,o.R.o.trade,o.R.o.name].some(t=>String(t||'').toLowerCase().includes(w))); if(!q){ out.push(v.n+': no such room, there are '+L.map(o=>o.R.o.owner+'/'+o.R.o.name).join(', ')); continue; } let z0=0,x0=0,x1=0; for(const c of q.R.poly){ z0=Math.min(z0,c[1]); x0=Math.min(x0,c[0]); x1=Math.max(x1,c[0]); } const W=(lx,ly,lz)=>[q.x+lx*q.c+lz*q.s-p.x, q.y+ly-p.y, q.z-lx*q.s+lz*q.c-p.z]; const pl=W(0,.1,-1.4), wt=(a)=>g.player.pos.set(p.x+a[0],p.y+a[1],p.z+a[2]); wt(W(0,.1,1.2)); await run(.4); await P.indoor.load(q); q.holdT=9; for(let i=0;i<14;i++){ wt(W(0,.1,.6)); await run(.1); } await P.indoor.ready(g.player.pos.set(p.x+pl[0],p.y+pl[1],p.z+pl[2])); await run(.3); v.keep=pl; v.e=back?W(x0*.35,1.75,z0*.86):W(x1*.18,1.85,-.75); v.t=back?W(0,1.1,0):W(x0*.3,1.0,z0); out.push(v.n+' '+q.R.o.owner+' '+q.R.o.name+' depth '+(-z0).toFixed(1)+' width '+(x1-x0).toFixed(1)+' state '+q.state); }
 if(v.spot){ const q=(s.spots||[]).find(o=>o.kind===v.spot); if(!q){ out.push('no spot '+v.spot); continue; } v.e=[q.x+Math.sin(q.yaw+Math.PI)*9,q.y+2.6,q.z+Math.cos(q.yaw+Math.PI)*9]; v.t=[q.x,q.y+1.2,q.z]; if(v.spot!=='ring'){ const k=[q.x-Math.sin(q.yaw+Math.PI)*0,0]; } }
 const gx=p.x+(v.keep||v.e)[0], gz=p.z+(v.keep||v.e)[2]; g.player.pos.set(gx,v.keep?p.y+v.keep[1]:Math.max(g.world.heightAt(gx,gz),p.y-20),gz); if(g.player.vel) g.player.vel.set(0,0,0);
 const set=()=>{ const c=g.camera; c.position.set(p.x+v.e[0],p.y+v.e[1],p.z+v.e[2]); c.fov=v.fov; c.updateProjectionMatrix(); c.lookAt(p.x+v.t[0],p.y+v.t[1],p.z+v.t[2]); c.updateMatrixWorld(true); };
 const ro=g.player.root||g.player.model||g.player.obj; await run(.4); for(let i=0;i<12;i++){ g.step(1/30); set(); g.world.update?.(0); } set(); if(ro) ro.visible=false;
 g.renderer.info.autoReset=false; g.renderer.info.reset(); set(); g.draw(); out.push(v.n+' calls '+g.renderer.info.render.calls+' tris '+(g.renderer.info.render.triangles/1e6).toFixed(2)+'M'); g.renderer.info.autoReset=true;
 await __shot(v.n); }
return out.join('\\n');`);
