// Real skinned models (GLB from tools/model) drawn with the cel-shading: palette slots per vertex, hard two-tone light,
// an inverted-hull ink line that follows the same skeleton, one material per instance so every explorer has their own colours.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import { Light, CEL_HEAD, CEL_FRAG_LIB } from './cel.js';

const SKIN = /* glsl */`
#include <skinbase_vertex>
vec3 transformed = position; vec3 objectNormal = normal;
#include <skinning_vertex>
#include <skinnormal_vertex>`;

const VERT = /* glsl */`
${CEL_HEAD}
#include <skinning_pars_vertex>
attribute float _slot; attribute float _seam;
varying vec3 vWorld; varying vec3 vN; varying vec3 vObj; varying float vSlot; varying float vSeam;
void main(){
  ${SKIN}
  vObj = position; vSlot = _slot; vSeam = _seam;
  vec4 w = modelMatrix*vec4(transformed, 1.0);
  vWorld = w.xyz; vN = normalize(mat3(modelMatrix)*objectNormal);
  gl_Position = projectionMatrix*viewMatrix*w;
}`;
const FRAG = /* glsl */`
${CEL_HEAD}
uniform vec3 uPal[16]; uniform float uSeamW;
varying vec3 vWorld; varying vec3 vN; varying vec3 vObj; varying float vSlot; varying float vSeam;
${CEL_FRAG_LIB}
void main(){
  int s = int(floor(vSlot + 0.5));
  vec3 alb = uPal[s];
  if (s == 3) alb = mix(uPal[3], uPal[4], step(0.5, fract(vObj.z*5.0)));            // woven stripes
  if (s == 7) alb = mix(uPal[7], uPal[8], step(0.5, fract(vObj.y*8.0)));
  vec3 n = normalize(vN);
  vec3 col = cel(alb, n);
  float ndl = dot(n, uSunDir);
  float ink = 1.0 - step(fwidth(ndl)*1.4, abs(ndl - 0.10));          // a thin ink line where light turns to shadow
  float dist = length(vWorld - cameraPosition);
  col = mix(col, vec3(0.10,0.07,0.22), ink*step(dist, 90.0)*0.7);
  // fine inner lines where one body part meets another: hump, neck, shoulder, haunch, each leg segment, the cloak and the hood
  float lw = uSeamW*(0.8*uPix + 0.4);                              // line width in pixels: constant on screen, only at true boundaries
  float seamLine = 1.0 - step(fwidth(vSeam)*lw, vSeam);
  col = mix(col, vec3(0.10,0.07,0.22), seamLine*step(vSeam, 0.2)*step(dist, 140.0)*0.9);
  gl_FragColor = vec4(applyFog(col, length(vWorld - cameraPosition)), 1.0);
}`;
const OVERT = /* glsl */`
#include <skinning_pars_vertex>
uniform float uThick;
varying vec3 vWorld;
void main(){
  ${SKIN}
  vec4 mv0 = modelViewMatrix*vec4(transformed, 1.0);
  float kd = clamp(0.8 + (-mv0.z)*0.011, 1.0, 3.4);                  // keeps the line's weight on screen at a distance
  vec3 p = transformed + normalize(objectNormal)*uThick*kd;
  vec4 w = modelMatrix*vec4(p, 1.0); vWorld = w.xyz;
  gl_Position = projectionMatrix*viewMatrix*w;
}`;
const OFRAG = /* glsl */`
${CEL_HEAD}
varying vec3 vWorld;
${CEL_FRAG_LIB}
void main(){ gl_FragColor = vec4(applyFog(vec3(0.07,0.05,0.17)*(0.4+0.6*uLit), length(vWorld - cameraPosition)), 1.0); }`;

const cache = new Map();
export async function loadCreature(name) {
  if (cache.has(name)) return cache.get(name);
  const gltf = await new GLTFLoader().loadAsync(`models/${name}.glb`);
  cache.set(name, gltf.scene);
  return gltf.scene;
}

export const hasCreature = (n) => cache.has(n);
export const hex = (n) => new THREE.Color(n);

// palette: array of up to 16 hex numbers (slot -> colour)
export function instantiate(name, palette, { outline = 0.035, seam = 1.0 } = {}) {
  const src = cache.get(name); if (!src) throw new Error(`creature ${name} not loaded`);
  const root = SkeletonUtils.clone(src);
  const bones = {}; let skinned = null;
  root.traverse((o) => { if (o.isBone) bones[o.name] = o; if (o.isSkinnedMesh) skinned = o; });
  const pal = Array.from({ length: 16 }, (_, i) => hex(palette[i] ?? 0xff00ff));
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: { ...Light.uniforms, uPal: { value: pal }, uSeamW: { value: seam } } });
  skinned.material = mat; skinned.frustumCulled = false;
  const ink = new THREE.SkinnedMesh(skinned.geometry, new THREE.ShaderMaterial({ vertexShader: OVERT, fragmentShader: OFRAG, side: THREE.BackSide, uniforms: { ...Light.uniforms, uThick: { value: outline } } }));
  ink.frustumCulled = false; skinned.parent.add(ink); ink.bind(skinned.skeleton, skinned.bindMatrix);
  return { root, bones, mesh: skinned, ink, setPalette(p) { p.forEach((c, i) => pal[i].set(c)); } };
}
