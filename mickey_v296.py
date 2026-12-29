from pathlib import Path
import hashlib
RIG_JS=r'''
// Meshy source model, offline skinning; self-contained GLB reader for this specific asset.
let pendingRig296=null,rigRequested296=false,rigState296='fallback';
async function loadRig296(){
 if(rigRequested296)return;rigRequested296=true;rigState296='loading';let mesh=null,sk=null,mat=null,tex=[];
 try{
  const response=await fetch('./assets296/mickey-rigged.glb');if(!response.ok)throw Error('Missing rigged GLB');const raw=await response.arrayBuffer(),dv=new DataView(raw);
  if(dv.getUint32(0,true)!==0x46546c67||dv.getUint32(4,true)!==2||dv.getUint32(8,true)!==raw.byteLength)throw Error('Invalid GLB');
  const len=dv.getUint32(12,true),g=JSON.parse(new TextDecoder().decode(new Uint8Array(raw,20,len))),base=28+len;
  const bytes=i=>{let v=g.bufferViews[i];return new Uint8Array(raw,base+(v.byteOffset||0),v.byteLength);};
  function read(i){const a=g.accessors[i],v=g.bufferViews[a.bufferView],C={5121:Uint8Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array}[a.componentType],n={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16}[a.type];if(!C||!n||v.byteStride)throw Error('Unsupported accessor');return new C(raw,base+(v.byteOffset||0)+(a.byteOffset||0),a.count*n);}
  const skin=g.skins[0],jointIds=skin.joints,parents={};if(jointIds.length!==22)throw Error('Unexpected rig');for(let id of jointIds)for(let child of g.nodes[id].children||[])parents[child]=id;
  sk=new B.Skeleton('Mickey Meshy rig','mickey296',scene);let bones={},byId={};for(let id of jointIds){const n=g.nodes[id];if(parents[id]&&!byId[parents[id]])throw Error('Bad joint order');byId[id]=bones[n.name]=new B.Bone(n.name,sk,byId[parents[id]]||null,B.Matrix.Translation(...n.translation));}
  const prim=g.meshes[0].primitives[0],a=prim.attributes,d=new B.VertexData();d.positions=read(a.POSITION);d.normals=read(a.NORMAL);d.uvs=read(a.TEXCOORD_0);d.indices=read(prim.indices);d.matricesIndices=Float32Array.from(read(a.JOINTS_0));d.matricesWeights=read(a.WEIGHTS_0);
  if(d.positions.length/3!==75198||d.indices.length/3!==137458||d.positions.length/3*4!==d.matricesWeights.length)throw Error('Bad full-resolution rig');
  mesh=new B.Mesh('Mickey Meshy skinned GLB',scene);mesh.setEnabled(false);d.applyToMesh(mesh,false);mesh.skeleton=sk;mesh.numBoneInfluencers=4;mesh.computeBonesUsingShaders=true;mesh.isPickable=false;mesh.receiveShadows=true;mesh.alwaysSelectAsActiveMesh=true;
  mat=new B.PBRMaterial('Mickey Meshy original PBR',scene);mat.backFaceCulling=false;mat.twoSidedLighting=true;mat.albedoColor=B.Color3.White();mat.metallic=1;mat.roughness=1;mat.useRoughnessFromMetallicTextureGreen=true;mat.useMetallnessFromMetallicTextureBlue=true;mat.useRoughnessFromMetallicTextureAlpha=false;
  function texture(i,linear=false){return new Promise((resolve,reject)=>{const im=g.images[i],url=URL.createObjectURL(new Blob([bytes(im.bufferView)],{type:im.mimeType}));let tx;try{tx=new B.Texture(url,scene,false,false,B.Texture.TRILINEAR_SAMPLINGMODE,()=>{URL.revokeObjectURL(url);resolve(tx)},()=>{URL.revokeObjectURL(url);reject(Error('GLB texture failed'))});tx.gammaSpace=!linear;tex.push(tx);}catch(e){URL.revokeObjectURL(url);reject(e);}});}
  mat.albedoTexture=await texture(0);mat.metallicTexture=await texture(1,true);mat.bumpTexture=await texture(2,true);mat.bumpTexture.level=1;
  mesh.material=mat;pendingRig296={sk,bones,meshes:[mesh],vertices:d.positions.length/3,tris:d.indices.length/3,softVertices:d.positions.length/3,pose:{},state:'idle',source:'Meshy GLB',revision:'2.9.6'};rigState296='ready';
 }catch(e){rigState296='fallback';console.warn('Mickey rig fallback',e);try{mesh?.dispose();sk?.dispose();mat?.dispose();for(let t of tex)t.dispose()}catch(_){} }
}
function swapRig296(){if(!pendingRig296)return;if(remaster){for(let m of remaster.meshes){try{shadows?.removeShadowCaster(m,false);m.setEnabled(false);m.dispose()}catch(e){}}try{remaster.sk.dispose()}catch(e){}}remaster=pendingRig296;pendingRig296=null;for(let m of remaster.meshes){m.setEnabled(true);if(shadows)shadows.addShadowCaster(m,false);}rigState296='active';}
'''
def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a));html=html.replace(a,b,1)
 rep('ADVENTURE · v2.9.4 MICKEY STUDIO SCULPT','ADVENTURE · v2.9.6 MICKEY MESHY RIG')
 rep('let remaster=null;','let remaster=null;\n'+RIG_JS)
 rep('if(!remaster)remaster=buildRemaster();let r=remaster,','if(!remaster)remaster=buildRemaster();if(new URLSearchParams(location.search).get(\'character\')!==\'studio\')loadRig296();swapRig296();let r=remaster,')
 html=html.replace('?v=2.9.4','?v=2.9.6').replace("safe.searchParams.set('v','2.9.4')","safe.searchParams.set('v','2.9.6')")
 # expose active asset status, keep preexisting diagnostic data
 rep('window.__mickeyStatus=()=>','window.__mickeyRig296=()=>({status:rigState296,source:remaster?.source||\'studio\',triangles:remaster?.tris||0,bones:remaster?.sk?.bones?.length||0});window.__mickeyStatus=()=>')
 return html

def build_v296(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v294.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');a=p.parent/'assets296';a.mkdir(exist_ok=True);asset=Path(__file__).parent/'mesh296';data=b''.join((asset/f'part{i:02d}.bin').read_bytes() for i in range(7));assert hashlib.sha256(data).hexdigest()=='891293ff9e92a694d6826d4b4dd96053d40b61043d183d445ff4493bde8c74c1';(a/'mickey-rigged.glb').write_bytes(data);sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v294-core','mickey-v296-core'),encoding='utf-8');print('v2.9.6 Meshy GLB: 22 joints, weighted animated limbs, original full-resolution geometry and PBR maps, fallback',flush=True)
