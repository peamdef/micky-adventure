from pathlib import Path
import math, random
from array import array
from mickey_v23 import png

# Periodic, independently seeded noise, sampled at the actual requested resolution.
# No regularly repeating sine/checkerboard bands. Same field at every resolution.
def maps2101(dst,kind,res):
    rng=random.Random({'grass':3101,'stone':3102,'wood':3103,'water':3104}[kind])
    specs={'grass':[(7,7,.48),(23,23,.30),(67,67,.16),(173,173,.06)],'stone':[(5,5,.55),(17,19,.29),(53,59,.12),(139,149,.04)],'wood':[(19,4,.53),(57,11,.29),(131,27,.13),(211,69,.05)],'water':[(5,7,.65),(13,17,.28),(31,29,.07)]}[kind]
    layers=[]
    for nx,ny,weight in specs:
        grid=[[rng.random()-.5 for _ in range(nx)] for _ in range(ny)]
        xs=[];ys=[]
        for i in range(res):
            for n,a in ((nx,xs),(ny,ys)):
                f=i*n/res;j=int(f);t=f-j;t=t*t*(3-2*t);a.append((j,(j+1)%n,t))
        layers.append((grid,xs,ys,weight))
    # Separable interpolation; retain all texels, no nearest-neighbour downsampling.
    def rows():
        for y in range(res):
            row=[0.0]*res
            for grid,xs,ys,w in layers:
                j,k,t=ys[y];a,b=grid[j],grid[k];line=[(v+(u-v)*t)*w for v,u in zip(a,b)]
                row=[v+line[i]+(line[k]-line[i])*f for v,(i,k,f) in zip(row,xs)]
            yield row
    field=[array('f',row) for row in rows()] if kind=='water' else None
    base,amp,tint={'grass':(236,36,(0,5,-5)),'stone':(239,32,(0,0,-1)),'wood':(236,44,(4,0,-4)),'water':(246,9,(0,1,1))}[kind]
    lut=[bytes(max(0,min(255,v+t)) for t in tint) for v in range(256)]
    png(dst/f'{kind}-{res}-color.png',res,(b''.join(lut[max(0,min(255,round(base+amp*h)))] for h in row) for row in (field if field is not None else rows())))
    # Only water receives a generated tangent-space normal map. Mixed-axis solid geometry
    # uses a soft albedo and geometric normals, avoiding discontinuities in tangent space.
    if kind=='water':
        def normals():
            strength=res*.006
            for y,r in enumerate(field):
                u,d=field[(y-1)%res],field[(y+1)%res];out=bytearray(res*3)
                for x in range(res):
                    dx=(r[(x+1)%res]-r[(x-1)%res])*strength;dy=(d[x]-u[x])*strength;inv=127/math.sqrt(1+dx*dx+dy*dy)
                    out[x*3:x*3+3]=bytes((round(128-dx*inv),round(128-dy*inv),round(128+inv)))
                yield out
        png(dst/f'{kind}-{res}-normal.png',res,normals())

