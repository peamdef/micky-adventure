from pathlib import Path

VISUAL=r'''
// v2.9.2 Soft Fantasy: region lighting, soft contact shadows, and mobile resolution governor.
const palette292={
 main:[.0095,[.68,.77,.73],2.05,1.12,[1,.91,.78],[.82,.91,1],[.48,.55,.40],.40],
 grove:[.018,[.40,.57,.56],1.58,1.17,[.84,.98,.90],[.70,.85,1],[.35,.48,.43],.48],
 cave:[.024,[.26,.36,.47],1.12,1.13,[.75,.89,1],[.67,.83,1],[.36,.39,.54],.48],
 ruins:[.019,[.48,.58,.59],1.62,1.13,[1,.91,.76],[.78,.88,1],[.44,.49,.44],.40],
 bedroom:[.005,[.76,.71,.65],1.65,1.32,[1,.91,.78],[.91,.94,1],[.56,.48,.42],.30],
 tunnel:[.023,[.34,.34,.45],1.02,1.15,[.79,.90,1],[.73,.83,1],[.43,.40,.52],.45]
};
let visualArea292='',visualMix292=null,scaleTier292=0,slow292=0,fast292=0,shadow292=[];
function mobileScale292(){return [.94,.82,.70][scaleTier292];}
function sampleMobile292(fps){if(!safe261||mode!=='play')return;if(fps<29){slow292++;fast292=0;}else if(fps>48){fast292++;slow292=0;}else{slow292=fast292=0;}if(slow292>=2&&scaleTier292<2){scaleTier292++;slow292=fast292=0;}if(fast292>=7&&scaleTier292>0){scaleTier292--;slow292=fast292=0;}}
// Slightly reduce high-chroma vertices, preserving coat markings and dark eyes / black hoodie.
function grade292(r,g,b,kind){let l=.2126*r+.7152*g+.0722*b,s=kind==='grass'||kind==='foliage'?.84:kind==='fur'||kind==='cloth'?.97:.94;if(kind==='eye'||kind==='spark'||kind==='crystal'||kind==='gold')s=1;return [r,g,b].map(v=>Math.pow(Math.max(0,Math.min(1,l+(v-l)*s)),1.55));}
function initContact292(){if(!B.MeshBuilder.CreatePlane)return;try{let n=64,tx=new B.DynamicTexture('Soft contact shadow',{width:n,height:n},scene,false);let ctx=tx.getContext(),img=ctx.createImageData(n,n);for(let y=0;y<n;y++)for(let x=0;x<n;x++){let d=Math.hypot((x+.5-n/2)/(n/2),(y+.5-n/2)/(n/2)),a=Math.pow(Math.max(0,1-d*d),2.7)*105,k=(y*n+x)*4;img.data[k]=22;img.data[k+1]=26;img.data[k+2]=27;img.data[k+3]=Math.round(a);}ctx.putImageData(img,0,0);tx.update(false);tx.hasAlpha=true;tx.wrapU=tx.wrapV=B.Texture.CLAMP_ADDRESSMODE;let m=new B.StandardMaterial('Soft grounding',scene);m.diffuseTexture=tx;m.useAlphaFromDiffuseTexture=true;m.disableLighting=true;m.emissiveColor=new B.Color3(.06,.07,.07);m.specularColor=B.Color3.Black();m.backFaceCulling=false;m.disableDepthWrite=true;for(let i=0;i<2;i++){let p=B.MeshBuilder.CreatePlane('Contact shadow '+i,{size:1},scene);p.material=m;p.isPickable=false;p.receiveShadows=false;p.setEnabled(false);shadow292.push(p);}}catch(e){console.warn('Contact shadow fallback',e);for(let p of shadow292)p.setEnabled(false);shadow292=[];}}
function groundShadow292(x,z){let y=floorAt(x,z);if(area26==='bedroom'&&Math.abs(x-regions26.bedroom.x)<5.1&&Math.abs(z)<6.8)y=Math.max(y,.29);return y+.025;}
function placeShadow292(i,x,z,y,visible=true){let p=shadow292[i];if(!p)return;p.setEnabled(visible);if(!visible)return;let g=groundShadow292(x,z),height=Math.max(0,y-g),s=1.5+Math.min(.7,height*.3);p.visibility=Math.max(.12,1-height*.45);p.freezeWorldMatrix(B.Matrix.FromArray(mul(T(x,g,z),mul(RX(-PI/2),S(s,s*.85,1)))));}
function visualTick292(dt){let id=area26,key=id+(cine29&&['dark','steal'].includes(cine29.shots[cine29.i]?.fx)?':dark':'');let p=palette292[id]||palette292.main;let target=[p[0],...p[1],p[2],p[3],...p[4],...p[5],...p[6],p[7]];if(key.endsWith(':dark')){target[4]*=.66;target[5]*=.84;target[6]*=.80;target[7]*=.88;target[8]=1;}
 if(!visualMix292||visualArea292.split(':')[0]!==id){visualMix292=target.slice();}else{let f=1-Math.exp(-Math.max(.001,dt)*3.2);for(let i=0;i<target.length;i++)visualMix292[i]=lerp(visualMix292[i],target[i],f);}visualArea292=key;let q=visualMix292;let set=(c,i)=>{c.r=q[i];c.g=q[i+1];c.b=q[i+2];};scene.fogDensity=q[0];set(scene.fogColor,1);set(scene.clearColor,1);sunLight.intensity=q[4];hemi.intensity=q[5];set(sunLight.diffuse,6);set(hemi.diffuse,9);set(hemi.groundColor,12);fill.intensity=q[15];sky.setEnabled(id==='main'||id==='grove');placeShadow292(0,player.x,player.z,player.y);if(id==='bedroom'){let x=regions26.bedroom.x+2,z=story29.stage===0&&cine29?.shots[cine29.i]?.fx!=='play'?-7:2;placeShadow292(1,x,z,groundShadow292(x,z));}else if(id==='main'&&dist(npcX,npcZ,player.x,player.z)<48)placeShadow292(1,npcX,npcZ,groundShadow292(npcX,npcZ));else shadow292[1]?.setEnabled(false);
}
'''

