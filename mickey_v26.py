from pathlib import Path

WORLD = r'''
// Phase 7: lazy regional geometry, exploration progression and persistent loot.
const regions26={main:{x:0,name:'หมู่บ้านและป่าเดิม'},grove:{x:160,name:'ป่าจันทร์เรืองแสง',w:30,l:30},cave:{x:320,name:'ถ้ำคริสตัลลับ',w:15,l:24},ruins:{x:480,name:'ดันเจียนวิหารสาบสูญ',w:21,l:27}};
let area26='main',visited26=['main'],loot26=[],runes26=[],gold26=0,near26=null,localChunks26={},walls26={grove:[],cave:[],ruins:[]};
const portals26=[
 {id:'toGrove',area:'main',x:0,z:20,to:'grove',tx:0,tz:-24,label:'ประตูสู่ป่าจันทร์',requires:'quest'},
 {id:'toMain',area:'grove',x:0,z:-27,to:'main',tx:0,tz:17,label:'กลับทุ่งหญ้าสีทอง'},
 {id:'toCave',area:'grove',x:-23,z:13,to:'cave',tx:0,tz:-19,label:'รอยแยกถ้ำลับ'},
 {id:'toGroveC',area:'cave',x:0,z:-22,to:'grove',tx:-20,tz:11,label:'กลับป่าจันทร์'},
 {id:'toRuins',area:'grove',x:22,z:23,to:'ruins',tx:0,tz:-23,label:'ประตูวิหารสาบสูญ',requires:'seals'},
 {id:'toGroveR',area:'ruins',x:0,z:-25,to:'grove',tx:19,tz:20,label:'กลับป่าจันทร์'}];
const chests26=[{id:'g1',area:'grove',x:-13,z:-8,gold:25},{id:'g2',area:'grove',x:14,z:9,gold:35},{id:'g3',area:'grove',x:0,z:24,gold:50,seal:true},{id:'c1',area:'cave',x:-9,z:-8,gold:40},{id:'c2',area:'cave',x:9,z:7,gold:50},{id:'c3',area:'cave',x:0,z:19,gold:80,seal:true},{id:'r1',area:'ruins',x:-13,z:3,gold:70},{id:'r2',area:'ruins',x:0,z:22,gold:150,final:true}];
const altars26=[{id:'rune1',area:'ruins',x:-14,z:-14},{id:'rune2',area:'ruins',x:14,z:-2},{id:'rune3',area:'ruins',x:-12,z:15}];
const absolute26=o=>regions26[o.area].x+o.x;
function sealed26(){return loot26.includes('g3')&&loot26.includes('c3')}
function regionAt26(x){for(let id of ['grove','cave','ruins'])if(Math.abs(x-regions26[id].x)<40)return id;return 'main'}
function height26(x,z){let id=regionAt26(x),lx=x-regions26[id].x;return id==='grove'?.22*Math.sin(lx*.13)*Math.sin(z*.16):0;}
function walkable26(x,z){let r=regions26[area26],lx=x-r.x;if(area26==='main')return null;if(Math.abs(lx)>r.w-1||Math.abs(z)>r.l-1)return false;if(walls26[area26].some(b=>Math.abs(lx-b.x)<b.w/2+.32&&Math.abs(z-b.z)<b.l/2+.32))return false;return !blockers.some(b=>dist(x,z,b.x,b.z)<b.r+.32);}
function makeRegion26(id){if(id==='main'||localChunks26[id])return;let r=regions26[id],v=[],ii=[],seed=2907+r.x;const rnd=()=>((seed=(seed*1664525+1013904223)>>>0)/4294967296);const put=(g,x,y,z,sx,sy,sz,c,ry=0,rx=0,rz=0)=>add(g,r.x+x,y,z,sx,sy,sz,c,ry,rx,rz,v,ii);const h=(x,z)=>height26(r.x+x,z);function wall(x,z,w,l,height,c){put(cube,x,height/2,z,w,height,l,c);walls26[id].push({x,z,w,l});}function pillar(x,z){put(cube,x,.22,z,1.7,.44,1.7,'697d81');put(cyl,x,.45,z,.46,3.1,.46,'859693');put(cube,x,3.6,z,1.35,.42,1.35,'a3b5ab');block(r.x+x,z,.7);}function gem(x,z,s){let y=h(x,z);put(diamond,x,y+s*.8,z,s*.34,s,s*.34,'70c6d2',rnd()*TAU);put(diamond,x+.4*s,y+s*.5,z+.25*s,s*.24,s*.65,s*.24,'a5dce0',rnd()*TAU);}
 // Terrain at two-unit spacing, colored stone tiles/path gradients.
 let nx=Math.ceil(r.w),nz=Math.ceil(r.l),o=v.length/9;for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){let x=-r.w+2*r.w*i/nx,z=-r.l+2*r.l*j/nz,y=h(x,z),c=col(id==='grove'?(Math.abs(x)<3?'b4af83':'497d63'):id==='cave'?'435f72':'7d9392');let f=.88+rnd()*.18;v.push(r.x+x,y,z,0,1,0,...c.map(a=>a*f));if(i<nx&&j<nz){let a=o+j*(nx+1)+i,b=a+nx+1;ii.push(a,b,a+1,b,b+1,a+1)}}
 if(id==='grove'){
  // Tall moonlit trees with open paths to all important locations.
  for(let i=0;i<95;i++){let x=(rnd()-.5)*57,z=(rnd()-.5)*57;if(Math.abs(x)<4||portals26.concat(chests26).some(p=>p.area===id&&dist(x,z,p.x,p.z)<5)||Math.abs(z-12)<3)continue;let y=h(x,z),s=3+rnd()*4;put(cyl,x,y,z,.25+s*.04,s*.70,.25+s*.04,'725d54');for(let j=0;j<3;j++){let a=rnd()*TAU;put(sph,x+Math.sin(a)*s*.19,y+s*(.65+j*.12),z+Math.cos(a)*s*.19,s*.36,s*.30,s*.32,['3e7769','598f77','8db18a'][j]);}block(r.x+x,z,.55);}
  for(let i=0;i<160;i++){let x=(rnd()-.5)*56,z=(rnd()-.5)*56;if(Math.abs(x)<3)continue;let y=h(x,z);put(petal,x,y+.10,z,.25,.09,.22,'779f69');if(i%3===0){put(cyl,x,y,z,.045,.28,.045,'628b67');put(petal,x,y+.28,z,.17,.10,.17,i%2?'a1dcd9':'e0a4e4');}}
  for(let i=0;i<18;i++){let a=i*TAU/18;put(sph,Math.cos(a)*29,.8,Math.sin(a)*29,2.2,1.7,2.2,'657c73',a);}
  // Rock arch at the secret cave, mossy columns at ruins entrance.
  for(let j of [-1,1]){put(sph,-23+j*2.0,1.4,13,1.8,2.5,1.5,'586d70');put(sph,-23+j*1.4,3.4,13,1.7,1.1,1.5,'72897b');pillar(22+j*2.2,23);}put(sph,-23,3.8,13,2.4,.8,1.5,'667b78');put(cube,22,3.95,23,5.7,.8,1.2,'91a599');
 }else if(id==='cave'){
  // Cave walls and ceiling rocks, offset openings through two natural barriers.
  wall(-15,0,1,48,5.8,'344955');wall(15,0,1,48,5.8,'344955');wall(0,24,30,1,5.5,'3d5360');wall(0,-24,30,1,5.5,'3d5360');wall(-5,-3,20,1.5,3.6,'4d6873');wall(5,12,20,1.5,3.6,'4d6873');
  for(let i=0;i<40;i++){let x=(rnd()-.5)*27,z=(rnd()-.5)*44;if(Math.abs(x)<3||portals26.concat(chests26).some(p=>p.area===id&&dist(x,z,p.x,p.z)<3))continue;gem(x,z,.55+rnd()*.9);if(i%4===0)put(cone,x,4.8,z,.65,1.9,.65,'59727b',0,PI,0);}
  for(let i=0;i<12;i++){let z=-21+i*3.8;put(sph,-14,3.8,z,2.6,2.3,3,'425967');put(sph,14,3.8,z,2.6,2.3,3,'425967');}
 }else{
  wall(-21,0,1,54,5,'546b70');wall(21,0,1,54,5,'546b70');wall(0,27,42,1,5,'546b70');wall(0,-27,42,1,5,'546b70');wall(-8,-8,26,1.5,3.4,'718487');wall(8,9,26,1.5,3.4,'718487');
  for(let j=0;j<7;j++)for(let side of [-1,1])pillar(side*18,-21+j*7);for(let j=0;j<5;j++)put(cube,0,.025,-20+j*9,6,.05,7,'9bad9f');for(let side of [-1,1])pillar(side*3,21);put(cube,0,3.9,21,8,.65,1.4,'95a8a1');
  for(let p of altars26){put(cyl,p.x,0,p.z,.8,.65,.8,'728d8e');put(cube,p.x,.8,p.z,1.4,.26,1.4,'b1bcb0');}
 }
 let chunks=chunkWorld24(v,ii,false);for(let c of chunks){c.area26=id;c.enabled=false;c.mesh.setEnabled(false);}localChunks26[id]=chunks;worldChunks24.push(...chunks);
}
function resetWorld26(s){let w=s?.expansion26;area26='main';visited26=['main',...['grove','cave','ruins'].filter(id=>w?.visited?.includes(id))];loot26=chests26.filter(p=>w?.loot?.includes(p.id)).map(p=>p.id);runes26=altars26.filter(p=>w?.runes?.includes(p.id)).map(p=>p.id);gold26=chests26.filter(p=>loot26.includes(p.id)).reduce((n,p)=>n+p.gold,0);near26=null;shadowClock24=1;scene.fogDensity=.014;sunLight.intensity=2.55;hemi.intensity=.95;scene.fogColor=new B.Color3(.61,.76,.78);}
function enter26(id,x,z,announce=true){if(!regions26[id])return;makeRegion26(id);area26=id;if(!visited26.includes(id))visited26.push(id);let r=regions26[id];player.x=r.x+x;player.z=z;if(!canMove(player.x,player.z)){player.x=r.x;player.z=id==='main'?17:id==='grove'?-24:id==='cave'?-19:-23;}player.y=floorAt(player.x,player.z);player.vy=0;camYaw=player.yaw=0;eye=[player.x,player.y+4,player.z-7];at=[player.x,player.y+1.45,player.z];near26=null;near='';attackTime=0;combo25=comboWindow25=dodge25=skillPose25=0;buffer25=false;hitEffects=[];fx25=[];boss25.engaged=false;boss25.wind=0;clearInput();shadowClock24=1;mapClock24=1;invuln=Math.max(invuln,1.1);scene.fogDensity=id==='cave'?.030:id==='ruins'?.023:.014;sunLight.intensity=id==='cave'?1.25:id==='ruins'?1.85:2.55;hemi.intensity=id==='cave'?.72:.95;scene.fogColor=id==='cave'?new B.Color3(.23,.35,.43):id==='ruins'?new B.Color3(.43,.56,.57):new B.Color3(.61,.76,.78);if(announce){toast('เข้าสู่ '+r.name);pickupSfx();save();}updateHUD();}
function restore26(s){let w=s?.expansion26;if(quest<1||!w||!regions26[w.area]||w.area==='main')return;if(w.area==='ruins'&&!sealed26())return;let r=regions26[w.area],x=Number(w.x),z=Number(w.z);enter26(w.area,Number.isFinite(x)?clamp(x,-r.w+1,r.w-1):0,Number.isFinite(z)?clamp(z,-r.l+1,r.l-1):-19,false);}
function updateExplore26(){near26=null;let all=[...portals26,...chests26.filter(c=>!loot26.includes(c.id)),...altars26.filter(p=>!runes26.includes(p.id))];let closest=3.1;for(let p of all){if(p.area!==area26)continue;let d=dist(player.x,player.z,absolute26(p),p.z);if(d<closest){near26=p;closest=d;}}if(near26){near='expansion';$('prompt').style.display='block';$('prompt').textContent='E · '+(near26.label|| (near26.id.startsWith('rune')?'เปิดใช้งานอักขระ':'เปิดหีบสมบัติ'));}if(area26!=='main'){let zone=regions26[area26].name;$('zone').dataset.name=zone;$('zone').innerHTML='<span>YOU ARE HERE</span>'+zone;}}
function interact26(){let p=near26;if(!p)return false;if(p.to){if(p.requires==='quest'&&quest<1){toast('คุยกับปุยปุยเพื่อรับภารกิจก่อน');return true;}if(p.requires==='seals'&&!sealed26()){toast('ต้องหาตราแห่งป่าและตราในถ้ำลับก่อน');return true;}enter26(p.to,p.tx,p.tz);return true;}if(p.id.startsWith('rune')){if(!runes26.includes(p.id)){runes26.push(p.id);pickupSfx();toast('เปิดอักขระ '+runes26.length+'/3');updateHUD();save();}return true;}if(loot26.includes(p.id))return true;if(p.final&&(runes26.length<3||enemies.some(e=>e.area26==='ruins'&&e.hp>0))){toast('เปิดอักขระทั้ง 3 และกำจัดศัตรูในวิหารก่อน');return true;}loot26.push(p.id);gold26+=p.gold;spirit25=Math.min(100,spirit25+25);player.hp=Math.min(100,player.hp+15);pickupSfx();if(p.final){toast('พบสมบัติวิหารสาบสูญ! +'+p.gold+' ทอง');dialog('มิกกี้','ผู้สำรวจแห่งป่าจันทร์','พบสมบัติวิหารแล้ว! สำรวจหีบที่เหลือหรือเดินทางกลับได้ตามต้องการ');}else toast('สมบัติ +'+p.gold+' ทอง'+(p.seal?' · ได้รับตราโบราณ':''));updateHUD();updateCombatHUD();save();return true;}
const chestBox26=simple(cube,'93633d'),chestTrim26=simple(cube,'e2bd66'),portalRing26=simple(torus(1,.055,40,8),'81e7de'),runeGem26=simple(diamond,'7ae6ec');
function drawExplore26(){for(let p of portals26){if(p.area!==area26||dist(player.x,player.z,absolute26(p),p.z)>55)continue;let x=absolute26(p),y=floorAt(x,p.z),locked=p.requires==='quest'&&quest<1||p.requires==='seals'&&!sealed26();draw(portalRing26,mul(T(x,y+1.45,p.z),mul(RX(PI/2),S(1.35))),.5);draw(locked?warning25:runeGem26,mul(T(x,y+3.05+Math.sin(t*2)*.12,p.z),mul(RY(t),S(.25,.45,.25))),.5);}
 for(let p of chests26){if(p.area!==area26||dist(player.x,player.z,absolute26(p),p.z)>45)continue;let x=absolute26(p),y=floorAt(x,p.z),open=loot26.includes(p.id);draw(chestBox26,mul(T(x,y+.28,p.z),S(1.05,.52,.68)));draw(chestTrim26,mul(T(x,y+.54,p.z),mul(RX(open?-.85:0),S(1.10,.16,.72))));for(let dx of [-.35,.35])draw(chestTrim26,mul(T(x+dx,y+.29,p.z+.35),S(.09,.52,.045)));if(!open)draw(runeGem26,mul(T(x,y+1.05+Math.sin(t*2+p.x)*.12,p.z),mul(RY(t*1.4),S(.15,.26,.15))),.65);}
 for(let p of altars26){if(p.area!==area26)continue;let x=absolute26(p),y=floorAt(x,p.z);draw(runes26.includes(p.id)?runeGem26:chestTrim26,mul(T(x,y+1.35,p.z),mul(RY(t),S(.24,.43,.24))),.5);}}
function hud26(){let el=$('explore26');el.textContent='สมบัติ '+loot26.length+'/8 · ทอง '+gold26+' · ตรา '+(Number(loot26.includes('g3'))+Number(loot26.includes('c3')))+'/2';if(area26!=='main')$('questText').textContent=area26==='ruins'?'เปิดอักขระ '+runes26.length+'/3 · กำจัดผู้เฝ้าวิหาร · เปิดหีบสุดท้าย':area26==='cave'?'สำรวจถ้ำลับและค้นหาตราโบราณ':'สำรวจป่าจันทร์ ค้นหาถ้ำลับและตราโบราณ';}
function mapExplore26(){let r=regions26[area26],w=180,h=180,mx=x=>(x-r.x+r.w)/(r.w*2)*w,mz=z=>h-(z+r.l)/(r.l*2)*h;mc.fillStyle=area26==='grove'?'#2b5149':'#344d59';mc.fillRect(0,0,w,h);mc.fillStyle='#728d90';for(let b of walls26[area26])mc.fillRect(mx(r.x+b.x-b.w/2),mz(b.z+b.l/2),b.w/(r.w*2)*w,b.l/(r.l*2)*h);for(let p of portals26.filter(p=>p.area===area26)){// the hidden cave appears only when close or discovered
 if(p.id==='toCave'&&!visited26.includes('cave')&&dist(player.x,player.z,absolute26(p),p.z)>12)continue;mc.fillStyle='#86ece3';mc.fillRect(mx(absolute26(p))-3,mz(p.z)-3,6,6);}for(let p of chests26.filter(p=>p.area===area26&&!loot26.includes(p.id))){if(dist(player.x,player.z,absolute26(p),p.z)>16)continue;mc.fillStyle='#f4c66a';mc.fillRect(mx(absolute26(p))-2,mz(p.z)-2,4,4);}for(let p of altars26.filter(p=>p.area===area26)){mc.fillStyle=runes26.includes(p.id)?'#83e9bc':'#c4acd9';mc.fillRect(mx(absolute26(p))-2,mz(p.z)-2,4,4);}mc.fillStyle='#ff987f';for(let e of enemies)if(enemyActive(e))mc.fillRect(mx(e.x)-2,mz(e.z)-2,4,4);mc.save();mc.translate(mx(player.x),mz(player.z));mc.rotate(player.yaw);mc.fillStyle='#fff';mc.beginPath();mc.moveTo(0,-6);mc.lineTo(4,4);mc.lineTo(-4,4);mc.closePath();mc.fill();mc.restore();}
'''

