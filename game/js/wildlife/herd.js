// Draws all animals. One draw call per kind and level of detail; every animal has one row of bone matrices in a shared texture, so a flock costs almost the same as one bird.
// Fish use a second material: the water of the world is solid, so a fish under it is drawn onto the surface where your eye meets the water, bent, tinted and dimmed by the water in between.
import * as THREE from 'three';
export const BONES = 24; const W = BONES * 3, M = new THREE.Matrix4(), S = new THREE.Sphere(), F = new THREE.Frustum();
const HEAD = /* glsl */`
attribute vec4 aB, aW, aI; uniform highp sampler2D uBones; varying float vFade; varying float vGl;
vec4 rA, rB, rC;
void bend(){ int y=int(aI.x+.5); rA=vec4(0.); rB=vec4(0.); rC=vec4(0.); for(int k=0;k<4;k++){ float w=aW[k]; if(w>0.){ int x=int(aB[k]+.5)*3; rA+=w*texelFetch(uBones,ivec2(x,y),0); rB+=w*texelFetch(uBones,ivec2(x+1,y),0); rC+=w*texelFetch(uBones,ivec2(x+2,y),0); } } vFade=aI.y; }
`;
const DITHER = /* glsl */`if(vFade<.995){ vec3 q=fract(vec3(gl_FragCoord.xyx)*.1031); q+=dot(q,q.yzx+33.33); if(fract((q.x+q.y)*q.z)>vFade) discard; }`;
export class Herd {
  constructor(g, shapes, rows = 256) {
    this.g = g; this.shapes = shapes; this.rows = rows; this.data = new Float32Array(W * rows * 4); this.tex = new THREE.DataTexture(this.data, W, rows, THREE.RGBAFormat, THREE.FloatType); this.tex.needsUpdate = true; this.free = []; for (let i = rows - 1; i >= 0; i--) this.free.push(i);
    this.group = new THREE.Group(); this.group.name = 'wildlife'; g.scene.add(this.group); this.batches = new Map(); this.u = { uBones: { value: this.tex }, uT: { value: 0 }, uRim: { value: 0.22 } }; this.origin = new THREE.Vector3(); this.drawn = 0; this.calls = 0; this.models = new Set();
  }
  row() { return this.free.length ? this.free.pop() : -1; }
  drop(r) { if (r >= 0) this.free.push(r); }
  write(r, skin) { this.data.set(skin, r * W * 4); this.dirty = true; }
  patch(m, wet, depth) {
    m.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, this.u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + HEAD + (wet ? 'uniform float uT; varying float vPath, vFres;' : ''));
      const move = 'transformed=vec3(dot(rA,vec4(transformed,1.)),dot(rB,vec4(transformed,1.)),dot(rC,vec4(transformed,1.)));';
      if (depth) { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', 'bend();\n#include <begin_vertex>\n' + move); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vFade;').replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n' + DITHER); return; }
      s.vertexShader = s.vertexShader.replace('#include <beginnormal_vertex>', 'bend();\n#include <beginnormal_vertex>\nobjectNormal=normalize(vec3(dot(rA.xyz,objectNormal),dot(rB.xyz,objectNormal),dot(rC.xyz,objectNormal))+vec3(0.,1e-5,0.));').replace('#include <begin_vertex>', '#include <begin_vertex>\n' + move);
      if (wet) s.vertexShader = s.vertexShader.replace('#include <project_vertex>', /* glsl */`#include <project_vertex>
        vPath=0.; vFres=0.; { vec3 wp=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz, C=cameraPosition; float lv=aI.z; if(C.y>lv+.02 && wp.y<lv){
          vec3 A=wp; A.y=lv-(lv-wp.y)*.78; float dp=lv-wp.y; A.xz+=vec2(sin(uT*2.1+wp.z*3.+wp.x*1.3),cos(uT*1.7+wp.x*2.7))*min(dp*.012,.02);
          vec3 D=wp-C; float t=(C.y-lv)/max(-D.y,1e-4), len=length(D); vPath=len*(1.-t); vec3 cw=(modelMatrix*vec4(instanceMatrix[3].xyz,1.)).xyz-C; float tc=clamp((C.y-lv)/max(-cw.y,1e-4),0.,1.), pc=length(cw)*(1.-tc);
          vec3 d=D/len; float pull=(aI.w<.26?1.1:.17)*(1.-min(pc,30.)*.012)+clamp((pc-vPath)*.18,-.14,.14); pull=max(pull,.02); vec3 q=C+D*t-d*min(pull,len*t*.5);
          gl_Position=projectionMatrix*viewMatrix*vec4(A,1.); vec4 c=projectionMatrix*viewMatrix*vec4(q,1.); gl_Position.z=c.z/c.w*gl_Position.w; vFres=pow(1.-abs(d.y),3.5); vPath+=1e-3; } } vGl=aI.w;`);
      s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying float vFade, vGl; uniform float uRim; ${wet ? 'varying float vPath, vFres;' : ''}`).replace('#include <map_fragment>', `#include <map_fragment>\n float gls=diffuseColor.a; diffuseColor.a=1.; ${DITHER}`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.94,.24,gls);')
        .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n { float rim=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.); reflectedLight.indirectDiffuse+=diffuseColor.rgb*ambientLightColor*rim*uRim*3.; }');
      if (wet) s.fragmentShader = s.fragmentShader.replace('#include <dithering_fragment>', /* glsl */`#include <dithering_fragment>
        if(vPath>0.){ float k=1.-exp(-vPath*.55); gl_FragColor.rgb*=mix(vec3(1.),vec3(.52,.86,.92),k); gl_FragColor.a=exp(-vPath*vGl)*(1.-.88*vFres); }`);
    }; m.customProgramCacheKey = () => 'wildlife' + (wet ? 'W' : '') + (depth ? 'D' : ''); return m;
  }
  batch(L, wet) {
    const key = L.id + '|' + L.lod + (wet ? 'w' : ''); let b = this.batches.get(key); if (b) return b; const cap = 96, geo = new THREE.BufferGeometry(); for (const k in L.attr) geo.setAttribute(k, L.attr[k]); geo.setIndex(L.index); const inst = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4); inst.setUsage(THREE.DynamicDrawUsage); geo.setAttribute('aI', inst);
    const mat = this.patch(new THREE.MeshStandardMaterial({ map: L.tex, metalness: 0, envMapIntensity: 0.7, transparent: wet }), wet); const mesh = new THREE.InstancedMesh(geo, mat, cap); mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); mesh.frustumCulled = false; mesh.matrixAutoUpdate = false; mesh.count = 0; mesh.visible = false; mesh.castShadow = !wet && L.lod < 2; mesh.receiveShadow = L.lod < 2; if (wet) mesh.renderOrder = 4; if (mesh.castShadow) mesh.customDepthMaterial = (this.dm ||= this.patch(new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }), false, true));
    this.group.add(mesh); b = { key, mesh, inst, mat, L, cap, n: 0, used: this.g.time }; this.batches.set(key, b); return b;
  }
  begin(cam) { for (const b of this.batches.values()) b.n = 0; cam.updateMatrixWorld?.(); F.setFromProjectionMatrix(M.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)); const o = this.origin; if (Math.abs(cam.position.x - o.x) > 48 || Math.abs(cam.position.z - o.z) > 48) { o.set(Math.round(cam.position.x / 32) * 32, 0, Math.round(cam.position.z / 32) * 32); } this.group.position.copy(o); this.group.updateMatrixWorld(true); this.drawn = 0; }
  sees(pos, r) { S.center.copy(pos); S.radius = r; return F.intersectsSphere(S); }
  /** One animal into its batch. e = 16 numbers of its place in the world. */
  put(L, wet, e, row, fade, water, soak) { const b = this.batch(L, wet); if (b.n >= b.cap) return; const a = b.mesh.instanceMatrix.array, o = b.n * 16, i = b.n * 4, q = b.inst.array, c = this.origin; for (let k = 0; k < 16; k++) a[o + k] = e[k]; a[o + 12] -= c.x; a[o + 14] -= c.z; q[i] = row; q[i + 1] = fade; q[i + 2] = water; q[i + 3] = soak; b.n++; this.drawn++; }
  end(dt) { this.u.uT.value += dt; this.calls = 0; for (const b of this.batches.values()) { const m = b.mesh; m.count = b.n; m.visible = b.n > 0; if (!b.n) continue; this.calls++; b.used = this.g.time; m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, b.n * 16); m.instanceMatrix.needsUpdate = true; b.inst.clearUpdateRanges(); b.inst.addUpdateRange(0, b.n * 4); b.inst.needsUpdate = true; } if (this.dirty) { this.tex.needsUpdate = true; this.dirty = false; } }
  remove(L) { for (const [k, b] of this.batches) if (b.L === L) { this.group.remove(b.mesh); b.mat.dispose(); b.mesh.geometry.dispose(); b.mesh.dispose(); this.batches.delete(k); } }
  /** A single animal as an ordinary Object3D (a caught fish in the hand, a fish on a plate). */
  single(L, row) { const geo = new THREE.BufferGeometry(); for (const k in L.attr) geo.setAttribute(k, L.attr[k]); geo.setIndex(L.index); geo.setAttribute('aI', new THREE.InstancedBufferAttribute(new Float32Array([row, 1, -1e6, 0]), 4)); const m = new THREE.InstancedMesh(geo, this.patch(new THREE.MeshStandardMaterial({ map: L.tex, metalness: 0, envMapIntensity: 0.7 }), false), 1); m.setMatrixAt(0, M.identity()); m.frustumCulled = false; m.castShadow = true; m.receiveShadow = true; m.customDepthMaterial = (this.dm ||= this.patch(new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }), false, true)); return m; }
  /** Lets go of a single animal without touching the data it shares with the herd. */
  freeSingle(m) { if (!m) return; const g = m.geometry; for (const k of Object.keys(g.attributes)) if (k !== 'aI') g.deleteAttribute(k); g.setIndex(null); g.dispose(); m.material.dispose(); m.dispose(); m.removeFromParent(); }
  dispose() { for (const b of this.batches.values()) { b.mat.dispose(); b.mesh.geometry.dispose(); b.mesh.dispose(); } this.batches.clear(); this.dm?.dispose(); this.tex.dispose(); this.g.scene.remove(this.group); }
}
