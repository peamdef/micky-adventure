from pathlib import Path
import zipfile,hashlib

PUI_JS=r'''
// Pui Pui reuses the full Meshy body geometry and original normal/roughness maps,
// but owns an independent skeleton, black body material and skinned cloth hood.
let puiRig297=null,puiLoading297=false,puiFailed297=false,puiUsed297=false,puiDefinition297=null;
async function loadPui297(){
 if(puiLoading297||puiFailed297||puiRig297||!puiDefinition297||remaster?.source!=='Meshy GLB')return;
 puiLoading297=true;let sk=null,body=null,hood=null,bodyMat=null,hoodMat=null,tex=[];
 try{
  const hero=remaster.meshes[0],def=puiDefinition297;
  const res=await fetch('./assets297/hood.json');if(!res.ok)throw Error('Pui hood missing');const h=await res.json();
  if(h.p.length!==3912*3||h.i.length!==7416*3||h.n.length!==h.p.length||h.uv.length!==3912*2)throw Error('Bad hood geometry');
  sk=new B.Skeleton('Pui Pui Meshy rig','pui297',scene);let bones={},byId={};for(let id of def.jointIds){const n=def.nodes[id];byId[id]=bones[n.name]=new B.Bone(n.name,sk,byId[def.parents[id]]||null,B.Matrix.Translation(...n.translation));}
  body=hero.clone('Pui Pui full-resolution Meshy',null,true);body.setEnabled(false);body.skeleton=sk;body.numBoneInfluencers=4;body.isPickable=false;body.receiveShadows=true;body.alwaysSelectAsActiveMesh=true;
  function makeMat(name){let m=new B.PBRMaterial(name,scene);m.backFaceCulling=false;m.twoSidedLighting=true;m.albedoColor=B.Color3.White();return m;}
  bodyMat=makeMat('Pui Pui black knit 2K');bodyMat.metallic=1;bodyMat.roughness=1;bodyMat.useRoughnessFromMetallicTextureGreen=true;bodyMat.useMetallnessFromMetallicTextureBlue=true;bodyMat.useRoughnessFromMetallicTextureAlpha=false;bodyMat.metallicTexture=hero.material.metallicTexture;bodyMat.bumpTexture=hero.material.bumpTexture;
  function texLoad(path){return new Promise((resolve,reject)=>{let tx;tx=new B.Texture(path,scene,false,false,B.Texture.TRILINEAR_SAMPLINGMODE,()=>resolve(tx),()=>reject(Error('Pui texture missing')));tex.push(tx);});}
  bodyMat.albedoTexture=await texLoad('./assets297/body.jpg');body.material=bodyMat;
  hoodMat=makeMat('Pui Pui black hood');hoodMat.metallic=0;hoodMat.roughness=.93;hoodMat.albedoTexture=await texLoad('./assets297/hood.jpg');
  hood=new B.Mesh('Pui Pui hood with rolled edge and seam',scene);hood.setEnabled(false);let d=new B.VertexData();d.positions=Float32Array.from(h.p);d.normals=Float32Array.from(h.n);d.uvs=Float32Array.from(h.uv);d.indices=Uint32Array.from(h.i);d.matricesIndices=new Float32Array(3912*4);d.matricesWeights=new Float32Array(3912*4);let headIndex=sk.bones.indexOf(bones.head);for(let i=0;i<3912;i++){d.matricesIndices[i*4]=headIndex;d.matricesWeights[i*4]=1;}d.applyToMesh(hood,false);hood.skeleton=sk;hood.numBoneInfluencers=4;hood.computeBonesUsingShaders=true;hood.isPickable=false;hood.receiveShadows=true;hood.alwaysSelectAsActiveMesh=true;hood.material=hoodMat;
  puiRig297={sk,bones,meshes:[body,hood]};if(shadows){shadows.addShadowCaster(body,false);shadows.addShadowCaster(hood,false);}
 }catch(e){puiFailed297=true;console.warn('Pui Meshy fallback',e);try{body?.dispose();hood?.dispose();sk?.dispose();bodyMat?.dispose();hoodMat?.dispose();for(let tx of tex)tx.dispose()}catch(_){} }finally{puiLoading297=false;}
}
function drawPuiMeshy297(base,expression,clock){
 if(!puiRig297){loadPui297();return false;}
 const r=puiRig297,playful=expression==='play'||expression==='reunion',still=expression==='owner'||expression==='ownerLeave'||expression==='still',sad=expression==='steal'||expression==='sad';
 const nod=still?0:sad?.10:playful?-.065+Math.sin(clock*5)*.045:Math.sin(clock*1.8)*.025,tilt=still?0:sad?-.045:Math.sin(clock*(playful?4:1.3))*(playful?.075:.025);
 function rotate(name,x,y,z){r.bones[name].setRotation(new B.Vector3(x,y,z),B.Space.LOCAL)}
 rotate('head',nod,0,tilt);rotate('spine',still?0:sad?.035:Math.sin(clock*2)*.012,0,0);for(let side of [-1,1]){let s=side<0?'L':'R';rotate('upper'+s,playful&&!still?Math.sin(clock*5+side)*.10:0,0,playful&&!still?side*.07:0);rotate('elbow'+s,playful&&!still?-.10:0,0,0);rotate('ear'+s,0,0,0);}
 const world=B.Matrix.FromArray(mul(base,S(.76,.76,.76)));for(let mesh of r.meshes){mesh.setEnabled(true);mesh.freezeWorldMatrix(world);}puiUsed297=true;return true;
}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a));html=html.replace(a,b,1)
 rep('ADVENTURE · v2.9.6 MICKEY MESHY RIG','ADVENTURE · v2.9.7 MESHY DUO')
 rep('let remaster=null;','let remaster=null;\n'+PUI_JS)
 rep("sk=new B.Skeleton('Mickey Meshy rig','mickey296',scene);", "puiDefinition297={jointIds:[...jointIds],nodes:g.nodes,parents};sk=new B.Skeleton('Mickey Meshy rig','mickey296',scene);")
 rep("function drawPui282(base,expression='idle',clock=0){", "function drawPui282(base,expression='idle',clock=0){if(drawPuiMeshy297(base,expression,clock))return;")
 rep('function frameBegin(){','function frameBegin(){puiUsed297=false;')
 rep('function frameEnd(){','function frameEnd(){if(puiRig297&&!puiUsed297)for(let m of puiRig297.meshes)m.setEnabled(false);')
 rep('window.__mickeyRig296=()=>','window.__puiRig297=()=>({status:puiRig297?\'active\':puiFailed297?\'fallback\':puiLoading297?\'loading\':\'pending\',visible:puiUsed297,triangles:puiRig297?144874:0,bones:puiRig297?.sk.bones.length||0,hoodUp:true});window.__mickeyRig296=()=>')
 html=html.replace('?v=2.9.6','?v=2.9.7').replace("safe.searchParams.set('v','2.9.6')","safe.searchParams.set('v','2.9.7')")
 return html

def build_v297(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v296.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');a=p.parent/'assets297';a.mkdir(exist_ok=True)
 with zipfile.ZipFile(Path(__file__).parent/'pui297-assets.zip') as z:
  for name in ('body.jpg','hood.jpg','hood.json'):(a/name).write_bytes(z.read(name))
 sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v296-core','mickey-v297-core'),encoding='utf-8');print('v2.9.7 Meshy Duo: full original geometry, black hood, independent Pui Pui skeleton and shared normal/roughness maps',flush=True)
