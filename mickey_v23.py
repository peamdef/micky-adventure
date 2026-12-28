from pathlib import Path
import math, random, struct, zlib, wave, array, sys

# Original procedural, tileable materials. No runtime texture-generation burden for large maps.
def png(path,n,rows):
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    enc=zlib.compressobj(5); data=[]
    for r in rows: data.append(enc.compress(b'\0'+r))
    data.append(enc.flush())
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+chunk(b'IDAT',b''.join(data))+chunk(b'IEND',b''))

def make_maps(dst,kind):
    n=2048; rng=random.Random({'grass':21,'stone':42,'wood':63,'water':84}[kind]); tau=math.tau
    # Periodic multi-scale height field, with genuine per-texel microdetail.
    x1=[math.sin(tau*x/n*7) for x in range(n)]; x2=[math.sin(tau*x/n*31) for x in range(n)]; x3=[math.sin(tau*x/n*83) for x in range(n)]
    height=[]
    for y in range(n):
        a=math.sin(tau*y/n*5); b=math.cos(tau*y/n*19); c=math.sin(tau*y/n*67); rnd=rng.randbytes(n)
        if kind=='wood':
            row=bytes(max(0,min(255,int(128+38*math.sin(tau*x/n*22+1.7*a+.45*b)+15*x2[x]*c+(rnd[x]-128)*.12))) for x in range(n))
        elif kind=='water':
            row=bytes(max(0,min(255,int(128+36*math.sin(tau*x/n*9+2*a)+28*math.sin(tau*y/n*12+1.8*x1[x])+6*x2[x]*c))) for x in range(n))
        else:
            row=bytes(max(0,min(255,int(128+29*x1[x]*a+21*x2[x]*b+12*x3[x]*c+(rnd[x]-128)*(.27 if kind=='grass' else .17)))) for x in range(n))
        height.append(row)
    for res in (512,1024,2048):
        step=n//res
        def albedo():
            for y in range(0,n,step):
                r=height[y]; out=bytearray(res*3)
                for j,x in enumerate(range(0,n,step)):
                    h=r[x]-128; base=int(218+h*.55); q=j*3
                    if kind=='grass': out[q:q+3]=bytes((max(0,min(255,base-5)),max(0,min(255,base+8)),max(0,min(255,base-12))))
                    elif kind=='wood': out[q:q+3]=bytes((max(0,min(255,base+6)),max(0,min(255,base)),max(0,min(255,base-9))))
                    else:
                        v=max(0,min(255,base if kind=='stone' else 242));out[q:q+3]=bytes((v,v,v))
                yield out
        def normals():
            for y in range(0,n,step):
                r=height[y]; u=height[(y-step)%n]; d=height[(y+step)%n]; out=bytearray(res*3)
                for j,x in enumerate(range(0,n,step)):
                    strength=.015 if kind=='water' else .009
                    dx=(r[(x+step)%n]-r[(x-step)%n])*strength;dy=(d[x]-u[x])*strength; inv=127.0/math.sqrt(dx*dx+dy*dy+1); q=j*3
                    out[q:q+3]=bytes((int(128-dx*inv),int(128-dy*inv),int(128+inv)))
                yield out
        png(dst/f'{kind}-{res}-color.png',res,albedo());png(dst/f'{kind}-{res}-normal.png',res,normals())

def make_hdr(path):
    # Original equirectangular Radiance RGBE environment; values above 1 encode actual HDR.
    w,h=512,256; sun=(-.45,.80,-.31); length=math.sqrt(sum(v*v for v in sun));sun=tuple(v/length for v in sun)
    with path.open('wb') as f:
        f.write(f'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y {h} +X {w}\n'.encode())
        for j in range(h):
            theta=math.pi*(j+.5)/h;y=math.cos(theta);st=math.sin(theta); channels=[bytearray() for _ in range(4)]
            for i in range(w):
                phi=math.tau*(i+.5)/w; x=st*math.cos(phi);z=st*math.sin(phi);d=max(0,x*sun[0]+y*sun[1]+z*sun[2]);a=max(0,y);halo=d**32*2.5;disc=d**1800*22
                rgb=(.22+.35*a+halo+disc,.29+.54*a+halo*.75+disc*.8,.23+.86*a+halo*.45+disc*.48) if y>=0 else (.16,.20,.12)
                m,e=math.frexp(max(rgb));scale=m*256/max(rgb); rgbe=[min(255,int(v*scale)) for v in rgb]+[e+128]
                for k,v in enumerate(rgbe):channels[k].append(v)
            f.write(bytes((2,2,w>>8,w&255)))
            for c in channels:
                for k in range(0,w,128):f.write(bytes((min(128,w-k),))+c[k:k+128])

