from pathlib import Path

ENEMY_JS=r'''
// Phase 11: stable legacy enemy IDs; the new encounters are appended, not inserted.
const types210={slime:{name:'Slime',hp:3,reach:1.55,damage:10,speed:2.35},bear:{name:'ตุ๊กตาหมีต้องสาป',hp:5,reach:2.0,damage:13,speed:2.1},knight:{name:'อัศวินของเล่น',hp:7,reach:5.8,damage:16,speed:2.6},mage:{name:'ตุ๊กตาจอมเวท',hp:5,reach:9,damage:12,speed:1.9},groveBoss:{name:'หมีผู้พิทักษ์จันทร์',hp:22,reach:8,damage:19,speed:1.65,boss:true},caveBoss:{name:'อัศวินคริสตัล',hp:28,reach:10,damage:21,speed:1.85,boss:true},final:{name:'วิญญาณผู้ขโมยความทรงจำ',hp:54,reach:12,damage:20,speed:0,boss:true}};
const lineup210=['slime','bear','knight','mage','bear','mage','knight','bear','bear','mage','knight','mage','knight','knight','mage','bear'];
for(let e of enemies){e.kind210=lineup210[e.id]||'slime';e.max210=types210[e.kind210].hp;e.hp=e.max210;}
for(let [kind,area,x,z] of [['groveBoss','grove',0,17],['caveBoss','cave',0,13],['final','main',0,77]]){let id=enemies.length,hp=types210[kind].hp;enemies.push({id,kind210:kind,area26:area,sx:regions26[area].x+x,sz:z,x:regions26[area].x+x,z,hp,max210:hp,yaw:0,cd:1.1,flash:0,wind:0,phase:id*1.7});}
const final210=enemies[enemies.length-1];let shots210=[],area210='',activeBoss210=null;
function finalReady210(){return quest>=2&&boss25.dead&&count(crystals)===3;}
function phase210(e){return e.kind210==='final'?(e.hp<=18?3:e.hp<=36?2:1):e.hp<=e.max210*.5?2:1;}
function bossFocus210(){return enemies.filter(e=>types210[e.kind210]?.boss&&enemyActive(e)&&dist(e.x,e.z,player.x,player.z)<14).sort((a,b)=>dist(a.x,a.z,player.x,player.z)-dist(b.x,b.z,player.x,player.z))[0]||null;}
function clearAttack210(){shots210=[];activeBoss210=null;for(let e of enemies){e.wind=0;e.cd=Math.max(e.cd||0,.8);e.target210=null;e.turn210=0;e.engaged210=false;}area210='';}
function place210(e){if(canMove(e.x,e.z))return;for(let r=.65;r<8;r+=.65)for(let k=0;k<16;k++){let a=k*TAU/16,x=e.sx+Math.cos(a)*r,z=e.sz+Math.sin(a)*r;if(canMove(x,z)){e.x=e.sx=x;e.z=e.sz=z;return;}}}
function move210(e,x,z,speed,dt){let dx=x-e.x,dz=z-e.z,d=Math.hypot(dx,dz);if(d<.08)return;let f=Math.min(d,speed*dt)/d,nx=e.x+dx*f,nz=e.z+dz*f;if(canMove(nx,e.z))e.x=nx;if(canMove(e.x,nz))e.z=nz;}
function pattern210(e,d){let k=e.kind210,p=phase210(e),n=e.turn210||0;if(k==='final')return (p===1?['bolt','slam','line']:p===2?['line','curse','slam','bolt']:['curse','wave','line','bolt'])[n%(p===1?3:4)];if(k==='groveBoss')return (p===2?['slam','curse','line']:['slam','line'])[n%(p===2?3:2)];if(k==='caveBoss')return (p===2?['line','wave','bolt']:['line','bolt'])[n%(p===2?3:2)];return k==='mage'?'bolt':k==='knight'?'line':'slam';}
function start210(e,d){let p=phase210(e);e.pattern210=pattern210(e,d);e.turn210=(e.turn210||0)+1;e.yaw=Math.atan2(player.x-e.x,player.z-e.z);e.target210={x:player.x,z:player.z};e.total210=e.wind=(types210[e.kind210].boss?(p===3?.72:p===2?.88:1.1):e.kind210==='mage'?.9:e.kind210==='knight'?.82:.62);tone(e.kind210==='mage'?330:120,.16,'triangle',.07,0,1.25,'fx');}
function finish210(e){let cfg=types210[e.kind210],p=phase210(e),d=dist(e.x,e.z,player.x,player.z),dx=player.x-e.x,dz=player.z-e.z,f=dx*Math.sin(e.yaw)+dz*Math.cos(e.yaw),side=Math.abs(dx*Math.cos(e.yaw)-dz*Math.sin(e.yaw)),radius=cfg.boss?4.2:2.4,len=cfg.boss?11:6.5,width=cfg.boss?1.65:1.1,hit=false,pat=e.pattern210;
 e.cd=cfg.boss?(p===3?.9:p===2?1.15:1.5):1.65;
 if(pat==='bolt'){let spread=e.kind210==='final'&&p===3?[-.16,0,.16]:[0];for(let off of spread)if(shots210.length<18){let a=e.yaw+off;shots210.push({x:e.x+Math.sin(a)*.7,z:e.z+Math.cos(a)*.7,dx:Math.sin(a),dz:Math.cos(a),life:1.65,damage:cfg.damage+(p-1)*3,area:area26});}tone(390,.18,'triangle',.10,0,.5,'fx');return false;}
 if(pat==='slam')hit=d<radius;
 if(pat==='line')hit=f>0&&f<len&&side<width;
 if(pat==='curse')hit=dist(player.x,player.z,e.target210.x,e.target210.z)<2.7;
 if(pat==='wave')hit=d>3.2&&d<9.8;
 let v=e.target210||e;fx25.push({x:pat==='curse'?v.x:e.x,z:pat==='curse'?v.z:e.z,age:0,kind:'perfect'});noise(.17,.12,850,0,'fx');tone(78,.24,'sine',.14,0,.65,'fx');return hit&&player.y-floorAt(player.x,player.z)<.9?takeDamage25(cfg.damage+(p-1)*3):false;
}
function tick210(dt){if(area210!==area26){clearAttack210();area210=area26;for(let e of enemies)if(enemyActive(e))place210(e);}
 for(let e of enemies){if(!enemyActive(e))continue;let cfg=types210[e.kind210]||types210.slime;e.flash=Math.max(0,e.flash-dt);e.cd=Math.max(0,e.cd-dt);let dx=player.x-e.x,dz=player.z-e.z,d=Math.hypot(dx,dz),aggro=cfg.boss?14:10,engaged=d<aggro;
 if(!engaged){e.wind=0;e.engaged210=false;if(cfg.speed&&dist(e.x,e.z,e.sx,e.sz)>.2)move210(e,e.sx,e.sz,1.1,dt);continue;}
 if(cfg.boss&&!e.engaged210){e.engaged210=true;toast(cfg.name+' ปรากฏตัว!');}
 if(e.wind>0){e.wind=Math.max(0,e.wind-dt);if(!e.wind&&finish210(e))return;continue;}
 if(d>.1)e.yaw=angleLerp(e.yaw,Math.atan2(dx,dz),Math.min(1,dt*8));if(e.flash>0)continue;
 let mage=e.kind210==='mage';if(d<cfg.reach&&e.cd<=0){start210(e,d);continue;}
 if(mage&&d<3.5)move210(e,e.x-dx,e.z-dz,cfg.speed,dt);else if(d>(mage?6:cfg.boss?3.0:e.kind210==='knight'?3.8:cfg.reach-.3))move210(e,player.x,player.z,cfg.speed,dt);
 }
 for(let i=shots210.length-1;i>=0;i--){let p=shots210[i];p.life-=dt;let nx=p.x+p.dx*9*dt,nz=p.z+p.dz*9*dt;if(p.area!==area26||p.life<=0||!canMove(nx,nz)){shots210.splice(i,1);continue;}p.x=nx;p.z=nz;if(dist(p.x,p.z,player.x,player.z)<.95&&player.y-floorAt(player.x,player.z)<1.2){shots210.splice(i,1);if(takeDamage25(p.damage))return;}}
 activeBoss210=bossFocus210();
}
const toy210={fur:simple(bigSphere,'94745f'),dark:simple(sph,'514057'),patch:simple(sph,'c6a78c'),eye:simple(sph,'df83f4'),armor:simple(cube,'788895'),trim:simple(cube,'c1a276'),robe:simple(cone,'595477'),crystal:simple(diamond,'c58bfa'),shade:simple(bigSphere,'46364f'),smoke:simple(sph,'655075')};
function drawToy210(e,y,d){let k=e.kind210,cfg=types210[k],boss=cfg.boss,scale=k==='final'?1.65:boss?1.35:1,walk=e.wind>0?0:Math.sin(t*6+e.phase)*.12,bob=k==='mage'||k==='final'?.18+.10*Math.sin(t*3+e.phase):.03*Math.sin(t*6+e.phase),wind=e.wind>0?Math.sin((1-e.wind/e.total210)*PI/2):0,base=mul(T(e.x,y+bob,e.z),mul(RY(e.yaw),S(scale))),g=e.flash>0?.7:0;
 const part=(m,x,h,z,sx,sy,sz,rx=0,rz=0)=>draw(m,mul(base,mul(T(x,h,z),mul(RX(rx),mul(RZ(rz),S(sx,sy,sz))))),g);
 if(k==='bear'||k==='groveBoss'){part(toy210.fur,0,.92,0,.62,.83,.48);part(toy210.patch,0,.86,.40,.39,.49,.16);part(toy210.fur,0,1.83,.02,.64,.59,.53);part(toy210.patch,0,1.66,.47,.34,.24,.21);for(let s of [-1,1]){part(toy210.fur,s*.48,2.26,0,.24,.25,.19);part(toy210.dark,s*.48,2.28,.16,.15,.14,.07);part(toy210.fur,s*.68,1.11+wind*.35,.07,.24,.50,.26,-wind*1.15,s*.20);part(toy210.fur,s*.30,.27,walk*s,.27,.29,.34);part(toy210.eye,s*.25,1.96,.47,.095,.10,.075);}part(toy210.dark,0,1.74,.65,.13,.09,.10);}
 else if(k==='knight'||k==='caveBoss'){part(toy210.armor,0,1.0,0,.85,.92,.60);part(toy210.trim,0,.78,.32,.83,.10,.08);part(toy210.armor,0,1.91,0,.84,.69,.70);part(toy210.dark,0,1.92,.37,.72,.21,.07);part(toy210.eye,0,1.93,.42,.30,.065,.05);for(let s of [-1,1]){part(toy210.armor,s*.55,1.25,0,.32,.68,.32,-wind*.85,s*.13);part(toy210.armor,s*.27,.34,walk*s,.32,.64,.34);}part(toy210.trim,.80,1.05,.18,.46,.12,.15,-wind);part(toy210.armor,.80,1.64+wind*.42,.18,.16,1.27,.12,-wind*1.0);}
 else if(k==='mage'){part(toy210.robe,0,.85,0,.75,1.48,.65);part(toy210.dark,0,1.77,0,.55,.55,.48);part(toy210.robe,0,2.38,0,.64,.92,.58);for(let s of [-1,1]){part(toy210.eye,s*.19,1.82,.43,.08,.10,.06);part(toy210.robe,s*.57,1.15+wind*.2,0,.24,.65,.25,-wind*.70,s*.22);}part(toy210.crystal,.79,1.88+wind*.25,.14,.20,.40,.20);}
 else {part(toy210.shade,0,1.06,0,.83,1.15,.64);part(toy210.dark,0,2.05,0,.68,.70,.60);part(toy210.crystal,0,1.35,.60,.24,.52,.18);for(let s of [-1,1]){part(toy210.eye,s*.24,2.17,.53,.11,.14,.075);part(toy210.smoke,s*.83,1.36+wind*.3,0,.31,.79,.35,-wind*.8,s*.30);part(toy210.crystal,s*.47,2.65,0,.18,.44,.18,0,s*.30);}for(let i=0;i<5;i++){let a=t*.8+i*TAU/5;part(toy210.smoke,Math.cos(a)*.93,.35+Math.sin(a*2)*.14,Math.sin(a)*.75,.24,.37,.23);}}
 if(boss&&k!=='final')part(toy210.crystal,0,1.3,.58,.17,.29,.15);
 if(d<13&&!boss){let b=mul(T(e.x,y+2.75*scale,e.z),RY(camYaw)),fill=e.hp/e.max210;draw(hpBack,mul(b,S(1.0,.10,.035)));draw(hpFill,mul(b,mul(T((1-fill)*.45,0,-.025),S(.9*fill,.065,.035))));}
}
function drawWarnings210(){for(let e of enemies){if(!enemyActive(e)||e.wind<=0||dist(e.x,e.z,player.x,player.z)>24)continue;let cfg=types210[e.kind210],pat=e.pattern210,y=floorAt(e.x,e.z)+.12;
 if(pat==='line'||pat==='bolt'){let len=pat==='bolt'?9:cfg.boss?11:6.5,width=pat==='bolt'?.7:cfg.boss?3.3:2.2;draw(line25,mul(T(e.x+Math.sin(e.yaw)*len/2,y,e.z+Math.cos(e.yaw)*len/2),mul(RY(e.yaw),S(width,.045,len))));}
 else if(pat==='curse'){let q=e.target210;draw(warning25,mul(T(q.x,floorAt(q.x,q.z)+.13,q.z),S(2.7)));}
 else for(let r of pat==='wave'?[3.2,9.8]:[cfg.boss?4.2:2.4])draw(warning25,mul(T(e.x,y,e.z),S(r)));}
 for(let p of shots210)draw(toy210.crystal,mul(T(p.x,floorAt(p.x,p.z)+.85,p.z),mul(RY(t*5),S(.19,.30,.19))),.6);
}
function hudBoss210(){let e=mode==='play'?bossFocus210():null,b=e||boss25,visible=mode==='play'&&(!!e||bossAvailable25()&&boss25.engaged);$('bossHUD25').style.display=visible?'block':'none';$('bossName210').textContent=e?types210[e.kind210].name:'ผู้พิทักษ์ป่า';$('bossFill25').style.width=(100*b.hp/(e?e.max210:b.max))+'%';$('bossPhase25').textContent='PHASE '+['','I','II','III'][e?phase210(e):b.hp<=15?2:1];}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a));html=html.replace(a,b,1)
 rep('ADVENTURE · v2.9.8 ADVANCED ANIMATION','ADVENTURE · v2.10 CURSED TOYS')
 rep('id="bossHUD25" class="glass">ผู้พิทักษ์ป่า ·','id="bossHUD25" class="glass"><span id="bossName210">ผู้พิทักษ์ป่า</span> ·')
 rep("const chestBox26=simple(cube,'93633d')",ENEMY_JS+"\nconst chestBox26=simple(cube,'93633d')")
 rep('hp:3,yaw:0,cd:0,flash:0,wind:0});}', 'hp:e.max210||3,yaw:0,cd:0,flash:0,wind:0,turn210:0,engaged210:false});clearAttack210();}')
 rep("function enemyActive(e){return e.hp>0&&", "function enemyActive(e){if(e.kind210==='final'&&(!finalReady210()||won))return false;return e.hp>0&&")
 # Preserve prior save indices; completed legacy saves never require replaying the new finale.
 rep('resetRPG27(s);restore26(s);','if(won&&final210.hp>0){final210.hp=0;defeated++;}resetRPG27(s);restore26(s);')
 rep("if(!won){ending29()}","if(!won&&final210.hp>0)toast('ปราบวิญญาณผู้ขโมยความทรงจำก่อนคืนผลึก');else if(!won){ending29()}")
 rep("if(loot26.includes(p.id))return true;if(p.final", "if(loot26.includes(p.id))return true;if(p.seal&&enemies.some(e=>types210[e.kind210]?.boss&&e.area26===area26&&e.hp>0)){toast('ปราบผู้เฝ้าตราก่อนเปิดหีบ');return true;}if(p.final")
 # Separate phase-11 AI; existing combo, spirit, dodge and guardian retained.
 a=html.index('for(const e of enemies){if(!enemyActive(e))continue;e.flash=');b=html.index('bossTick25(dt);',a)
 html=html[:a]+'tick210(dt);\n'+html[b:]
 rep("$('bossHUD25').style.display=mode==='play'&&bossAvailable25()&&boss25.engaged?'block':'none';$('bossFill25').style.width=boss25.hp/boss25.max*100+'%';$('bossPhase25').textContent=boss25.hp<=15?'PHASE II':'PHASE I';",'hudBoss210();')
 rep("if(bossAvailable25()&&boss25.engaged)return 'boss';", "if(bossFocus210()||bossAvailable25()&&boss25.engaged)return 'boss';")
 rep('let y=floorAt(e.x,e.z),d=dist(e.x,e.z,player.x,player.z),bob=',"let y=floorAt(e.x,e.z),d=dist(e.x,e.z,player.x,player.z);if(e.kind210!=='slime'){drawToy210(e,y,d);continue;}let bob=")
 rep('let fill=e.hp/3;', 'let fill=e.hp/(e.max210||3);')
 rep('drawEnemies();drawCombat25();','drawEnemies();drawCombat25();drawWarnings210();')
 rep('for(const m of enemies){m.x=m.sx;m.z=m.sz;m.wind=0;m.cd=0;}', 'for(const m of enemies){m.x=m.sx;m.z=m.sz;m.wind=0;m.cd=0;if(types210[m.kind210]?.boss&&m.hp>0)m.hp=m.max210;}clearAttack210();')
 rep('function enter26(id,x,z,announce=true){','function enter26(id,x,z,announce=true){clearAttack210();')
 rep('e.flash=.24;e.wind=0;e.cd=.8;','e.flash=.24;if(!types210[e.kind210]?.boss){e.wind=0;e.cd=.8;}')
 rep('if(canMove(nx,nz)){e.x=nx;e.z=nz;}hitEffects.push','if(!types210[e.kind210]?.boss&&canMove(nx,nz)){e.x=nx;e.z=nz;}hitEffects.push')
 rep("toast('ชนะศัตรู! ฟื้นพลัง +12');hud27();save();", "if(types210[e.kind210]?.boss){player.hp=Math.min(100,player.hp+18);spirit25=100;toast('ชนะ '+types210[e.kind210].name+'!');}else toast('ชนะศัตรู! ฟื้นพลัง +12');updateHUD();save();")
 # Main quest label: final is mandatory for new completion; old completed saves stay completed.
 rep('hud26();hud27();storyHUD29();}', "hud26();hud27();storyHUD29();if(area26==='main'&&!won&&finalReady210())$('questText').textContent=final210.hp>0?'ปราบวิญญาณผู้ขโมยความทรงจำที่วิหาร':'ใช้แท่นบูชาเพื่อคืนความทรงจำให้ปุยปุย';}")
 rep('window.__mickeyStatus=()=>',"window.__enemy210=()=>({area:area26,shots:shots210.length,finalReady:finalReady210(),enemies:enemies.map(e=>({id:e.id,kind:e.kind210,hp:e.hp,max:e.max210,phase:phase210(e),active:enemyActive(e),attack:e.pattern210,wind:e.wind}))});window.__mickeyStatus=()=>")
 html=html.replace('?v=2.9.4','?v=2.10').replace('?v=2.9.8','?v=2.10').replace("safe.searchParams.set('v','2.9.8')","safe.searchParams.set('v','2.10')").replace("revision:'2.9.4'","revision:'2.10'")
 return html

def build_v210(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v298.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v298-core','mickey-v210-core'),encoding='utf-8');print('v2.10 Cursed Toys: melee, line, ranged, mini bosses, three-phase finale and legacy saves',flush=True)
