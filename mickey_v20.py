from pathlib import Path
import urllib.request, shutil

# Retain the entire existing game loop, quest logic, controls, saves and audio.
# Replace the rendering backend with Babylon.js meshes, PBR materials and lights.
ENGINE = r'''async function loadEngine(url){return new Promise((resolve,reject)=>{let s=document.createElement('script');s.src=url;s.onload=()=>window.BABYLON?resolve(window.BABYLON):reject(Error('Engine missing'));s.onerror=reject;document.head.appendChild(s);});}
const B=window.BABYLON||await loadEngine('./babylon.js').catch(()=>loadEngine('https://cdn.jsdelivr.net/npm/babylonjs@8.0.0/babylon.js'));
const $=id=>document.getElementById(id),mobileGPU=matchMedia('(pointer:coarse)').matches;let canvas=$('game');
let engine,backend='WebGL2';$('loadDetail').textContent='กำลังเปิด Babylon.js 3D Engine';
// Attempt WebGPU first; if initialization fails, fall back to WebGL.
if(new URLSearchParams(location.search).get('backend')!=='webgl'&&navigator.gpu&&B.WebGPUEngine){try{if(await B.WebGPUEngine.IsSupportedAsync){engine=new B.WebGPUEngine(canvas,{antialias:true,adaptToDeviceRatio:false});await engine.initAsync();backend='WebGPU';}}catch(e){console.warn('WebGPU unavailable',e);try{engine?.dispose()}catch(_){}engine=null;const replacement=canvas.cloneNode(false);canvas.replaceWith(replacement);canvas=replacement;}}
if(!engine){engine=new B.Engine(canvas,true,{preserveDrawingBuffer:false,stencil:true,premultipliedAlpha:false,powerPreference:'high-performance',disableWebGL2Support:false},false);if(engine.webGLVersion<2)throw Error('ต้องใช้ WebGL 2');}
const scene=new B.Scene(engine);scene.useRightHandedSystem=true;scene.clearColor=new B.Color4(.57,.74,.86,1);scene.ambientColor=new B.Color3(.18,.22,.27);scene.fogMode=B.Scene.FOGMODE_EXP2;scene.fogDensity=.010;scene.fogColor=new B.Color3(.57,.73,.80);scene.skipPointerMovePicking=true;
const camera=new B.FreeCamera('Adventure camera',new B.Vector3(0,5,-26),scene);camera.minZ=.10;camera.maxZ=220;camera.fov=Math.PI/3;camera.setTarget(new B.Vector3(0,1.45,-19));scene.activeCamera=camera;
const sunLight=new B.DirectionalLight('Warm afternoon sunlight',new B.Vector3(.45,-.8,.31),scene);sunLight.position=new B.Vector3(-18,38,-12);sunLight.intensity=3.1;sunLight.diffuse=new B.Color3(1,.88,.69);sunLight.autoUpdateExtends=false;sunLight.shadowMinZ=1;sunLight.shadowMaxZ=105;sunLight.orthoLeft=-24;sunLight.orthoRight=24;sunLight.orthoTop=24;sunLight.orthoBottom=-24;
const hemi=new B.HemisphericLight('Blue sky and ground bounce',new B.Vector3(0,1,0),scene);hemi.intensity=.95;hemi.diffuse=new B.Color3(.79,.89,1);hemi.groundColor=new B.Color3(.34,.45,.29);hemi.specular=new B.Color3(.16,.19,.23);
const fill=new B.DirectionalLight('Soft rim fill',new B.Vector3(-.6,-.35,-.45),scene);fill.intensity=.38;fill.diffuse=new B.Color3(.59,.78,1);fill.specular=new B.Color3(.20,.26,.34);
let shadows;try{shadows=new B.ShadowGenerator(mobileGPU?1024:2048,sunLight);shadows.usePercentageCloserFiltering=true;shadows.filteringQuality=B.ShadowGenerator.QUALITY_MEDIUM;shadows.bias=.0008;shadows.normalBias=.035;shadows.darkness=.16;}catch(e){console.warn('shadow fallback',e);shadows=null;}
let pipeline;try{pipeline=new B.DefaultRenderingPipeline('Fantasy film',true,scene,[camera],true);pipeline.samples=1;pipeline.fxaaEnabled=true;pipeline.bloomEnabled=true;pipeline.bloomThreshold=.78;pipeline.bloomWeight=.18;pipeline.bloomKernel=32;pipeline.bloomScale=.5;pipeline.imageProcessingEnabled=true;pipeline.imageProcessing.toneMappingEnabled=true;pipeline.imageProcessing.toneMappingType=B.ImageProcessingConfiguration.TONEMAPPING_ACES;pipeline.imageProcessing.exposure=1.05;pipeline.imageProcessing.contrast=1.07;}catch(e){console.warn('post processing fallback',e);pipeline=null;}
// Build texture maps locally; no asset server needed for materials.
const matCache=new Map();let serial=0;const texCache={};
function texMaps(kind){if(texCache[kind])return texCache[kind];const n=256;let seed=986731+kind.length*715;const r=()=>((seed=(seed*1664525+1013904223)>>>0)/4294967296);const layers=[4,8,16,32,64].map(s=>({s,v:Array.from({length:s*s},r)}));const noise=(x,y,l)=>{let u=x*l.s/n,v=y*l.s/n,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;a=a*a*(3-2*a);b=b*b*(3-2*b);let get=(i,j)=>l.v[((j%l.s+l.s)%l.s)*l.s+(i%l.s+l.s)%l.s];return (get(i,j)*(1-a)+get(i+1,j)*a)*(1-b)+(get(i,j+1)*(1-a)+get(i+1,j+1)*a)*b;};let heights=new Float32Array(n*n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){let a=noise(x,y,layers[0]),b=noise(x,y,layers[1]),c=noise(x,y,layers[2]),d=noise(x,y,layers[3]),e=noise(x,y,layers[4]);let h=.46*a+.22*b+.16*c+.10*d+.06*e;if(kind==='wood')h=.50+.20*Math.sin(2*Math.PI*(x/n*13+1.5*a))+.10*c+.07*e;if(kind==='stone')h=.53*a+.27*b+.13*d+.07*e;if(kind==='cloth')h=.5+.12*Math.sin(x*Math.PI/2)*Math.cos(y*Math.PI/2)+.16*(e-.5);if(kind==='fur')h=.5+.20*(d-.5)+.16*(e-.5)+.10*Math.sin(x*2.5+2*b);if(kind==='water')h=.5+.13*Math.sin(x/n*8*Math.PI+Math.sin(y/n*6*Math.PI))+.13*Math.sin(y/n*10*Math.PI+x/n*6*Math.PI);heights[y*n+x]=h;}
const make=(label,fn)=>{let tx=new B.DynamicTexture(label,{width:n,height:n},scene,true,B.Texture.TRILINEAR_SAMPLINGMODE);let ctx=tx.getContext(),img=ctx.createImageData(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const c=fn(x,y);let k=(y*n+x)*4;img.data[k]=c[0];img.data[k+1]=c[1];img.data[k+2]=c[2];img.data[k+3]=255;}ctx.putImageData(img,0,0);tx.update(false);tx.wrapU=tx.wrapV=B.Texture.WRAP_ADDRESSMODE;return tx;};let height=(x,y)=>heights[((y+n)%n)*n+(x+n)%n];let albedo=make(kind+' albedo',(x,y)=>{let h=height(x,y),g=kind==='water'?242:Math.max(100,Math.min(255,220+(h-.5)*100));return[g,g,g]});let bump=make(kind+' normal',(x,y)=>{let strength=kind==='cloth'||kind==='fur'?1.1:2.5,dx=(height(x+1,y)-height(x-1,y))*strength,dy=(height(x,y+1)-height(x,y-1))*strength,len=Math.hypot(dx,dy,1);return[127.5-dx/len*127.5,127.5-dy/len*127.5,127.5+127.5/len]});bump.gammaSpace=false;bump.level=kind==='water'?.65:kind==='fur'?.44:.68;return texCache[kind]={albedo,bump};}
function material(kind){if(matCache.has(kind))return matCache.get(kind);let m=new B.PBRMaterial('PBR '+kind,scene);m.albedoColor=new B.Color3(1,1,1);m.metallic=kind==='gold'?.65:0;m.roughness=({wood:.83,stone:.85,grass:.92,foliage:.87,fur:.93,cloth:.89,water:.2,gold:.32,eye:.19,crystal:.22})[kind]??.75;m.backFaceCulling=false;m.twoSidedLighting=true;m.environmentIntensity=.75;m.directIntensity=1;m.specularIntensity=kind==='fur'||kind==='cloth'?.22:.55;if(['grass','wood','stone','foliage','fur','cloth','water'].includes(kind)){let x=texMaps(kind);m.albedoTexture=x.albedo;m.bumpTexture=x.bump;}if(kind==='water'){m.albedoColor=new B.Color3(.55,.88,.91);m.metallic=.10;m.specularIntensity=1.2;}if(kind==='crystal'){m.emissiveColor=new B.Color3(.03,.45,.52);m.emissiveIntensity=.65;}if(kind==='gold')m.emissiveColor=new B.Color3(.19,.095,.008);if(kind==='spark'){m.emissiveColor=new B.Color3(.95,.61,.18);m.emissiveIntensity=1.1;}matCache.set(kind,m);return m;}
// Lightweight procedural sky, with the PBR-lit world beneath.
const sky=B.MeshBuilder.CreateSphere('Sky dome',{diameter:320,segments:24},scene);sky.infiniteDistance=true;sky.isPickable=false;const skyMat=new B.StandardMaterial('Sky gradient',scene);skyMat.backFaceCulling=false;skyMat.disableLighting=true;skyMat.fogEnabled=false;skyMat.diffuseColor=B.Color3.Black();skyMat.emissiveColor=B.Color3.White();skyMat.disableDepthWrite=true;let skytex=new B.DynamicTexture('Sky atmosphere',{width:4,height:256},scene,false);let ctx=skytex.getContext(),g=ctx.createLinearGradient(0,0,0,256);g.addColorStop(0,'#367cb7');g.addColorStop(.44,'#79b8dc');g.addColorStop(.62,'#c7e2e3');g.addColorStop(.82,'#d5d9bd');g.addColorStop(1,'#b4c9c8');ctx.fillStyle=g;ctx.fillRect(0,0,4,256);skytex.update(false);skyMat.emissiveTexture=skytex;sky.material=skyMat;sky.renderingGroupId=0;
let qualityApplied='';function applyQuality(q){if(qualityApplied===q)return;qualityApplied=q;sunLight.shadowEnabled=q!=='eco'&&!!shadows;if(pipeline){pipeline.bloomEnabled=q!=='eco';pipeline.fxaaEnabled=true;}if(shadows){shadows.filteringQuality=q==='high'?B.ShadowGenerator.QUALITY_HIGH:B.ShadowGenerator.QUALITY_LOW;}}
'''
MESH = r'''const sources=[];let drawingFrame=0;
function makeGroup(v,i,kind,name){const count=v.length/9,p=new Float32Array(count*3),n=new Float32Array(count*3),c=new Float32Array(count*4),uv=new Float32Array(count*2);for(let j=0;j<count;j++){let k=j*9,o=j*3,x=v[k],y=v[k+1],z=v[k+2],nx=v[k+3],ny=v[k+4],nz=v[k+5];p.set([x,y,z],o);n.set([nx,ny,nz],o);c.set([Math.pow(Math.max(0,v[k+6]),1.65),Math.pow(Math.max(0,v[k+7]),1.65),Math.pow(Math.max(0,v[k+8]),1.65),1],j*4);let scale=kind==='cloth'||kind==='fur'?4:kind==='water'?.18:.55;if(Math.abs(ny)>.55)uv.set([x*scale,z*scale],j*2);else if(Math.abs(nx)>Math.abs(nz))uv.set([z*scale,y*scale],j*2);else uv.set([x*scale,y*scale],j*2);}
let mesh=new B.Mesh(name+' '+serial++,scene);let d=new B.VertexData();d.positions=p;d.normals=n;d.colors=c;d.uvs=uv;d.indices=i instanceof Uint32Array?i:new Uint32Array(i);d.applyToMesh(mesh,false);mesh.material=material(kind);mesh.isPickable=false;mesh.receiveShadows=kind!=='water';mesh.hasVertexAlpha=false;mesh.setEnabled(false);return {mesh,kind,pool:[],used:0};}
function classify(v,k,world){let r=v[k+6],g=v[k+7],b=v[k+8],x=v[k],y=v[k+1],z=v[k+2],ny=v[k+4];if(!world){if(Math.max(r,g,b)<.27)return 'eye';if(Math.abs(r-b)<.09&&Math.abs(r-g)<.09)return 'cloth';return 'fur';}if(x>17&&x<49&&z>13&&z<51&&y<.095&&b>r*1.18&&g>r*1.12)return 'water';if(g>r*1.08&&g>b*1.08)return y<.23&&ny>.4?'grass':'foliage';if(r>b*1.22&&r>g*1.08)return 'wood';return 'stone';}
function splitMesh(v,i,world,name){const groups=new Map();for(let j=0;j<i.length;j+=3){let a=i[j],b=i[j+1],c=i[j+2],k=a*9,kind=classify(v,k,world);let g=groups.get(kind);if(!g){g={v:[],i:[],map:new Map()};groups.set(kind,g);}for(let a of [i[j],i[j+1],i[j+2]]){let b=g.map.get(a);if(b===undefined){b=g.v.length/9;g.map.set(a,b);let k=a*9;for(let q=0;q<9;q++)g.v.push(v[k+q]);}g.i.push(b);}}let result={groups:[]};for(let [kind,g] of groups)result.groups.push(makeGroup(g.v,g.i,kind,name));sources.push(result);return result;}
function mesh(v,i){let source={groups:[makeGroup(v,i,'stone','Prop')]};sources.push(source);return source;}
function draw(m,mat=I(),glow=0,effect=0){if(effect===1||effect===2)return;for(let g of m.groups){let k=g.used++;let node=g.pool[k];if(!node){node=g.mesh.clone(g.mesh.name+' '+k,null,true);node.isPickable=false;node.setEnabled(true);node.receiveShadows=g.kind!=='water';if(shadows&&g.kind!=='water'&&g.kind!=='spark'&&g.kind!=='crystal')shadows.addShadowCaster(node,false);g.pool.push(node);}node.setEnabled(true);node.freezeWorldMatrix(B.Matrix.FromArray(mat));}}
function frameBegin(){for(let s of sources)for(let g of s.groups)g.used=0;}
function frameEnd(){for(let s of sources)for(let g of s.groups)for(let i=g.used;i<g.pool.length;i++)g.pool[i].setEnabled(false);scene.render();}
'''