def quiet_music(src,dst):
    with wave.open(str(src),'rb') as r:
        params=r.getparams(); a=array.array('h',r.readframes(r.getnframes()))
    if sys.byteorder!='little':a.byteswap()
    a=array.array('h',(round(v*.48) for v in a))
    if sys.byteorder!='little':a.byteswap()
    with wave.open(str(dst),'wb') as w:w.setparams(params);w.writeframes(a.tobytes())

ENGINE=r'''
// Replace small procedural fallback maps asynchronously. Only one resolution stays resident per material.
const upgradedMaps={}, pendingMaps={};let materialResolution=0,hdrReady=false;
function updateWorldMaps(q){let res=q==='eco'?512:q==='high'?2048:mobileGPU?1024:2048;if(res===materialResolution)return;materialResolution=res;
 for(let kind of ['grass','foliage','stone','wood','water']){let m=matCache.get(kind);if(!m)continue;let file=kind==='foliage'?'grass':kind;if(kind==='foliage'){continue;}let token={};pendingMaps[kind]=token;let color,bump,ready=0,failed=false;
 const loaded=()=>{if(failed||++ready!==2)return;if(pendingMaps[kind]!==token){color.dispose();bump.dispose();return;}let old=upgradedMaps[kind];m.albedoTexture=color;m.bumpTexture=bump;if(kind==='grass'&&matCache.has('foliage')){matCache.get('foliage').albedoTexture=color;matCache.get('foliage').bumpTexture=bump;}upgradedMaps[kind]={color,bump};if(old){old.color.dispose();old.bump.dispose();}};
 const error=()=>{failed=true;console.warn('Material texture fallback',kind,res);};try{color=new B.Texture('./assets23/'+file+'-'+res+'-color.png',scene,false,true,B.Texture.TRILINEAR_SAMPLINGMODE,loaded,error);bump=new B.Texture('./assets23/'+file+'-'+res+'-normal.png',scene,false,true,B.Texture.TRILINEAR_SAMPLINGMODE,loaded,error);bump.gammaSpace=false;bump.level=kind==='water'?.48:.65;}catch(e){console.warn('Material fallback',e);}}
}
try{if(B.HDRCubeTexture){let env=new B.HDRCubeTexture('./assets23/forest-light.hdr',scene,128,false,true,false,true,()=>{hdrReady=true;scene.environmentTexture=env;scene.environmentIntensity=.65;},()=>console.warn('HDR fallback to directional lights'));}}catch(e){console.warn('HDR fallback',e);}
const mistPlanes=[];try{if(B.MeshBuilder.CreatePlane){let mt=new B.DynamicTexture('Lake mist gradient',{width:128,height:64},scene,false);let mc=mt.getContext(),g=mc.createRadialGradient(64,32,0,64,32,32);g.addColorStop(0,'rgba(255,255,255,.48)');g.addColorStop(1,'rgba(255,255,255,0)');mc.fillStyle=g;mc.fillRect(0,0,128,64);mt.update(false);mt.hasAlpha=true;let mm=new B.StandardMaterial('Low drifting mist',scene);mm.diffuseTexture=mt;mm.useAlphaFromDiffuseTexture=true;mm.disableLighting=true;mm.emissiveColor=new B.Color3(.70,.86,.89);mm.alpha=.28;mm.backFaceCulling=false;mm.disableDepthWrite=true;for(let i=0;i<8;i++){let p=B.MeshBuilder.CreatePlane('Mist '+i,{width:10,height:2.0},scene);p.billboardMode=B.Mesh.BILLBOARDMODE_ALL;p.material=mm;p.isPickable=false;p.renderingGroupId=0;mistPlanes.push(p);}}}catch(e){console.warn('Mist fallback',e);}
function atmosphere23(){for(let i=0;i<mistPlanes.length;i++){let m=mistPlanes[i];m.setEnabled(quality!=='eco'&&dist(player.x,player.z,32,32)<42);m.position.set(22+(i%4)*7+Math.sin(t*.13+i)*2,.7+.16*Math.sin(t*.25+i),19+Math.floor(i/4)*20+Math.cos(t*.09+i)*3);}let w=upgradedMaps.water?.bump;if(w){w.uOffset=t*.016;w.vOffset=Math.sin(t*.12)*.025;}}
'''

