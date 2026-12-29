from pathlib import Path
CSS=r'''
/* Phase 10: compact touch HUD, readable combat feedback and contextual help. */
#feedback290{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:4}#feedback290 span{position:absolute;display:none;white-space:nowrap;font-size:clamp(16px,3vw,25px);font-weight:900;color:#ffe0a2;text-shadow:0 2px 3px #1b1917,0 0 7px #151515;transform:translate(-50%,-50%);will-change:transform,opacity}#feedback290 span.hurt290{color:#ff9b8c}#feedback290 span.spirit290{color:#94f1ed}#hitTint290{position:absolute;inset:0;pointer-events:none;box-shadow:inset 0 0 45px 10px #a91e24;opacity:0;z-index:3}#tip290{max-width:270px;color:#fff0cf;font-size:11px;line-height:1.45;margin-top:5px;display:none}#tip290:not(:empty){display:block}#help290 .panel{max-width:500px;max-height:94dvh;overflow:auto;text-align:left;padding:12px 18px}#help290 p{margin:6px 0;font-size:12px}#help290 .primary{margin:6px 0;padding:8px 12px}#help290 label{display:block;font-size:12px;margin:6px 0}#help290 input{accent-color:#f4cf82;touch-action:auto!important}#help290{z-index:13}.actions button{border:1px solid #ffffff55;box-shadow:0 2px 6px #10211e80}.actions #punch{background:#8d6440e8;border-color:#f4cf82aa}.actions #skill{background:#356f7ae8}.actions #dodge{background:#405e83e8}#interact.ready290{border-color:#ffe2a1;background:#8b7043e8}#punch.buffer290{border-color:#f8de9e;opacity:1}.minimap canvas{border:1px solid #ffffff28}#questText{font-weight:600}#bossTrack25{border:1px solid #ffe6c33a}#health{transition:width .12s linear}.overlay button:focus-visible{outline:2px solid #ffe2a1;outline-offset:2px}
@media(pointer:coarse),(max-width:760px){.brand .name{font-size:11px}.quest{padding:7px 9px;font-size:11px;max-width:min(47vw,290px)}.stats{gap:6px}.minimap{width:clamp(76px,14vw,120px);padding:4px}.minimap canvas{width:100%;height:auto;aspect-ratio:1}.actions button{min-width:44px;min-height:44px;touch-action:none!important}.tools button{min-width:30px}.right{gap:4px}#combat25{max-width:160px}#chapter29,#explore26,#rpgHUD27{font-size:9px}#tip290{font-size:10px;max-width:210px}}
@media(max-height:430px){.brand{padding:5px 8px}.minimap small{display:none}.quest{margin-top:4px}.actions{gap:5px}.actions button{height:44px}.right{gap:3px}#tip290{max-width:200px}#help290 p{margin:3px 0}#help290 .panel{padding:7px 14px}}
body.cinematic29 #feedback290,body.cinematic29 #hitTint290{visibility:hidden}
'''
PANEL='''<div class="overlay hidden" id="help290"><div class="panel"><h2>วิธีเล่น · Mickey Adventure</h2><p><b>เดิน / มอง:</b> จอยซ้าย · ลากด้านขวาของจอ / WASD และลากเมาส์</p><p><b>ต่อสู้:</b> กดต่อย 3 จังหวะ · หลบเมื่อเห็นสัญญาณเตือน · ใช้เวทเมื่อ Spirit เพียงพอ</p><p><b>สำรวจ:</b> กดคุยเมื่อใกล้เป้าหมายสีทองบนแผนที่ · RPG เพื่อดูสกิลและกระเป๋า</p><p><b>PC:</b> F ต่อย · Q หลบ · R เวท · E โต้ตอบ · I กระเป๋า · H ฟื้น HP</p><label><input id="tipsOn290" type="checkbox" checked> แสดงคำแนะนำตามสถานการณ์</label><label><input id="motionOn290" type="checkbox"> ลดการสั่นและแสงกระแทก</label><button class="primary" id="helpClose290">กลับ</button></div></div>'''
JS=r'''
// Phase 10: lightweight feedback and camera collision; no physics engine or extra 3D meshes.
let prefs290={tips:true,reduce:matchMedia('(prefers-reduced-motion: reduce)').matches},helpReturn290='pause',damage290=[],hit290=0,shake290=0,runBlend290=0,camFraction290=1,lastCamArea290='',lastTip290='',tipClock290=0;
try{let p=JSON.parse(localStorage.getItem('mickey_polish290')||'null');if(p){prefs290.tips=p.tips!==false;prefs290.reduce=!!p.reduce;}}catch(e){}
function savePrefs290(){try{localStorage.setItem('mickey_polish290',JSON.stringify(prefs290))}catch(e){}}
function openHelp290(){if(!['menu','pause','play'].includes(mode))return;helpReturn290=mode;clearInput();mode='help';$('tipsOn290').checked=prefs290.tips;$('motionOn290').checked=prefs290.reduce;overlay('help290',true);}
function closeHelp290(){if(mode!=='help')return;overlay('help290',false);mode=helpReturn290;clearInput();if(mode==='play')openAudio();}
$('helpMenu290').onclick=openHelp290;$('helpPause290').onclick=openHelp290;$('helpClose290').onclick=closeHelp290;$('tipsOn290').onchange=()=>{prefs290.tips=$('tipsOn290').checked;savePrefs290();};$('motionOn290').onchange=()=>{prefs290.reduce=$('motionOn290').checked;savePrefs290();};
function hitNumber290(x,y,z,msg,kind='normal'){if(damage290.length>=12)damage290.shift();damage290.push({x,y,z,msg:String(msg),kind,age:0,area:area26});if(kind==='hurt'){hit290=.32;shake290=.15;}else shake290=Math.max(shake290,.065);}
function clearPolish290(){damage290=[];hit290=shake290=0;runBlend290=0;lastCamArea290='';}
// Camera ray uses known collision footprints, not expensive full-scene picking. Conservative for tall objects.
function cameraClip290(target,end){let dx=end[0]-target[0],dy=end[1]-target[1],dz=end[2]-target[2],length=Math.hypot(dx,dy,dz);if(length<.01)return 1;let pad=.26,area=area26,r=regions26[area],walls=walls26[area]||[],local=area==='main'?target[0]:target[0]-r.x;let candidates=blockers.filter(b=>Math.hypot(b.x-target[0],b.z-target[2])<length+b.r+pad&&Math.hypot(b.x-target[0],b.z-target[2])>b.r+pad);let rects=walls.filter(b=>!(Math.abs(local-b.x)<b.w/2+pad&&Math.abs(target[2]-b.z)<b.l/2+pad));let steps=Math.max(8,Math.ceil(length/.22));for(let i=1;i<=steps;i++){let f=i/steps,x=target[0]+dx*f,y=target[1]+dy*f,z=target[2]+dz*f,lx=area==='main'?x:x-r.x;let wall=rects.some(b=>Math.abs(lx-b.x)<b.w/2+pad&&Math.abs(z-b.z)<b.l/2+pad);let solid=candidates.some(b=>Math.hypot(x-b.x,z-b.z)<b.r+pad);if(wall||solid||y<floorAt(x,z)+.30)return Math.max(.055,(i-1)/steps-.025);}return 1;}
function polishCamera290(target,desired,dt){let f=cameraClip290(target,desired);if(lastCamArea290!==area26){lastCamArea290=area26;camFraction290=f;eye=target.map((v,i)=>lerp(v,desired[i],f));}else camFraction290=f<camFraction290?f:lerp(camFraction290,f,1-Math.exp(-dt*5));return target.map((v,i)=>lerp(v,desired[i],camFraction290));}
function tickPolish290(dt){if(mode==='play'){damage290=damage290.filter(h=>h.age<.85&&h.area===area26);for(let h of damage290)h.age+=dt;hit290=Math.max(0,hit290-dt);shake290=Math.max(0,shake290-dt);}else{damage290=[];hit290=shake290=0;}tipClock290+=dt;if(tipClock290<.18)return;tipClock290=0;let msg='';if(mode==='play'&&prefs290.tips){if(homeArea29())msg=story29.stage===1?'เดินด้วยจอยซ้าย · ลากจอเพื่อหมุนกล้อง · กดคุยเมื่อใกล้ปุยปุย':area26==='tunnel'?'เดินตามแสง · กดคุยที่ประตูมิติ':'ตามจุดสีทองบนแผนที่';else if(bossAvailable25()&&boss25.engaged)msg=boss25.wind>0?'ระวังสัญญาณบนพื้น! หลบก่อนโจมตีถึงตัว':'ต่อยช่วงบอสพัก · เวทเมื่อ Spirit เพียงพอ';else if(combatHold283>0)msg='ต่อยต่อเนื่อง 3 จังหวะ · หลบเพื่อหลีกเลี่ยงความเสียหาย';else if(quest===1)msg='ขนมวงเปิดประตูภูเขา · RPG ดูสกิลและอุปกรณ์';else if(near)msg='กดคุย / E เพื่อโต้ตอบ';}if(lastTip290!==msg){lastTip290=msg;$('tip290').textContent=msg;}$('interact').classList.toggle('ready290',!!near&&mode==='play');$('punch').classList.toggle('buffer290',buffer25);}
function drawFeedback290(){let forward=norm(sub(at,eye)),right=norm(cross(forward,[0,1,0])),up=norm(cross(right,forward)),aspect=Math.max(.1,canvas.clientWidth/Math.max(1,canvas.clientHeight)),tan=Math.tan(camera.fov/2||PI/6);for(let i=0;i<12;i++){let el=$('float290_'+i),h=damage290[i];if(!h||mode!=='play'){el.style.display='none';continue;}let d=sub([h.x,h.y+h.age*1.25,h.z],eye),depth=dot(d,forward);if(depth<.15){el.style.display='none';continue;}let x=.5+dot(d,right)/(2*depth*tan*aspect),y=.5-dot(d,up)/(2*depth*tan);if(x<0||x>1||y<0||y>1){el.style.display='none';continue;}el.textContent=h.msg;el.className=h.kind==='hurt'?'hurt290':h.kind==='spirit'?'spirit290':'';el.style.display='block';el.style.left=(x*100)+'%';el.style.top=(y*100)+'%';el.style.opacity=String(clamp((.85-h.age)/.27,0,1));} $('hitTint290').style.opacity=prefs290.reduce?'0':String(hit290*.9);}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:110],html.count(a))
  html=html.replace(a,b,1)
 rep('ADVENTURE · v2.8.4 PWA AUDIO RECOVERY','ADVENTURE · v2.9 FINAL POLISH')
 rep('</style></head>',CSS+'</style></head>')
 rep('<div id="hud">','<div id="feedback290">'+''.join(f'<span id="float290_{i}"></span>' for i in range(12))+'</div><div id="hitTint290"></div><div id="hud">')
 rep('<div id="questText">ไปคุยกับปุยปุยในหมู่บ้าน</div>','<div id="questText">ไปหาปุยปุย</div><div id="tip290"></div>')
 rep('<div class="name">ตำนานขนมวงทองคำ</div>','<div class="name">ผลึกความทรงจำของปุยปุย</div>')
 rep('<small>คริสตัล</small>','<small>ผลึก</small>')
 rep('<button class="secondary" id="audioMenu283">ตั้งค่าเสียง</button>','<button class="secondary" id="audioMenu283">ตั้งค่าเสียง</button><button class="secondary" id="helpMenu290">วิธีเล่น / การแสดงผล</button>')
 rep('<button class="secondary" id="audioPause283">♫ ตั้งค่าเสียง</button>','<button class="secondary" id="audioPause283">♫ ตั้งค่าเสียง</button><button class="secondary" id="helpPause290">วิธีเล่น / การแสดงผล</button>')
 rep('<div class="error" id="error">',PANEL+'<div class="error" id="error">')
 # Initialized before first frame; functions called only after game initialization.
 rep('let eye=[0,5,-26],at=[0,1.45,-19];', 'let eye=[0,5,-26],at=[0,1.45,-19];\n'+JS+'\n')
 rep('function begin(resume=false){combatHold283=0;', 'function begin(resume=false){clearPolish290();combatHold283=0;')
 rep("function enter26(id,x,z,announce=true){if(!regions26[id])return;", "function enter26(id,x,z,announce=true){if(!regions26[id])return;clearPolish290();")
 rep("if(e===boss25){if(!bossAvailable25())return;boss25.hp=Math.max(0,boss25.hp-damage);", "if(e===boss25){if(!bossAvailable25())return;hitNumber290(e.x,floorAt(e.x,e.z)+3.7,e.z,Math.min(e.hp,damage),skillPose25>0?'spirit':'normal');boss25.hp=Math.max(0,boss25.hp-damage);")
 rep('if(!enemyActive(e))return;e.hp=Math.max(0,e.hp-damage);','if(!enemyActive(e))return;hitNumber290(e.x,floorAt(e.x,e.z)+1.7,e.z,Math.min(e.hp,damage),skillPose25>0?\'spirit\':\'normal\');e.hp=Math.max(0,e.hp-damage);')
 rep('player.hp=Math.max(0,player.hp-dmg);invuln=.85;',"hitNumber290(player.x,player.y+2.25,player.z,'−'+Math.min(player.hp,dmg),'hurt');player.hp=Math.max(0,player.hp-dmg);invuln=.85;")
 rep("toast('PERFECT DODGE! Spirit +25');", "hitNumber290(player.x,player.y+2.2,player.z,'PERFECT','spirit');toast('PERFECT DODGE! Spirit +25');")
 # Broader buffer: one next attack max, cannot spam extra strikes.
 rep('if(combo25<3&&attackTime<=.25)buffer25=true;','if(combo25<3)buffer25=true;')
 rep('desired[1]=Math.max(desired[1],ground(desired[0],desired[2])+1.2);let f=', 'desired[1]=Math.max(desired[1],ground(desired[0],desired[2])+1.2);if(!menu&&!cine29)desired=polishCamera290(target,desired,dt);let f=')
 rep('at=at.map((v,i)=>lerp(v,target[i],f));camera.position.set(...eye);','at=at.map((v,i)=>lerp(v,target[i],f));if(!menu&&!cine29){let k=cameraClip290(target,eye);if(k<1)eye=target.map((v,i)=>lerp(v,eye[i],k));}camera.position.set(...eye);')
 rep('cameraStory29();sunLight.position.set','cameraStory29();if(mode===\'play\'&&!prefs290.reduce&&shake290>0){camera.position.set(eye[0]+Math.sin(t*83)*shake290*.22,eye[1]+Math.cos(t*71)*shake290*.15,eye[2]);}sunLight.position.set')
 rep('atmosphere23();frameEnd()}','atmosphere23();frameEnd();drawFeedback290()}')
 rep('update(dt);audioTick(dt);render(dt);pumpMaps24()','update(dt);tickPolish290(dt);audioTick(dt);render(dt);pumpMaps24()')
 rep('const dt=remasterDt,alpha=1-Math.exp(-dt*18);','const dt=remasterDt,alpha=1-Math.exp(-dt*(hit>0?23:dodge25>0?24:12));runBlend290=lerp(runBlend290,run?1:0,1-Math.exp(-dt*9));')
 rep("rot('spine',run?.13:walk*.035,", "rot('spine',lerp(walk*.035,.13,runBlend290),")
 rep('stride=walk*(run?.76:.48)','stride=walk*lerp(.48,.76,runBlend290)')
 rep("let blink=Math.pow(Math.max(0,Math.cos(t*1.37+.6)),180);", "let frozen=['owner','ownerLeave'].includes(cine29?.shots[cine29.i]?.fx)||(story29.stage===5&&cine29?.i===2);let blink=frozen?0:Math.pow(Math.max(0,Math.cos(t*1.37+.6)),180);")
 # Regional footsteps and ambience (keep existing audio paths / sliders / PWA recovery).
 rep('let f=board?180:path?110:78;',"let indoor=area26==='bedroom',stone=['tunnel','cave','ruins'].includes(area26);board=board||indoor;let f=board?180:stone?128:path?110:78;")
 rep('board?850:path?1700:2600','board?850:stone?1200:path?1700:2600')
 rep('let f=780+Math.random()*420;tone(f,.16',"if(area26==='bedroom')return;if(['tunnel','cave','ruins'].includes(area26)){tone(155+Math.random()*120,.45,'sine',.023,0,.85,'amb');return;}let f=780+Math.random()*420;tone(f,.16")
 rep("if(k==='escape'){if(mode==='audioSettings')", "if(k==='escape'){if(mode==='help')closeHelp290();else if(mode==='audioSettings')")
 rep("function selectTheme283(){let m=modeAudio283();", "function selectTheme283(){let m=modeAudio283();if(m==='help')m=helpReturn290;")
 rep('story29:{...story29,scene:cine29?.i??null,homeBuilt:homeBuilt29},','polish290:{cameraFraction:camFraction290,feedback:damage290.length,tips:prefs290.tips,reducedMotion:prefs290.reduce},story29:{...story29,scene:cine29?.i??null,homeBuilt:homeBuilt29},')
 html=html.replace('?v=2.8.4','?v=2.9').replace("safe.searchParams.set('v','2.8.4')","safe.searchParams.set('v','2.9')")
 return html

def build_v290(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');p.write_text(patch(old),encoding='utf-8');(p.parent/'v284.html').write_text(old,encoding='utf-8');sw=p.parent/'sw283.js';sw.write_text(sw.read_text().replace('mickey-v284-core','mickey-v290-core'),encoding='utf-8');print('v2.9 Final Polish: camera collision, feedback, animation blend, HUD and contextual help',flush=True)