CSS=r'''/* Soft fantasy HUD: matte glass, warm accents and stable text rendering. */
.glass,.panel{background-color:#20382eea;border-color:#e4d1a33d;box-shadow:0 4px 18px #14251f40}.panel{border-radius:22px}.primary{background:#e8ca91;color:#263a31;box-shadow:0 3px 10px #182e2540}.secondary{background:#3a5449;border-color:#e5d1a13d}.brand .name,#questText{letter-spacing:.01em}.minimap{border-color:#ead5a65c}.actions button{box-shadow:0 3px 12px #10211e55}.zone{color:#fff0d0;text-shadow:0 2px 7px #15241c}.toast{border-color:#e5d4af66}'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a))
  html=html.replace(a,b,1)
 rep('ADVENTURE · v2.9.1 ICON & ROOF FIX','ADVENTURE · v2.9.2 SOFT FANTASY')
 rep('</style></head>',CSS+'</style></head>')
 rep('function sample24(raw)',VISUAL+'\nfunction sample24(raw)')
 rep('perfSamples=0;perfElapsed=0;\n if(quality', 'perfSamples=0;perfElapsed=0;sampleMobile292(fps24);\n if(quality')
 rep("let targetDpr=safe261?.70:","let targetDpr=safe261?mobileScale292():")
 rep("const n=(kind==='fur'||kind==='cloth')?512:256;", "const n=safe261?128:(kind==='fur'||kind==='cloth')?512:256;")
 rep("if(kind==='cloth')h=.5+.12*Math.sin(x*Math.PI/2)*Math.cos(y*Math.PI/2)+.16*(e-.5);", "if(kind==='cloth')h=.5+.09*Math.sin(x*Math.PI/3)*Math.cos(y*Math.PI/3)+.07*Math.cos((x+y)*Math.PI/3)+.12*(e-.5);")
 rep("g=kind==='water'?242:Math.max(100,Math.min(255,220+(h-.5)*100));", "g=kind==='water'?247:Math.max(170,Math.min(255,238+(h-.5)*(safe261?48:78)));")
 rep("return[g,g,g]});let bump=make(kind+' normal'", "return[g,g,g]});if(safe261)return texCache[kind]={albedo,bump:null};let bump=make(kind+' normal'")
 rep("bump.level=kind==='water'?.65:kind==='fur'?.44:.68;", "bump.level=kind==='water'?.38:kind==='fur'?.30:kind==='cloth'?.40:.52;")
 rep("m.specularColor=new B.Color3(.10,.10,.10);m.backFaceCulling=false;m.twoSidedLighting=true;if(kind==='water')", "m.specularColor=new B.Color3(.07,.07,.07);m.specularPower=32;m.backFaceCulling=false;m.twoSidedLighting=true;if(['grass','foliage','wood','stone','fur','cloth'].includes(kind)){m.diffuseTexture=texMaps(kind==='foliage'?'grass':kind).albedo;}if(kind==='eye'){m.specularColor=new B.Color3(.64,.64,.64);m.specularPower=92;}if(kind==='water')")
 rep("m.specularIntensity=kind==='fur'||kind==='cloth'?.22:.55;", "m.specularIntensity=kind==='fur'||kind==='cloth'?.16:kind==='eye'?.85:.43;")
 rep("m.roughness=.14;m.specularIntensity=1.35;", "m.roughness=.25;m.specularIntensity=.84;")
 rep('shadows.bias=.0008;shadows.normalBias=.035;shadows.darkness=.16;', 'shadows.bias=.0009;shadows.normalBias=.025;shadows.darkness=.32;')
 rep('pipeline.bloomThreshold=.78;pipeline.bloomWeight=.23;pipeline.bloomKernel=32;', 'pipeline.bloomThreshold=.86;pipeline.bloomWeight=.14;pipeline.bloomKernel=48;')
 rep('pipeline.imageProcessing.exposure=1.05;pipeline.imageProcessing.contrast=1.07;', 'pipeline.imageProcessing.exposure=1.10;pipeline.imageProcessing.contrast=1.015;')
 rep("g.addColorStop(0,'#367cb7');g.addColorStop(.44,'#79b8dc');g.addColorStop(.62,'#c7e2e3');g.addColorStop(.82,'#d5d9bd');g.addColorStop(1,'#b4c9c8');", "g.addColorStop(0,'#609bc1');g.addColorStop(.44,'#9cc9da');g.addColorStop(.62,'#d2e5e1');g.addColorStop(.82,'#e3ddc2');g.addColorStop(1,'#becfc6');")
 rep('c.set([Math.pow(Math.max(0,v[k+6]),1.65),Math.pow(Math.max(0,v[k+7]),1.65),Math.pow(Math.max(0,v[k+8]),1.65),1],j*4);','c.set([...grade292(v[k+6],v[k+7],v[k+8],kind),1],j*4);')
 rep('g.c.push(...c.map(x=>Math.pow(clamp(x,0,1),1.65)),1);','g.c.push(...grade292(c[0],c[1],c[2],g.kind||\'fur\'),1);')
 rep("noise=.91+rand()*.15;let path=(Math.abs(x)<2.6&&z>-31&&z<83)||(Math.abs(z-5)<2.2&&x>-38&&x<35)||(Math.abs(x-32)<2.4&&z>5&&z<57);if(path)base=col('c8b58a');", "noise=.96+rand()*.06+.035*Math.sin(x*.29+z*.17)*Math.cos(z*.21);let d=Math.min(z>-31&&z<83?Math.abs(x)-2.6:99,x>-38&&x<35?Math.abs(z-5)-2.2:99,z>5&&z<57?Math.abs(x-32)-2.4:99),a=clamp((1.15-d)/2.3,0,1);a=a*a*(3-2*a);let sand=col('c9b997');base=base.map((v,k)=>lerp(v,sand[k],a));")
 rep("if(!homeArea29())for(let j=0;j<6;j++)", "if(area26==='main')for(let j=0;j<6;j++)")
 rep('atmosphere23();frameEnd();drawFeedback290()', 'atmosphere23();visualTick292(dt);frameEnd();drawFeedback290()')
 rep("audioStatus();$('continue').classList.toggle('hide',!getSave());updateHUD();", "initContact292();audioStatus();$('continue').classList.toggle('hide',!getSave());updateHUD();")
 rep("$('quality').textContent=safe261?'MOBILE':quality.toUpperCase();", "$('quality').textContent=safe261?'SOFT':quality.toUpperCase();")
 rep("(safe261?' · Mobile compatibility':'')", "(safe261?' · Soft Mobile':' · Soft Fantasy')")
 rep("safeMode:safe261,materialResolution,", "safeMode:safe261,visualProfile:visualArea292,mobileScale:safe261?mobileScale292():null,contactShadows:shadow292.length,mobileTextures:safe261?Object.keys(texCache).length:0,materialResolution,")
 html=html.replace('?v=2.9.1','?v=2.9.2').replace("safe.searchParams.set('v','2.9.1')","safe.searchParams.set('v','2.9.2')")
 return html

def build_v292(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v291.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v291-core','mickey-v292-core'),encoding='utf-8');print('v2.9.2 soft fantasy: regional lighting, material tuning, texture maps, terrain blending, adaptive mobile resolution and contact shadows',flush=True)