JS=r'''
// Phase 11.1: stable texture sampling and coherent per-face projection on world geometry.
const renderCaps2101=engine.getCaps?.()||{},renderParams2101=new URLSearchParams(location.search);
const flat2101=renderParams2101.get('surface')==='flat',noShadow2101=renderParams2101.get('shadows')==='off';
const aniso2101=Math.max(1,Math.min(16,renderCaps2101.maxAnisotropy||1));
function filter2101(tx){if(tx){tx.anisotropicFilteringLevel=safe261?Math.min(4,aniso2101):aniso2101;}return tx;}
function samples2101(q){let wanted=q==='eco'||q==='auto'&&autoTier24>0?1:mobileGPU?2:q==='high'?4:2;return Math.max(1,Math.min(wanted,renderCaps2101.maxMSAASamples||1));}
// Original vertices are kept; duplicate only where a shared corner needs a second UV axis.
// Applies exclusively to procedural environment groups, never to the Meshy character buffers.
function project2101(p,n,c,uv,indices,kind){
 const axis=new Int8Array(p.length/3);axis.fill(-1);const extras=new Map(),ep=[],en=[],ec=[],eu=[],out=new Uint32Array(indices.length),scale=kind==='wood'?.36:kind==='water'?.16:kind==='grass'||kind==='foliage'?.31:.38;
 function coords(id,a){let k=id*3;return a===1?[p[k]*scale,p[k+2]*scale]:a===0?[p[k+2]*scale,p[k+1]*scale]:[p[k]*scale,p[k+1]*scale];}
 for(let i=0;i<indices.length;i+=3){let ids=[indices[i],indices[i+1],indices[i+2]],a=ids[0]*3,b=ids[1]*3,d=ids[2]*3,ux=p[b]-p[a],uy=p[b+1]-p[a+1],uz=p[b+2]-p[a+2],vx=p[d]-p[a],vy=p[d+1]-p[a+1],vz=p[d+2]-p[a+2],x=Math.abs(uy*vz-uz*vy),y=Math.abs(uz*vx-ux*vz),z=Math.abs(ux*vy-uy*vx),ax=y>=x&&y>=z?1:x>=z?0:2;
  for(let j=0;j<3;j++){let id=ids[j],q=id,st=coords(id,ax);if(axis[id]===-1){axis[id]=ax;uv.set(st,id*2);}else if(axis[id]!==ax){let key=id*3+ax;if(extras.has(key))q=extras.get(key);else{q=p.length/3+ep.length/3;extras.set(key,q);ep.push(p[id*3],p[id*3+1],p[id*3+2]);en.push(n[id*3],n[id*3+1],n[id*3+2]);ec.push(c[id*4],c[id*4+1],c[id*4+2],c[id*4+3]);eu.push(...st);}}out[i+j]=q;}
 }
 function join(a,b){if(!b.length)return a;let v=new Float32Array(a.length+b.length);v.set(a);v.set(b,a.length);return v;}
 return {p:join(p,ep),n:join(n,en),c:join(c,ec),uv:join(uv,eu),indices:out};
}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:120],html.count(a));html=html.replace(a,b,1)
 rep('ADVENTURE · v2.10 CURSED TOYS','ADVENTURE · v2.10.1 CINEMATIC SURFACES')
 # GPU caps must be defined after engine creation and before textures/pipeline.
 rep('let shadows=null;try{',JS+'\nlet shadows=null;try{')
 rep('shadows.bias=.0009;shadows.normalBias=.025;shadows.darkness=.32;', 'shadows.bias=.0018;shadows.normalBias=.045;shadows.darkness=.43;sunLight.shadowFrustumSize=54;sunLight.shadowMinZ=5;sunLight.shadowMaxZ=95;shadows.frustumEdgeFalloff=.12;')
 rep('pipeline.samples=1;pipeline.fxaaEnabled=true;', 'pipeline.samples=samples2101(\'auto\');pipeline.fxaaEnabled=true;')
 rep('pipeline.bloomThreshold=.86;pipeline.bloomWeight=.14;pipeline.bloomKernel=48;', 'pipeline.bloomThreshold=.91;pipeline.bloomWeight=.09;pipeline.bloomKernel=48;')
 rep('pipeline.imageProcessing.exposure=1.10;pipeline.imageProcessing.contrast=1.015;', 'pipeline.imageProcessing.exposure=1.06;pipeline.imageProcessing.contrast=1.0;')
 rep('tx.wrapU=tx.wrapV=B.Texture.WRAP_ADDRESSMODE;return tx;};let height=', 'tx.wrapU=tx.wrapV=B.Texture.WRAP_ADDRESSMODE;return filter2101(tx);};let height=')
 rep('m.environmentIntensity=.95;m.directIntensity=1;', 'm.environmentIntensity=.80;m.directIntensity=1;')
 rep('m.albedoTexture=x.albedo;m.bumpTexture=x.bump;', "m.albedoTexture=x.albedo;m.bumpTexture=kind==='water'&&!flat2101?x.bump:null;")
 # Replace streaming with one albedo per solid type + actual water normal; maintain stale-load handling.
 a=html.index('function pumpMaps24()');b=html.index('function updateWorldMaps(q)',a)
 html=html[:a]+r'''function pumpMaps24(){if(mapBusy24||!mapQueue24.length||document.hidden)return;let job=mapQueue24.shift();if(job.generation!==mapGeneration24){pumpMaps24();return;}mapBusy24=true;let {kind,res,generation}=job,m=matCache.get(kind),color,bump=null,needBump=kind==='water'&&!flat2101,remaining=needBump?2:1,failed=false,done=false;
 const finish=()=>{if(done)return;done=true;let stale=generation!==mapGeneration24;if(failed||stale){color?.dispose();bump?.dispose();if(!stale)failedMaps24++;}else{let old=upgradedMaps[kind];m.albedoTexture=color;m.bumpTexture=bump;if(kind==='grass'&&matCache.has('foliage')){matCache.get('foliage').albedoTexture=color;matCache.get('foliage').bumpTexture=null;}upgradedMaps[kind]={color,bump,res};if(old){old.color?.dispose();old.bump?.dispose();}readyMaps24++;}mapBusy24=false;};
 const success=()=>{if(--remaining===0)finish()},error=()=>{failed=true;if(--remaining===0)finish()};try{color=filter2101(new B.Texture('./assets2101/'+kind+'-'+res+'-color.png',scene,false,true,B.Texture.TRILINEAR_SAMPLINGMODE,success,error));if(needBump){bump=filter2101(new B.Texture('./assets2101/'+kind+'-'+res+'-normal.png',scene,false,true,B.Texture.TRILINEAR_SAMPLINGMODE,success,error));bump.gammaSpace=false;bump.level=1;}}catch(e){failed=true;finish();console.warn('Soft texture fallback',e);}}
