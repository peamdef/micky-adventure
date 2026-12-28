from pathlib import Path
import re

PERF=r'''
// Phase 5: raw frame time (not the simulation clamp), hysteresis and real loading stages.
let fps24=0,frameMs24=0,perfSamples=0,perfElapsed=0,slow24=0,fast24=0,autoTier24=0,loadStage24=0,shownChunks24=0,shownDetail24=0,shadowCasters24=0,mapClock24=1,shadowClock24=1;
function stage24(value,msg){loadStage24=value;$('loadDetail').textContent=msg;$('loadBar24').style.width=value+'%';$('loadPercent24').textContent=value+'%';}
function sample24(raw){if(raw<=0||raw>500||document.hidden)return;perfSamples++;perfElapsed+=raw;if(perfElapsed<1000)return;fps24=Math.round(perfSamples*1000/perfElapsed);frameMs24=Math.round(perfElapsed/perfSamples*10)/10;perfSamples=0;perfElapsed=0;
 if(quality==='auto'&&mode==='play'){if(fps24<28){slow24++;fast24=0;}else if(fps24>43){fast24++;slow24=0;}else{slow24=fast24=0;}if(slow24>=3&&autoTier24<2){autoTier24++;slow24=0;}if(fast24>=6&&autoTier24>0){autoTier24--;fast24=0;}}
 const el=$('fps24');el.textContent=fps24+' FPS · '+frameMs24+' ms';el.title=backend+' | '+quality.toUpperCase()+' | '+materialResolution+'px | auto tier '+autoTier24;el.style.color=fps24>=45?'#b7efce':fps24>=28?'#ffe4a3':'#ffb2a5';}
function detailRange24(){return quality==='high'?62:quality==='eco'?20:autoTier24===2?22:autoTier24===1?32:44;}
function requestedRes24(q){return q==='eco'||(q==='auto'&&autoTier24===2)?512:q==='high'?2048:q==='auto'&&autoTier24===1?512:mobileGPU?1024:2048;}
'''

CHUNKS=r'''
// Partition static geometry spatially. Each triangle appears exactly once; use actual mesh bounds.
function chunkWorld24(v,i,detail){const cells=new Map(),size=24;for(let j=0;j<i.length;j+=3){let a=i[j],b=i[j+1],c=i[j+2],k=a*9,kind=classify(v,k,true),cx=Math.floor((v[a*9]+v[b*9]+v[c*9])/3/size),cz=Math.floor((v[a*9+2]+v[b*9+2]+v[c*9+2])/3/size),key=cx+','+cz+','+kind;let g=cells.get(key);if(!g){g={v:[],i:[],map:new Map(),kind,cx,cz,minX:Infinity,maxX:-Infinity,minZ:Infinity,maxZ:-Infinity};cells.set(key,g);}for(let id of [a,b,c]){let q=g.map.get(id);if(q===undefined){q=g.v.length/9;g.map.set(id,q);let k=id*9;for(let n=0;n<9;n++)g.v.push(v[k+n]);g.minX=Math.min(g.minX,v[k]);g.maxX=Math.max(g.maxX,v[k]);g.minZ=Math.min(g.minZ,v[k+2]);g.maxZ=Math.max(g.maxZ,v[k+2]);}g.i.push(q);}}
 let result=[];for(let g of cells.values()){let mesh=makeGroup(g.v,g.i,g.kind,'World '+(detail?'detail':'base')+' '+g.cx+','+g.cz).mesh;mesh.freezeWorldMatrix(B.Matrix.FromArray(I()));mesh.setEnabled(!detail);if(mesh.cullingStrategy!==undefined&&B.AbstractMesh)mesh.cullingStrategy=B.AbstractMesh.CULLINGSTRATEGY_BOUNDINGSPHERE_ONLY;result.push({mesh,detail,kind:g.kind,minX:g.minX,maxX:g.maxX,minZ:g.minZ,maxZ:g.maxZ,enabled:!detail,casts:false,triangles:g.i.length/3});g.map.clear();g.v.length=0;g.i.length=0;}return result;}
function chunkDistance24(c,x,z){return Math.hypot(Math.max(c.minX-x,0,x-c.maxX),Math.max(c.minZ-z,0,z-c.maxZ));}
function updateChunks24(dt){shadowClock24+=dt;if(shadowClock24<.20)return;shadowClock24=0;shownChunks24=0;shownDetail24=0;shadowCasters24=0;let limit=detailRange24(),shadowLimit=quality==='high'?50:autoTier24===1?30:38;for(let c of worldChunks24){let d=chunkDistance24(c,player.x,player.z),enabled=!c.detail||d<limit+(c.enabled?5:0);if(enabled!==c.enabled){c.enabled=enabled;c.mesh.setEnabled(enabled);}if(enabled){shownChunks24++;if(c.detail)shownDetail24++;}let cast=enabled&&!c.detail&&c.kind!=='water'&&quality!=='eco'&&!(quality==='auto'&&autoTier24===2)&&d<shadowLimit+(c.casts?6:0);if(shadows&&cast!==c.casts){if(cast)shadows.addShadowCaster(c.mesh,false);else if(shadows.removeShadowCaster)shadows.removeShadowCaster(c.mesh,false);c.casts=cast;}if(cast)shadowCasters24++;}}
'''

