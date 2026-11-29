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
attribute float _slot;
varying vec3 vWorld; varying vec3 vN; varying vec3 vObj; varying float vSlot;
void main(){
  ${SKIN}
  vObj = position; vSlot = _slot;
  vec4 w = modelMatrix*vec4(transformed, 1.0);
  vWorld = w.xyz; vN = normalize(mat3(modelMatrix)*objectNormal);
  gl_Position = projectionMatrix*viewMatrix*w;
}`;
const FRAG = /* glsl */`
${CEL_HEAD}
uniform vec3 uPal[16];
varying vec3 vWorld; varying vec3 vN; varying vec3 vObj; varying float vSlot;
${CEL_FRAG_LIB}
void main(){
  int s = int(floor(vSlot + 0.5));
  vec3 alb = uPal[s];
  if (s == 3) alb = mix(uPal[3], uPal[4], step(0.5, fract(vObj.z*5.0)));            // woven stripes
  if (s == 7) alb = mix(uPal[7], uPal[8], step(0.5, fract(vObj.y*8.0)));
  vec3 n = normalize(vN);
  gl_FragColor = vec4(applyFog(cel(alb, n), length(vWorld - cameraPosition)), 1.0);
}`;
const OVERT = /* glsl */`
#include <skinning_pars_vertex>
uniform float uThick;
varying vec3 vWorld;
void main(){
  ${SKIN}
  vec3 p = transformed + normalize(objectNormal)*uThick;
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
export function instantiate(name, palette, { outline = 0.03 } = {}) {
  const src = cache.get(name); if (!src) throw new Error(`creature ${name} not loaded`);
  const root = SkeletonUtils.clone(src);
  const bones = {}; let skinned = null;
  root.traverse((o) => { if (o.isBone) bones[o.name] = o; if (o.isSkinnedMesh) skinned = o; });
  const pal = Array.from({ length: 16 }, (_, i) => hex(palette[i] ?? 0xff00ff));
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: { ...Light.uniforms, uPal: { value: pal } } });
  skinned.material = mat; skinned.frustumCulled = false;
  const ink = new THREE.SkinnedMesh(skinned.geometry, new THREE.ShaderMaterial({ vertexShader: OVERT, fragmentShader: OFRAG, side: THREE.BackSide, uniforms: { ...Light.uniforms, uThick: { value: outline } } }));
  ink.frustumCulled = false; skinned.parent.add(ink); ink.bind(skinned.skeleton, skinned.bindMatrix);
  return { root, bones, mesh: skinned, ink, setPalette(p) { p.forEach((c, i) => pal[i].set(c)); } };
}