DETAIL=r'''
// Layer the existing forest without moving its collision geometry, pickups or NPCs.
const forestRand=(()=>{let s=81127;return()=>((s=(s*1664525+1013904223)>>>0)/4294967296)})();
function fern23(x,z,size){let y=ground(x,z);for(let j=0;j<6;j++){let a=j*TAU/6+forestRand()*.35,dx=Math.cos(a),dz=Math.sin(a);for(let k=0;k<4;k++){let f=(k+1)/4,px=x+dx*f*size,pz=z+dz*f*size,py=y+Math.sin(f*PI*.85)*size*.62;add(petal,px,py,pz,size*.16*(1-f*.55),.045,size*.31*(1-f*.4),['538e50','7eb25b','a1bc6a'][k%3],-a+PI/2,0,(f-.5)*.5);}}}
for(let i=0;i<70;i++){let x=-48+forestRand()*32,z=8+forestRand()*46;if(Math.abs(z-5)<3||blockers.some(b=>dist(x,z,b.x,b.z)<b.r+.3))continue;fern23(x,z,.45+forestRand()*.55);}
for(let i=0;i<100;i++){let z=-28+forestRand()*82,x=(forestRand()<.5?-1:1)*(3.5+forestRand()*2.5);if(Math.abs(z-5)<3||z<0||blockers.some(b=>dist(x,z,b.x,b.z)<b.r+.4))continue;let y=ground(x,z);add(petal,x,y+.08,z,.28,.10,.23,'81937b',forestRand()*TAU);add(petal,x+.08,y+.15,z,.19,.045,.16,'789e58');if(i%4===0)fern23(x+.35,z,.45);}
// Distant layers of woodland silhouettes and mossy stones outside the walkable map.
for(let i=0;i<30;i++){let x=(i%2?-1:1)*(55+forestRand()*5),z=-31+forestRand()*116,y=ground(x,z),h=4+forestRand()*4;add(cyl,x,y,z,.29,h*.7,.29,'785e47');for(let j=0;j<3;j++)add(sph,x+(forestRand()-.5)*1.2,y+h*(.59+j*.13),z+(forestRand()-.5)*1.2,1.25+h*.13,h*.22,1.25+h*.10,['4c7956','658f59','85a86c'][j]);}
for(let i=0;i<45;i++){let x=18+forestRand()*30,z=14+forestRand()*36;if(Math.abs(x-32)<3)continue;add(petal,x,.105,z,.38,.025,.29,'82ad60');if(i%3===0){for(let j=0;j<6;j++){let a=j*TAU/6;add(petal,x+Math.cos(a)*.13,.19,z+Math.sin(a)*.13,.11,.055,.11,'f1bdd3',a);}add(petal,x,.22,z,.07,.05,.07,'f5cf76');}}
'''