'''+html[b:]
 rep('scene.environmentIntensity=.65;', 'scene.environmentIntensity=.48;')
 rep('sunLight.shadowEnabled=!low&&!!shadows;', 'sunLight.shadowEnabled=!noShadow2101&&!low&&!!shadows;')
 rep('if(pipeline){pipeline.bloomEnabled=', 'if(pipeline){pipeline.samples=samples2101(q);pipeline.bloomEnabled=')
 rep("shadows.filteringQuality=q==='high'?B.ShadowGenerator.QUALITY_HIGH:B.ShadowGenerator.QUALITY_LOW;", "shadows.filteringQuality=q==='eco'?B.ShadowGenerator.QUALITY_LOW:q==='high'&&!mobileGPU?B.ShadowGenerator.QUALITY_HIGH:B.ShadowGenerator.QUALITY_MEDIUM;")
 rep("sm.refreshRate=q==='high'?1:q==='auto'&&autoTier24===1?4:2;", "sm.refreshRate=q==='auto'&&autoTier24===1?2:1;")
 rep('d.positions=p;d.normals=n;d.colors=c;d.uvs=uv;d.indices=i instanceof Uint32Array?i:new Uint32Array(i);', "let geo=!safe261&&['grass','foliage','wood','stone','water'].includes(kind)?project2101(p,n,c,uv,i,kind):{p,n,c,uv,indices:i instanceof Uint32Array?i:new Uint32Array(i)};d.positions=geo.p;d.normals=geo.n;d.colors=geo.c;d.uvs=geo.uv;d.indices=geo.indices;")
 rep('Math.round(player.x/2)*2-23,44,Math.round(player.z/2)*2-17', 'Math.round(player.x*4)/4-23,44,Math.round(player.z*4)/4-17')
 # Preserve imported texture bytes. Use glTF material orientation and filtering; optional flat diagnostic.
 rep('tx.gammaSpace=!linear;tex.push(tx);', 'tx.gammaSpace=!linear;filter2101(tx);tex.push(tx);')
 rep('mat.bumpTexture.level=1;', "mat.bumpTexture.level=1;mat.invertNormalMapY=true;mat.environmentIntensity=.70;mat.specularIntensity=.55;if(!safe261){mat.bumpTexture.level=.40;mesh.receiveShadows=false;}if(flat2101)mat.bumpTexture=null;")
 # Pui shares the hero normal map; keep both materials matched, independent of pose.
 rep('bodyMat.bumpTexture=hero.material.bumpTexture;', 'bodyMat.bumpTexture=hero.material.bumpTexture;bodyMat.invertNormalMapY=hero.material.invertNormalMapY;bodyMat.environmentIntensity=.70;bodyMat.specularIntensity=.55;if(!safe261)body.receiveShadows=false;')
 rep("tex.push(tx);});}\n  bodyMat.albedoTexture", "filter2101(tx);tex.push(tx);});}\n  bodyMat.albedoTexture")
 rep('hood.material=hoodMat;', 'hood.material=hoodMat;hoodMat.environmentIntensity=.65;hoodMat.specularIntensity=.35;if(!safe261)hood.receiveShadows=false;')
 rep("graphics:{engine:'Babylon.js',backend,quality,safeMode:safe261,", "graphics:{engine:'Babylon.js',backend,quality,safeMode:safe261,cinematicSurfaces:true,anisotropic:aniso2101,msaa:pipeline?.samples||1,flatSurface:flat2101,shadowsEnabled:sunLight.shadowEnabled,")
 html=html.replace('?v=2.10','?v=2.10.1').replace("safe.searchParams.set('v','2.10')","safe.searchParams.set('v','2.10.1')")
 return html

def build_v2101(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v210.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');dst=p.parent/'assets2101';dst.mkdir(exist_ok=True)
 for kind in ('grass','stone','wood','water'):
  for res in (512,1024,2048):maps2101(dst,kind,res)
 sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v210-core','mickey-v2101-core'),encoding='utf-8');print('v2.10.1 cinematic surfaces: periodic organic texture maps, coherent UVs, filtered PBR and soft shadows',flush=True)
