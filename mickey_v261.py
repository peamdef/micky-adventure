from pathlib import Path

def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:100],html.count(a))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.6 LOST REALMS','ADVENTURE · v2.6.1 MOBILE COMPATIBILITY')
    rep("const $=id=>document.getElementById(id),mobileGPU=matchMedia('(pointer:coarse)').matches;let canvas=$('game');", "const $=id=>document.getElementById(id),mobileGPU=matchMedia('(pointer:coarse)').matches;const params261=new URLSearchParams(location.search),ios261=/iPhone|iPad|iPod/i.test(navigator.userAgent||'')||(/Macintosh/i.test(navigator.userAgent||'')&&navigator.maxTouchPoints>1),safe261=params261.get('safe')==='1'||(ios261&&params261.get('safe')!=='0');let canvas=$('game');")
    rep("if(new URLSearchParams(location.search).get('backend')==='webgpu'&&navigator.gpu", "if(!safe261&&params261.get('backend')==='webgpu'&&navigator.gpu")
    rep("new B.Engine(canvas,true,{preserveDrawingBuffer:false,stencil:true,premultipliedAlpha:false,powerPreference:'high-performance',disableWebGL2Support:false},false)","new B.Engine(canvas,!safe261,{preserveDrawingBuffer:false,stencil:!safe261,premultipliedAlpha:false,powerPreference:safe261?'low-power':'high-performance',disableWebGL2Support:false},false)")
    rep('let shadows;try{shadows=new B.ShadowGenerator','let shadows=null;try{if(!safe261)shadows=new B.ShadowGenerator')
    rep('sunLight);shadows.usePercentageCloserFiltering','sunLight);if(shadows){shadows.usePercentageCloserFiltering')
    rep('shadows.darkness=.16;}catch(e)','shadows.darkness=.16;}}catch(e)')
    rep('let pipeline;try{pipeline=new B.DefaultRenderingPipeline','let pipeline=null;try{if(!safe261){pipeline=new B.DefaultRenderingPipeline')
    rep('pipeline.imageProcessing.contrast=1.07;}catch(e)','pipeline.imageProcessing.contrast=1.07;}}catch(e)')
    rep("function material(kind){if(matCache.has(kind))return matCache.get(kind);", "function material(kind){if(matCache.has(kind))return matCache.get(kind);if(safe261){let m=new B.StandardMaterial('Mobile '+kind,scene);m.diffuseColor=B.Color3.White();m.specularColor=new B.Color3(.10,.10,.10);m.backFaceCulling=false;m.twoSidedLighting=true;if(kind==='water'){m.diffuseColor=new B.Color3(.52,.81,.85);m.specularColor=new B.Color3(.45,.45,.45);}if(kind==='crystal'||kind==='spark')m.emissiveColor=new B.Color3(.12,.50,.48);if(kind==='gold')m.emissiveColor=new B.Color3(.20,.10,.01);matCache.set(kind,m);return m;}")
    rep('try{if(B.HDRCubeTexture)', 'try{if(!safe261&&B.HDRCubeTexture)')
    rep('const mistPlanes=[];try{if(B.MeshBuilder.CreatePlane)', 'const mistPlanes=[];try{if(!safe261&&B.MeshBuilder.CreatePlane)')
    rep('function updateWorldMaps(q){let res=', 'function updateWorldMaps(q){if(safe261){materialResolution=0;return;}let res=')
    rep('function uvSphere(rows=8,cols=12){let v=', 'function uvSphere(rows=8,cols=12){if(safe261){rows=Math.max(3,Math.round(rows*.62));cols=Math.max(5,Math.round(cols*.65));}let v=')
    rep('rows=options.rows||24,cols=options.cols||36,','rows=safe261?Math.max(6,Math.round((options.rows||24)*.48)):options.rows||24,cols=safe261?Math.max(8,Math.round((options.cols||36)*.48)):options.cols||36,')
    rep('o=g.p.length/3,sides=10;', 'o=g.p.length/3,sides=safe261?5:10;')
    rep("let m=new B.PBRMaterial('Mickey '+kind,scene);", "let m=safe261?new B.StandardMaterial('Mickey mobile '+kind,scene):new B.PBRMaterial('Mickey '+kind,scene);if(safe261){m.diffuseColor=B.Color3.White();m.specularColor=new B.Color3(.10,.10,.10);}")
    rep("if(kind==='rib'){m.albedoTexture=texMaps('cloth').albedo;", "if(kind==='rib'&&!safe261){m.albedoTexture=texMaps('cloth').albedo;")
    rep("let quality='auto';try{let q=localStorage.getItem('mickey_quality');if(['auto','high','eco'].includes(q))quality=q}catch(e){}", "let quality=safe261?'eco':'auto';if(!safe261)try{let q=localStorage.getItem('mickey_quality');if(['auto','high','eco'].includes(q))quality=q}catch(e){}")
    rep("$('quality').textContent=quality.toUpperCase();", "$('quality').textContent=safe261?'MOBILE':quality.toUpperCase();")
    rep("$('quality').onclick=()=>{quality=", "$('quality').onclick=()=>{if(safe261){toast('โหมดมือถือ: เปิดกราฟิกเต็มได้จากหน้าหลัก');return;}quality=")
    rep("let targetDpr=quality==='eco'", "let targetDpr=safe261?.70:quality==='eco'")
    rep("graphics:{engine:'Babylon.js',backend,quality,", "graphics:{engine:'Babylon.js',backend,quality,safeMode:safe261,")
    rep("$('engineLabel').textContent=\"Babylon.js · \"+backend;", "$('engineLabel').textContent=\"Babylon.js · \"+backend+(safe261?' · Mobile compatibility':'');")
    rep('>กลับ v2.5.2</a>', '>กลับ v2.5.2</a><a class="legacy-link" href="?v=2.6.1&amp;backend=webgl&amp;safe=1">โหมดมือถือเบา</a><a class="legacy-link" href="?v=2.6.1&amp;backend=webgl&amp;safe=0">กราฟิกเต็ม</a>')
    # Give errors a real recovery route even if the render loop has stopped.
    rep("err.textContent='เปิดเกมไม่ได้: '+message+' — ลองเปิดผ่าน Safari หรือ Chrome บนเว็บไซต์ที่โฮสต์เกม';", "err.textContent='เปิดเกมไม่ได้: '+message;const link=document.createElement('a');link.href='?v=2.6.1&backend=webgl&safe=1';link.textContent='เปิดโหมดมือถือเบา (WebGL 2)';link.style.cssText='display:block;color:#ffe3a1;padding:18px';err.appendChild(link);")
    rep("const scene=new B.Scene(engine);", "const scene=new B.Scene(engine);canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();engine.stopRenderLoop();window.mickeyFail('GPU context lost — ลองโหมดมือถือเบา');});")
    html=html.replace('?v=2.6&backend=webgl','?v=2.6.1&backend=webgl&safe=1').replace('?v=2.6&amp;character=classic','?v=2.6.1&amp;character=classic').replace("safe.searchParams.set('v','2.6')","safe.searchParams.set('v','2.6.1')")
    return html

def build_v261(out):
    p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v26.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');print('v2.6.1 iOS compatibility: lower geometry, no HDR/shadows/post, simple materials',flush=True)