def patch(html):
    def rep(a,b):
        nonlocal html
        if html.count(a)!=1:raise ValueError((a[:100],html.count(a)))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.1 CHARACTER REMASTER','ADVENTURE · v2.3 FOREST & AUDIO')
    rep('src="../mickey-theme-v131.wav"','src="./assets23/theme-soft.wav"')
    rep('?v=2.1&amp;character=classic','?v=2.3&amp;character=classic')
    rep('?v=2.1&backend=webgl','?v=2.3&backend=webgl')
    rep('>กลับเกม v1.6</a>','>กลับเกม v1.6</a><a class="legacy-link" href="./v21.html">กลับ v2.1</a>')
    rep('scene.fogDensity=.010;scene.fogColor=new B.Color3(.57,.73,.80)','scene.fogDensity=.014;scene.fogColor=new B.Color3(.61,.76,.78)')
    rep('sunLight.intensity=3.1','sunLight.intensity=2.55')
    rep('pipeline.bloomWeight=.18','pipeline.bloomWeight=.23')
    rep('m.environmentIntensity=.75','m.environmentIntensity=.95')
    rep('m.metallic=.10;m.specularIntensity=1.2','m.metallic=.10;m.roughness=.14;m.specularIntensity=1.35')
    rep("const staticWorld=splitMesh(worldV,worldI,true,\"Enchanted world\"),staticShadows=null;",DETAIL+'\nconst staticWorld=splitMesh(worldV,worldI,true,"Enchanted world"),staticShadows=null;')
    rep("let qualityApplied='';",ENGINE+"\nlet qualityApplied='';")
    rep("qualityApplied=q;sunLight.shadowEnabled", "qualityApplied=q;updateWorldMaps(q);sunLight.shadowEnabled")
    rep('}minimap();if(texCache.water)texCache.water.bump.uOffset=t*.018;frameEnd()}', '}minimap();if(texCache.water)texCache.water.bump.uOffset=t*.018;atmosphere23();frameEnd()}')
    rep('graphics:{engine:\'Babylon.js\',backend,quality,','graphics:{engine:\'Babylon.js\',backend,quality,materialResolution,hdrReady,')
    rep('for(let j=0;j<7;j++){let a=j*TAU/7,rr=.18+h.age*3.5;', 'for(let j=0;j<12;j++){let a=j*TAU/12,rr=.18+h.age*4.2;')
    # Preserve iOS native audio unlock; reduce volume in WAV itself and compress layered effects.
    rep('fxGain.gain.value=.85;ambGain=ac.createGain();ambGain.gain.value=.45;', 'fxGain.gain.value=1.15;ambGain=ac.createGain();ambGain.gain.value=.65;')
    rep('masterGain.connect(ac.destination);','if(ac.createDynamicsCompressor){let limiter=ac.createDynamicsCompressor();limiter.threshold.value=-9;limiter.knee.value=10;limiter.ratio.value=6;limiter.attack.value=.004;limiter.release.value=.14;masterGain.connect(limiter);limiter.connect(ac.destination);}else masterGain.connect(ac.destination);')
    rep("function pickupSfx(){tone(700,.08,'triangle',.06,0,1.34,'fx');tone(1040,.12,'sine',.04,.05,1.12,'fx')}","function pickupSfx(){tone(784,.16,'triangle',.15,0,1.004,'fx');tone(1174.7,.22,'sine',.13,.055,1.002,'fx');tone(1568,.25,'sine',.075,.11,1.001,'fx')}")
    rep("function hitSfx(){tone(170,.08,'square',.055,0,.86,'fx');noise(.05,.015,720,0,'fx')}","function hitSfx(){tone(94,.15,'sine',.25,0,.58,'fx');noise(.12,.16,1400,0,'fx');tone(240,.065,'triangle',.10,.012,.66,'fx')}")
    rep("function hurtSfx(){tone(120,.12,'sawtooth',.06,0,.78,'fx');noise(.08,.02,500,0,'fx')}","function hurtSfx(){tone(145,.18,'triangle',.19,0,.55,'fx');noise(.14,.095,750,0,'fx');tone(290,.10,'sine',.09,.03,.7,'fx')}")
    rep("function footstepSfx(run=false){tone(run?170:135,run?.04:.05,'triangle',run?.075:.055,0,1.06,'fx');noise(.03,run?.035:.025,800,0,'fx')}","function footstepSfx(run=false){let board=player.x>30.2&&player.x<33.8&&player.z>13&&player.z<51,path=Math.abs(player.x)<2.8||Math.abs(player.z-5)<2.4;let f=board?180:path?110:78;let v=run?.14:.10;tone(f*(.90+Math.random()*.2),.08,'sine',v,0,.72,'fx');noise(.085,run?.11:.075,board?850:path?1700:2600,0,'fx');if(board)tone(360,.045,'triangle',.05,.008,.8,'fx')}")
    rep("tone(145,.09,'triangle',.05,0,.92,'fx');noise(.02,.009,1300,0,'fx');", "noise(.13,.13,2800,0,'fx');tone(190,.12,'triangle',.12,0,.55,'fx');")
    rep("if(wasGrounded===false&&grounded)noise(.04,.01,900,0,'fx');", "if(wasGrounded===false&&grounded){noise(.13,.11,1300,0,'fx');tone(92,.12,'sine',.16,0,.6,'fx');}")
    rep("player.vy=6.4;tone(230,.09,'triangle',.06,0,1.1,'fx')", "player.vy=6.4;tone(190,.14,'triangle',.13,0,1.5,'fx');noise(.055,.06,1500,0,'fx')")
    rep("tone(520+Math.random()*140,.9,'sine',.008,0,1.0,'amb');if(Math.random()>.45)tone(780+Math.random()*120,.6,'triangle',.006,.12,1.0,'amb')", "let f=780+Math.random()*420;tone(f,.16,'sine',.045,0,1.38,'amb');tone(f*1.2,.19,'sine',.034,.18,.84,'amb');if(Math.random()>.45)tone(f*1.5,.14,'sine',.025,.38,.83,'amb')")
    rep("if(e.hp<=0){defeated++;", "if(e.hp<=0){tone(440,.16,'triangle',.10,0,1.5,'fx');tone(660,.23,'sine',.08,.12,1.2,'fx');defeated++;")
    return html

def build_v23(out):
    out=Path(out); v2=out/'v2';p=v2/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(v2/'v21.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8')
    dst=v2/'assets23';dst.mkdir(exist_ok=True)
    for kind in ('grass','stone','wood','water'):make_maps(dst,kind)
    make_hdr(dst/'forest-light.hdr');quiet_music(out/'mickey-theme-v131.wav',dst/'theme-soft.wav')
    print('v2.3 forest, 2K maps, HDR environment and audio mix ready; v2.1 retained',flush=True)