def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:90],html.count(a))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.5.2 SPIRIT COMBAT','ADVENTURE · v2.6 LOST REALMS')
    rep('?v=2.5.2&backend=webgl','?v=2.6&backend=webgl')
    rep('?v=2.5.2&amp;character=classic','?v=2.6&amp;character=classic')
    rep("safe.searchParams.set('v','2.5.2')", "safe.searchParams.set('v','2.6')")
    rep('>กลับ v2.4</a>','>กลับ v2.4</a><a class="legacy-link" href="./v252.html">กลับ v2.5.2</a>')
    rep('</style></head>','#explore26{font-size:10px;color:#ffe1a1;margin-top:3px;white-space:nowrap}</style></head>')
    rep('<div id="fps24"','<div id="explore26">สมบัติ 0/8 · ทอง 0 · ตรา 0/2</div><div id="fps24"')
    # Region declarations need to exist before original terrain invokes ground(), but new meshes require geometry primitives.
    rep('function ground(x,z){if(z>59)', 'function ground(x,z){if(x>100)return height26(x,z);if(z>59)')
    # World initialization after geometry and existing combat definitions, before first HUD/update.
    rep('function drawEnemies(){', WORLD+'\nfunction drawEnemies(){')
    rep('function canMove(x,z){if(x<-54', 'function canMove(x,z){if(area26!==\'main\')return walkable26(x,z);if(x<-54')
    rep('function enemyActive(e){return e.hp>0&&(e.id<6?quest>=1:quest>=2)}',"function enemyActive(e){return e.hp>0&&(e.area26?e.area26===area26:area26==='main'&&(e.id<6?quest>=1:quest>=2))}")
    rep('function bossAvailable25(){return quest>=2&&!boss25.dead;}',"function bossAvailable25(){return area26==='main'&&quest>=2&&!boss25.dead;}")
    # Append new enemies only after region declarations; stable index order for legacy saves.
    rep('const chestBox26=',"for(let [area,x,z] of [['grove',-10,3],['grove',10,19],['grove',-17,19],['cave',8,-8],['cave',-8,15],['ruins',12,-15],['ruins',-12,3],['ruins',7,18]]){let gx=regions26[area].x+x,id=enemies.length;enemies.push({id,area26:area,sx:gx,sz:z,x:gx,z,hp:3,yaw:0,cd:0,flash:0,wind:0,phase:id*1.7});}\nconst chestBox26=")
    rep('JSON.stringify({v:1,x:player.x,z:player.z,yaw:',"JSON.stringify({v:1,x:area26==='main'?player.x:0,z:area26==='main'?player.z:17,expansion26:{area:area26,x:player.x-regions26[area26].x,z:player.z,visited:visited26,loot:loot26,runes:runes26},yaw:")
    rep('function load(s){reset25(s);','function load(s){resetWorld26(s);reset25(s);')
    rep('if(s.enemies?.[i]){e.hp=0;defeated++}});updateHUD();updateCombatHUD()}','if(s.enemies?.[i]){e.hp=0;defeated++}});restore26(s);updateHUD();updateCombatHUD()}')
    rep('function begin(resume=false){reset25();','function begin(resume=false){resetWorld26(null);reset25();')
    rep("function interact(){if(mode!=='play')return;if(near==='pui')", "function interact(){if(mode!=='play')return;if(near==='expansion'&&interact26())return;if(near==='pui')")
    rep("'ชนะผู้พิทักษ์ป่าก่อนเข้าวิหาร';}","'ชนะผู้พิทักษ์ป่าก่อนเข้าวิหาร';hud26();}")
    rep('let d=chunkDistance24(c,player.x,player.z),enabled=!c.detail||d<limit+(c.enabled?5:0);',"let d=chunkDistance24(c,player.x,player.z),enabled=(c.area26||'main')===area26&&(!c.detail||d<limit+(c.enabled?5:0));")
    rep('clearInput();toast(\'ปุยปุยพามิกกี้กลับหมู่บ้านแล้ว\');',"if(area26!=='main')enter26('main',0,-19,false);clearInput();toast('ปุยปุยพามิกกี้กลับหมู่บ้านแล้ว');")
    rep('saving+=dt;combat(dt);','updateExplore26();saving+=dt;combat(dt);')
    rep('function minimap(){let w=180',"function minimap(){if(area26!=='main'){mapExplore26();return;}let w=180")
    rep("let [gx,gz]=quest===0?", "mc.fillStyle='#86ece3';mc.fillRect(mx(0)-3,mz(20)-3,6,6);let [gx,gz]=quest===0?")
    rep('drawEnemies();drawCombat25();magicFX();','drawEnemies();drawCombat25();drawExplore26();magicFX();')
    rep('draw(npcMesh,mul(T(npcX',"if(area26==='main'){draw(npcMesh,mul(T(npcX")
    rep('mapClock24+=dt;if(mapClock24>=.12)', '}mapClock24+=dt;if(mapClock24>=.12)')
    rep('[wave25,"crystal"]]','[wave25,"crystal"],[portalRing26,"crystal"],[runeGem26,"crystal"],[chestTrim26,"gold"]]')
    rep('combat25:{combo:combo25', 'expansion26:{area:area26,visited:visited26.slice(),loot:loot26.slice(),runes:runes26.slice(),gold:gold26,seals:sealed26(),built:Object.keys(localChunks26)},combat25:{combo:combo25')
    return html

def build_v26(out):
    p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v252.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');print('v2.6 Lost Realms: 3 lazy regions, 8 treasures, 3 runes and expansion saves',flush=True)