MAPS=r'''
// Stream only one pair of maps at a time, defer large uploads until the first frame.
let mapQueue24=[],mapBusy24=false,mapGeneration24=0,readyMaps24=0,failedMaps24=0;
function pumpMaps24(){if(mapBusy24||!mapQueue24.length||document.hidden)return;let job=mapQueue24.shift();if(job.generation!==mapGeneration24){pumpMaps24();return;}mapBusy24=true;let {kind,res,generation}=job,m=matCache.get(kind),color,bump,remaining=2,failed=false,done=false;const finish=()=>{if(done)return;done=true;let stale=generation!==mapGeneration24;if(failed||stale){color?.dispose();bump?.dispose();if(!stale)failedMaps24++;}else{let old=upgradedMaps[kind];m.albedoTexture=color;m.bumpTexture=bump;if(kind==='grass'&&matCache.has('foliage')){matCache.get('foliage').albedoTexture=color;matCache.get('foliage').bumpTexture=bump;}upgradedMaps[kind]={color,bump,res};if(old){old.color.dispose();old.bump.dispose();}readyMaps24++;}mapBusy24=false;};let success=()=>{if(--remaining===0)finish()};let error=()=>{failed=true;if(--remaining===0)finish()};try{color=new B.Texture('./assets23/'+kind+'-'+res+'-color.png',scene,false,true,B.Texture.TRILINEAR_SAMPLINGMODE,success,error);bump=new B.Texture('./assets23/'+kind+'-'+res+'-normal.png',scene,false,true,B.Texture.TRILINEAR_SAMPLINGMODE,success,error);bump.gammaSpace=false;bump.level=kind==='water'?.48:.65;}catch(e){failed=true;finish();console.warn('Texture fallback',e);}}
function updateWorldMaps(q){let res=requestedRes24(q);if(res===materialResolution)return;materialResolution=res;mapGeneration24++;readyMaps24=0;failedMaps24=0;mapQueue24=[];for(let kind of ['grass','stone','wood','water']){if(!matCache.has(kind))continue;if(upgradedMaps[kind]?.res===res){readyMaps24++;continue;}mapQueue24.push({kind,res,generation:mapGeneration24});}}
'''