def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:80],html.count(a))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v1.6','ADVENTURE · v2.0.1 BETA')
    rep('src="./mickey-theme-v131.wav"','src="../mickey-theme-v131.wav"')
    rep('<button class="primary" id="start">','<div class="foot" id="engineLabel">Babylon.js · WebGPU / WebGL 2</div><button class="primary" id="start">')
    rep('<script>(()=>{\'use strict\';try{','<script>(async()=>{\'use strict\';try{')
    a=html.index('const $=id=>document.getElementById(id),canvas=');b=html.index('const TAU=',a);html=html[:a]+ENGINE+'\n'+html[b:]
    a=html.index('function shader(type,src)');b=html.index('function decode(s,Type)',a);html=html[:a]+MESH+'\n'+html[b:]
    rep('dog[k]=mesh(decode(v,Float32Array),decode(i,Uint32Array))','dog[k]=splitMesh(decode(v,Float32Array),decode(i,Uint32Array),false,"Mickey "+k)')
    rep('const staticWorld=mesh(worldV,worldI),staticShadows=mesh(shadowV,shadowI);','const staticWorld=splitMesh(worldV,worldI,true,"Enchanted world"),staticShadows=null;')
    # No old GL or shadow pass is used; remove now-obsolete setup.
    a=html.index('function shadowPass(floor)');b=html.index('function magicFX()',a);html=html[:a]+html[b:]
    a=html.index('// Original tileable procedural material map');b=html.index('let eye=[0,5,-26]',a);html=html[:a]+html[b:]
    rep('const ringMesh=simple(ringGeo,\'edb448\'),ringCenter=simple(torus(.37,.065),\'fff2b4\'),crystalMesh=simple(diamond,\'79e8ee\')','const ringMesh=simple(ringGeo,\'edb448\'),ringCenter=simple(torus(.37,.065),\'fff2b4\'),crystalMesh=simple(diamond,\'79e8ee\')')
    # Assign specialized PBR materials to important gameplay objects.
    rep('function render(dt){','function render(dt){frameBegin();applyQuality(quality);')
    a=html.index('let w=Math.max(1,Math.round(canvas.clientWidth*dpr))');b=html.index('let menu=mode===',a);html=html[:a]+'''let w=Math.max(1,Math.round(canvas.clientWidth*dpr)),h=Math.max(1,Math.round(canvas.clientHeight*dpr));if(engine.getRenderWidth()!==w||engine.getRenderHeight()!==h){engine.setSize(w,h);}'''+html[b:]
    a=html.index('let vp=mul(perspective(PI/3,w/h,.1,190),look(eye,at));');b=html.index('for(let j=0;j<6;j++){let x=-68',a)
    html=html[:a]+'''camera.position.set(...eye);camera.setTarget(new B.Vector3(...at));sunLight.position.set(player.x-23,44,player.z-17);let bob=Math.abs(Math.cos(phase))*step*.075;let base=mul(T(player.x,player.y+bob,player.z),mul(RY(player.yaw),RZ(Math.sin(phase)*step*.035)));'''+html[b:]
    rep('let floor=floorAt(player.x,player.z);if(!real)shadowPass(floor);','let floor=floorAt(player.x,player.z);')
    rep('}minimap()}\nfunction frame(ms)', '}minimap();if(texCache.water)texCache.water.bump.uOffset=t*.018;frameEnd()}\nfunction frame(ms)')
    rep('render(0);$(\'loading\').classList.add(\'hide\');requestAnimationFrame(frame);','for(const [src,kind] of [[ringMesh,"gold"],[ringCenter,"gold"],[crystalMesh,"crystal"],[beamMesh,"crystal"],[sparkMesh,"spark"],[hitMesh,"spark"]])for(const g of src.groups){g.mesh.material=material(kind);g.kind=kind;}$(\'engineLabel\').textContent="Babylon.js · "+backend;render(0);$(\'loading\').classList.add(\'hide\');requestAnimationFrame(frame);')
    rep("graphics:{quality,shadowMapping:shadowReady&&quality!=='eco',dpr:canvas.width/Math.max(1,canvas.clientWidth)},webgl:!!gl,webglVersion:webgl2?2:1", "graphics:{engine:'Babylon.js',backend,quality,shadowMapping:!!shadows&&quality!=='eco',dpr:canvas.width/Math.max(1,canvas.clientWidth),meshes:scene.meshes.length},webgl:backend==='WebGL2',webglVersion:backend==='WebGL2'?2:0")
    rep('render(dt);requestAnimationFrame(frame)}', 'render(dt)}')
    rep("render(0);$('loading').classList.add('hide');requestAnimationFrame(frame);", "let firstFrame=true;engine.runRenderLoop(()=>{try{frame(performance.now());if(firstFrame){firstFrame=false;$('loading').classList.add('hide')}}catch(e){engine.stopRenderLoop();window.mickeyFail(e.message||String(e));const link=document.createElement('a');link.href='?v=2.0.1&backend=webgl';link.textContent='ลองเปิดด้วย WebGL 2';link.style.cssText='display:block;color:#ffe3a1;padding:20px';$('error').appendChild(link)}});")
    # Add a visible rollback link (same localStorage origin and saves).
    rep('</style></head>','\n#engineLabel{color:#b7eed0;margin:8px 0}.legacy-link{display:block;margin:10px auto;color:#e0dcc4;font-size:12px}\n</style></head>')
    rep('<div class="foot">เล่นได้ทั้งคอมและมือถือ', '<a class="legacy-link" href="../">กลับเกม v1.6</a><div class="foot">เล่นได้ทั้งคอมและมือถือ')
    rep("}catch(e){window.mickeyFail(e.message||String(e));}", "}catch(e){window.mickeyFail(e.message||String(e));const link=document.createElement('a');link.href='../';link.textContent='กลับไปเล่น v1.6';link.style.cssText='display:block;color:#ffe3a1;padding:20px';document.getElementById('error').appendChild(link);}")
    return html

def build_v20(out):
    out=Path(out);v2=out/'v2';v2.mkdir(exist_ok=True);p=out/'index.html';(v2/'index.html').write_text(patch(p.read_text(encoding='utf-8')),encoding='utf-8')
    # Pin dependency, self-host it when Render can fetch it. The HTML has a CDN fallback.
    try:
        u='https://cdn.jsdelivr.net/npm/babylonjs@8.0.0/babylon.js'
        with urllib.request.urlopen(u,timeout=20) as r: data=r.read(20_000_000)
        if len(data)<500_000:raise ValueError('unexpected engine file')
        (v2/'babylon.js').write_bytes(data)
        print('Babylon.js 8.0.0 hosted locally',len(data))
    except Exception as e: print('Babylon.js CDN fallback:',str(e))
    print('Mickey Adventure v2.0 beta built at /v2/; legacy root preserved')