def patch(html):
    def rep(a,b):
        nonlocal html
        if html.count(a)!=1:raise ValueError((a[:100],html.count(a)))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.3 FOREST & AUDIO','ADVENTURE · v2.4 PERFORMANCE')
    rep('?v=2.3&amp;character=classic','?v=2.4&amp;character=classic')
    rep('?v=2.3&backend=webgl','?v=2.4&backend=webgl')
    rep('>กลับ v2.1</a>','>กลับ v2.1</a><a class="legacy-link" href="./v23.html">กลับ v2.3</a>')
    rep('</style></head>','\n#fps24{font-size:10px;font-weight:700;color:#b7efce;text-align:right;white-space:nowrap;padding:4px 6px;background:#102a24b0;border-radius:6px;pointer-events:none}#loadTrack24{height:7px;background:#263e36;border-radius:8px;overflow:hidden;margin:12px auto 5px;max-width:280px}#loadBar24{height:100%;width:0;background:#9bd0ac;transition:width .2s}#loadPercent24{font-size:11px;color:#c2dfc9}</style></head>')
    rep('<div class="tools"><button id="sound"','<div id="fps24" aria-label="ประสิทธิภาพกราฟิก">FPS —</div><div class="tools"><button id="sound"')
    rep('<noscript><p>JavaScript ถูกปิดใช้งาน</p></noscript>','<div id="loadTrack24"><div id="loadBar24"></div></div><div id="loadPercent24">0%</div><noscript><p>JavaScript ถูกปิดใช้งาน</p></noscript>')
    # Don't treat a slow legitimate start as a browser error after 8s.
    rep("detail.textContent='เกมยังไม่เริ่มทำงาน หากค้างที่หน้านี้ ให้ลองเปิดจากเว็บโฮสติ้งหรือเบราว์เซอร์อื่น';","detail.textContent='กำลังโหลดฉากและเอนจิน 3D หากโหลดไม่สำเร็จให้ลองใช้ WebGL 2';")
    rep('},8000);})();','},30000);})();')
    rep('let engine,backend=\'WebGL2\';',PERF+"\nlet engine,backend='WebGL2';stage24(15,'กำลังเริ่มระบบกราฟิก');")
    rep('const scene=new B.Scene(engine);','stage24(30,\'กำลังเตรียมแสงและวัสดุ\');const scene=new B.Scene(engine);')
    a=html.index('function updateWorldMaps(q)');b=html.index('try{if(B.HDRCubeTexture)',a);html=html[:a]+MAPS+'\n'+html[b:]
    a=html.index("let qualityApplied='';function applyQuality(q)");b=html.index('\n',a)
    html=html[:a]+"""let qualityApplied='';function applyQuality(q){let key=q+':'+(q==='auto'?autoTier24:0);if(qualityApplied===key)return;qualityApplied=key;updateWorldMaps(q);let low=q==='eco'||q==='auto'&&autoTier24===2;sunLight.shadowEnabled=!low&&!!shadows;if(pipeline){pipeline.bloomEnabled=!low&&!(q==='auto'&&autoTier24===1);pipeline.fxaaEnabled=true;}if(shadows){shadows.filteringQuality=q==='high'?B.ShadowGenerator.QUALITY_HIGH:B.ShadowGenerator.QUALITY_LOW;let sm=shadows.getShadowMap?.();if(sm){sm.refreshRate=q==='high'?1:q==='auto'&&autoTier24===1?4:2;sm.resetRefreshCounter?.();}}shadowClock24=1;}"""+html[b:]
    # Do not allocate or download classic mesh in remaster mode.
    m=re.search(r'<script>(const MODEL=.*?;)</script>',html,re.S)
    if not m:raise ValueError('classic model missing')
    html=html[:m.start()]+html[m.end():]
    rep("const classicCharacter=new URLSearchParams(location.search).get('character')==='classic';const dog={};if(classicCharacter)for(let [k,[v,i]] of Object.entries(MODEL))", "const classicCharacter=new URLSearchParams(location.search).get('character')==='classic';const dog={};if(classicCharacter){stage24(38,'กำลังโหลดโมเดลคลาสสิก');await new Promise((resolve,reject)=>{let s=document.createElement('script');s.src='./classic-model24.js';s.onload=resolve;s.onerror=()=>reject(Error('โหลดโมเดลคลาสสิกไม่ได้'));document.head.appendChild(s);});}if(classicCharacter)for(let [k,[v,i]] of Object.entries(window.MICKEY_CLASSIC_MODEL))")
    # Group decorative geometry separately from collidable/landmark geometry (no change to random sequence).
    rep('// Hand-dressed scenery: cobbles, wildflower clusters, mushrooms, lily pads and clouds.','stage24(48,\'กำลังสร้างฉากป่าและหมู่บ้าน\');const baseWorldV24=worldV,baseWorldI24=worldI;worldV=[];worldI=[];\n// Hand-dressed scenery: cobbles, wildflower clusters, mushrooms, lily pads and clouds.')
    rep('const staticWorld=splitMesh(worldV,worldI,true,"Enchanted world"),staticShadows=null;worldV=[];worldI=[];',CHUNKS+"\nstage24(63,'กำลังแบ่งฉากเป็นโซน');const worldChunks24=chunkWorld24(baseWorldV24,baseWorldI24,false).concat(chunkWorld24(worldV,worldI,true));baseWorldV24.length=0;baseWorldI24.length=0;worldV=[];worldI=[];stage24(78,'กำลังเตรียมตัวละครและเสียง');")
    rep('draw(staticWorld);','updateChunks24(dt);')
    # Detail range, fewer distant particles and pickup draws, leave quest simulation unaffected.
    rep("if(quality==='eco')return;for(let j=0;j<18;j++)", "if(quality==='eco'||quality==='auto'&&autoTier24===2)return;for(let j=0;j<(quality==='auto'&&autoTier24===1?8:18);j++)")
    rep('for(let r of rings){if(r.taken)continue;let y=floorAt','for(let r of rings){if(r.taken||dist(r.x,r.z,player.x,player.z)>65)continue;let y=floorAt')
    rep('if(quest>=2){for(let r of crystals){if(r.taken)continue;let m=','if(quest>=2){for(let r of crystals){if(r.taken||dist(r.x,r.z,player.x,player.z)>65)continue;let m=')
    rep('}minimap();if(texCache.water)', '}mapClock24+=dt;if(mapClock24>=.12){mapClock24=0;minimap();}if(texCache.water)')
    # Reduce redundant enable calls, use quantized shadow light movement.
    rep("node.setEnabled(true);node.freezeWorldMatrix(B.Matrix.FromArray(mat));", "if(node.isEnabled?.()!==true)node.setEnabled(true);node.freezeWorldMatrix(B.Matrix.FromArray(mat));")
    rep('sunLight.position.set(player.x-23,44,player.z-17);','sunLight.position.set(Math.round(player.x/2)*2-23,44,Math.round(player.z/2)*2-17);')
    a=html.index('if(dt>0){renderAverage=');b=html.index('let menu=mode===',a)
    html=html[:a]+"""let targetDpr=quality==='eco'?.80:quality==='high'?(mobileGPU?1.7:2):mobileGPU?[1.24,1.0,.80][autoTier24]:[1.62,1.25,1.0][autoTier24];const dpr=Math.min(window.devicePixelRatio||1,targetDpr);let w=Math.max(1,Math.round(canvas.clientWidth*dpr)),h=Math.max(1,Math.round(canvas.clientHeight*dpr));if(engine.getRenderWidth()!==w||engine.getRenderHeight()!==h){engine.setSize(w,h);}"""+html[b:]
    rep('function frame(ms){let dt=Math.min(.045,(ms-(last||ms))/1000);last=ms;', 'function frame(ms){let raw=ms-(last||ms);sample24(raw);let dt=Math.max(0,Math.min(.045,raw/1000));last=ms;')
    rep('render(dt)}\n// Keyboard', 'render(dt);pumpMaps24()}\n// Keyboard')
    rep("let firstFrame=true;engine.runRenderLoop", "stage24(90,'กำลังเรนเดอร์ภาพแรก');let firstFrame=true;engine.runRenderLoop")
    rep("firstFrame=false;$('loading').classList.add('hide')", "firstFrame=false;stage24(100,'พร้อมเล่น');$('loading').classList.add('hide')")
    rep('graphics:{engine:\'Babylon.js\',backend,quality,materialResolution,hdrReady,',"graphics:{engine:'Babylon.js',backend,quality,materialResolution,hdrReady,fps:fps24,frameMs:frameMs24,autoTier:autoTier24,worldChunks:worldChunks24.length,enabledChunks:shownChunks24,detailChunks:shownDetail24,shadowCasters:shadowCasters24,mapsReady:readyMaps24,mapsFailed:failedMaps24,loadingStage:loadStage24,")
    return html,m.group(1).replace('const MODEL=','window.MICKEY_CLASSIC_MODEL=',1)

def build_v24(out):
    v2=Path(out)/'v2'; p=v2/'index.html';old=p.read_text(encoding='utf-8');new,classic=patch(old);(v2/'v23.html').write_text(old,encoding='utf-8');(v2/'classic-model24.js').write_text(classic,encoding='utf-8');p.write_text(new,encoding='utf-8');print(f'v2.4 optimized HTML {len(new.encode()):,} vs {len(old.encode()):,} bytes; classic lazy-loaded; v2.3 retained',flush=True)
