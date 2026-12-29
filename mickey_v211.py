from pathlib import Path

WORLD_JS=r'''
// Phase 12: six optional realms, persistent memories, checkpoints and a travel journal.
const realms211={
 living:{x:960,w:18,l:23,name:'ห้องนั่งเล่น',hint:'สำรวจโซฟา ชั้นหนังสือ และมุมของเล่น',reward:35,story:'รอยยิ้มบนโซฟา',color:'b89d87'},
 kitchen:{x:1120,w:16,l:20,name:'ห้องครัว',hint:'ตามหาขนมวงที่ซ่อนอยู่ 3 ชิ้น',reward:40,story:'ขนมวงที่แบ่งกัน',color:'d6c8b1'},
 garden:{x:1280,w:24,l:26,name:'สวนหลังบ้าน',hint:'ปราบผู้เฝ้าสวนก่อนเปิดความทรงจำ',reward:60,story:'วันที่วิ่งเล่นในสวน',color:'83a276'},
 mushroom:{x:1440,w:26,l:28,name:'ป่าเห็ดเรืองแสง',hint:'เปิดโคมเห็ดตามลำดับ ฟ้า → ชมพู → ทอง',reward:65,story:'แสงนำทางในความมืด',color:'637f88'},
 ice:{x:1600,w:24,l:28,name:'อาณาจักรน้ำแข็ง',hint:'เก็บผลึกน้ำแข็ง 3 ชิ้น ระวังพื้นลื่น',reward:75,story:'อ้อมกอดในวันที่หนาว',color:'b4d5e2'},
 castle:{x:1760,w:22,l:29,name:'ปราสาทวิญญาณร้าย',hint:'ปราบอัศวินและค้นหาบันทึกต้องสาป',reward:100,story:'คำสัญญาว่าจะไม่ทิ้งกัน',color:'756b86'}
};
const house211=['bedroom','living','kitchen','garden'],new211=Object.keys(realms211),homeAllowed211=()=>story29.stage===1||story29.stage===5;
const checkpoints211={main:[0,-17],grove:[0,-24],cave:[0,-19],ruins:[0,-23],bedroom:[0,-10],living:[0,-19],kitchen:[0,-16],garden:[0,-22],mushroom:[0,-24],ice:[0,-24],castle:[0,-25]};
const memories211=[
 ['living',-8,-4,'เบาะคู่ใจ'],['living',9,0,'หนังสือนิทาน'],['living',0,13,'ของเล่นชิ้นแรก'],
 ['kitchen',-8,-6,'ขนมวงชิ้นที่ 1'],['kitchen',8,2,'ขนมวงชิ้นที่ 2'],['kitchen',0,12,'ขนมวงชิ้นที่ 3'],
 ['garden',-11,-8,'ดอกไม้ของปุยปุย'],['garden',11,3,'รอยเท้าคู่'],['garden',0,17,'เมล็ดแห่งความสุข'],
 ['mushroom',-12,-8,'โคมสีฟ้า'],['mushroom',13,2,'โคมสีชมพู'],['mushroom',0,18,'โคมสีทอง'],
 ['ice',-12,-8,'ผลึกเกล็ดหิมะ'],['ice',12,3,'ผลึกน้ำแข็ง'],['ice',0,18,'ผลึกแสงอุ่น'],
 ['castle',-11,-9,'บันทึกผู้เฝ้าประตู'],['castle',11,4,'บันทึกแห่งคำสาป'],['castle',0,19,'บันทึกความทรงจำ']
].map(([area,x,z,label],i)=>({id:'memory211-'+i,area,x,z,label,index:i%3}));
let journal211={mem:[],waypoints:[],rest:null},near211=null,iceVX211=0,iceVZ211=0;
for(let id of new211){regions26[id]=realms211[id];walls26[id]=[];}
function addPortal211(id,area,x,z,to,tx,tz,label,gate=''){portals26.push({id:'p211-'+id,area,x,z,to,tx,tz,label,gate211:gate});}
addPortal211('living','bedroom',0,-15,'living',0,-19,'ไปห้องนั่งเล่น','house');
addPortal211('bed','living',0,-21,'bedroom',0,-12,'กลับห้องนอน','house');
addPortal211('kitchen','living',0,20,'kitchen',0,-16,'ไปห้องครัว','house');
addPortal211('living2','kitchen',0,-18,'living',0,17,'กลับห้องนั่งเล่น','house');
addPortal211('garden','kitchen',0,17,'garden',0,-22,'ออกสวนหลังบ้าน','house');
addPortal211('kitchen2','garden',0,-24,'kitchen',0,14,'กลับห้องครัว','house');
addPortal211('mushroom','grove',-8,-24,'mushroom',0,-24,'ประตูป่าเห็ด','quest');
addPortal211('grove','mushroom',0,-26,'grove',-8,-21,'กลับป่าจันทร์');
addPortal211('ice','mushroom',0,25,'ice',0,-24,'ประตูอาณาจักรน้ำแข็ง','mushroom');
addPortal211('mushroom2','ice',0,-26,'mushroom',0,22,'กลับป่าเห็ด');
addPortal211('castle','ice',0,25,'castle',0,-25,'ประตูปราสาทวิญญาณ','castle');
addPortal211('ice2','castle',0,-27,'ice',0,22,'กลับอาณาจักรน้ำแข็ง');
for(let [area,x,z,gold] of [['living',-13,17,20],['kitchen',12,14,25],['garden',16,19,40],['mushroom',17,20,45],['ice',-17,20,55],['castle',15,23,80]])chests26.push({id:'treasure211-'+area,area,x,z,gold,requires211:area});
function complete211(id){return memories211.filter(m=>m.area===id).every(m=>journal211.mem.includes(m.id));}
function unlocked211(p){switch(p.gate211){case 'house':return homeAllowed211();case 'quest':return quest>=1;case 'mushroom':return complete211('mushroom');case 'castle':return won&&complete211('ice');default:return true;}}
function why211(p){return p.gate211==='house'?'สำรวจบ้านได้ก่อนเกิดเหตุหรือหลังจบเรื่อง':p.gate211==='mushroom'?'เปิดโคมเห็ดทั้ง 3 ก่อน':p.gate211==='castle'?'คืนความทรงจำให้ปุยปุยและเก็บผลึกน้ำแข็งให้ครบก่อน':'รับภารกิจหลักก่อน';}
function bonusGold211(){return new211.reduce((n,id)=>n+(complete211(id)?realms211[id].reward:0),0);}
function resetJournal211(s){let j=s?.journal211||{},mem=Array.isArray(j.mem)?j.mem:[],wp=Array.isArray(j.waypoints)?j.waypoints:[];journal211={mem:memories211.filter(m=>mem.includes(m.id)).map(m=>m.id),waypoints:Object.keys(checkpoints211).filter(id=>wp.includes(id)),rest:null};if(journal211.waypoints.includes(j.rest))journal211.rest=j.rest;near211=null;iceVX211=iceVZ211=0;}
function realmHeight211(id,x,z){if(id==='living'){// broad toy-step podium; traversable from any edge in small increments
 let d=Math.max(Math.abs(x),Math.abs(z-13));return d<=2?.90:d<=3.2?.60:d<=4.4?.30:0;}
 if(id==='garden')return .14*Math.sin(x*.18)*Math.sin(z*.15);if(id==='mushroom')return .14*Math.cos(x*.15)*Math.sin(z*.16);return 0;}
function buildRealm211(id){let r=realms211[id],v=[],ii=[],seed=r.x+211;let rnd=()=>((seed=(1664525*seed+1013904223)>>>0)/4294967296),put=(g,x,y,z,sx,sy,sz,c,ry=0,rx=0,rz=0)=>add(g,r.x+x,y,z,sx,sy,sz,c,ry,rx,rz,v,ii),box=(x,y,z,sx,sy,sz,c)=>put(cube,x,y,z,sx,sy,sz,c),h=(x,z)=>realmHeight211(id,x,z),solid=(x,z,w,l,height,c)=>{box(x,height/2,z,w,height,l,c);walls26[id].push({x,z,w,l});};
 const important=[...portals26,...chests26,...memories211,{area:id,x:checkpoints211[id][0],z:checkpoints211[id][1]}].filter(p=>p.area===id),clear=(x,z,margin=4)=>Math.abs(x)>4&&!important.some(p=>Math.hypot(x-p.x,z-p.z)<margin);
 let nx=Math.ceil(r.w),nz=Math.ceil(r.l),o=v.length/9;for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){let x=-r.w+2*r.w*i/nx,z=-r.l+2*r.l*j/nz,y=id==='living'?0:h(x,z),c=col(r.color),f=.96+rnd()*.07;v.push(r.x+x,y,z,0,1,0,...c.map(n=>n*f));if(i<nx&&j<nz){let a=o+j*(nx+1)+i,b=a+nx+1;ii.push(a,b,a+1,b,b+1,a+1);}}
 if(id==='living'||id==='kitchen'){for(let side of [-1,1])solid(side*(r.w+.2),0,.5,r.l*2,10,'ded3bf');solid(0,r.l+.2,r.w*2,.5,10,'d6c8b7');for(let x=-r.w+1;x<r.w;x+=2)box(x,-.016,0,.025,.035,r.l*2,'ac947d');}
 if(id==='living'){
  solid(-12,4,7,14,2.8,'9d897e');box(-12,3.0,4,7,.9,14,'c3b0a0');box(-15,4.8,4,1.5,3.6,14,'ad9789');for(let z of [-1,8])box(-12,3.65,z,4,1.0,4,'d5b6a2');
  solid(13,7,4,13,7,'987c60');for(let z=2;z<13;z+=2)for(let y of [2,4.5])box(10.85,y,z,.5,1.65,1.1,['b68f79','7e9ca4','b2ab80'][Math.floor(rnd()*3)]);
  box(0,.012,0,11,.025,15,'b6adb8');for(let z=-6;z<=6;z+=3)box(0,.03,z,10,.02,.15,'d7cdd8');for(let [w,y] of [[8.8,.3],[6.4,.6],[4,.9]])box(0,y/2,13,w,y,w,'a8886c');
  solid(11,-10,5,4,2.5,'987e64');box(11,2.65,-10,5.4,.35,4.4,'cfb18e');
 }else if(id==='kitchen'){
  solid(-12,3,5,17,5,'b5a18c');box(-12,5.2,3,5.5,.4,17.4,'d4d2c6');solid(12,-7,5,10,7,'c9d4d4');box(12,3,-12.1,4.6,.12,.14,'78898b');solid(12,10,5,6,4,'a7886c');box(12,4.2,10,5.3,.4,6.4,'e0d6bd');
  for(let z=-18;z<20;z+=4)box(0,.012,z,30,.025,.045,'b4aea0');for(let z=-4;z<5;z+=4)put(cyl,-12,5.4,z,.9,.8,.9,'e6d9c3');
 }else if(id==='garden'){
  for(let side of [-1,1])for(let z=-24;z<26;z+=3){box(side*23,.9,z,.45,1.8,.7,'b1a28b');box(side*23,1.1,z,.25,.18,3.1,'b1a28b');}
  for(let i=0;i<32;i++){let x=(rnd()-.5)*43,z=(rnd()-.5)*46;if(!clear(x,z,4.5))continue;put(cyl,x,h(x,z),z,.28,3.5,.28,'8c745a');put(sph,x,h(x,z)+3.6,z,1.9,2.0,1.9,'6b9471');walls26[id].push({x,z,w:.85,l:.85});}
  for(let i=0;i<75;i++){let x=(rnd()-.5)*44,z=(rnd()-.5)*46;if(!clear(x,z,2))continue;put(cyl,x,h(x,z),z,.05,.42,.05,'77925c');put(sph,x,h(x,z)+.45,z,.20,.13,.20,['dca1b4','e5cc8c','bbadc9'][i%3]);}
 }else if(id==='mushroom'){
  for(let i=0;i<46;i++){let x=(rnd()-.5)*47,z=(rnd()-.5)*50;if(!clear(x,z,4))continue;let s=1.3+rnd()*2.7;put(cyl,x,h(x,z),z,.22*s,s,.22*s,'c8b6bc');put(sph,x,h(x,z)+s,z,.69*s,.34*s,.69*s,['77b8be','c58bb0','b0a0d7'][i%3]);walls26[id].push({x,z,w:s*.45,l:s*.45});for(let j=0;j<3;j++)put(sph,x+Math.cos(j*TAU/3)*s*.38,h(x,z)+s*1.25,z+Math.sin(j*TAU/3)*s*.38,.12*s,.06*s,.12*s,'d6e4d9');}
 }else if(id==='ice'){
  for(let i=0;i<32;i++){let x=(rnd()-.5)*43,z=(rnd()-.5)*50;if(!clear(x,z,4.5))continue;let s=1+rnd()*2.6;put(diamond,x,s*.72,z,s*.37,s,s*.37,['a6cde3','c6e2ec','8db4d2'][i%3],rnd()*TAU);walls26[id].push({x,z,w:s*.60,l:s*.60});}
  for(let side of [-1,1]){solid(side*20,13,3,14,4,'b6d7e4');for(let z of [8,15,20])put(cone,side*20,4,z,1.7,2.8,1.7,'cde5ec');}box(0,5.2,24,8,.7,1,'bedbe8');for(let side of [-1,1])solid(side*4.7,24,2,2,5,'bad8e5');
 }else if(id==='castle'){
  solid(-21,0,1,58,6,'635d75');solid(21,0,1,58,6,'635d75');solid(0,28,42,1,7,'655b74');for(let s of [-1,1])for(let z of [-19,-6,7,20]){solid(s*17,z,2.2,2.2,5,'898097');box(s*17,5.1,z,2.6,.35,2.6,'a099ac');put(diamond,s*17,5.7,z,.33,.7,.33,'b69ecf');}
  solid(-11,-2,16,1,3.5,'82768e');solid(11,11,16,1,3.5,'82768e');for(let z=-22;z<25;z+=4)box(0,.025,z,5,.04,3.8,'9686a6');for(let s of [-1,1])solid(s*4.5,24,2,2,5.5,'8a7897');box(0,5.5,24,11,.7,1.8,'a28cb0');
 }
 let chunks=chunkWorld24(v,ii,false);for(let c of chunks){c.area26=id;c.enabled=false;c.mesh.setEnabled(false);}localChunks26[id]=chunks;worldChunks24.push(...chunks);
}
function evict211(id){if(!realms211[id]||!localChunks26[id])return;for(let c of localChunks26[id]){if(c.casts)shadows?.removeShadowCaster(c.mesh,false);c.mesh.dispose();let i=worldChunks24.indexOf(c);if(i>=0)worldChunks24.splice(i,1);}delete localChunks26[id];walls26[id]=[];}
function candidates211(){let a=memories211.filter(m=>m.area===area26&&!journal211.mem.includes(m.id)).map(m=>({...m,type:'memory'}));let cp=checkpoints211[area26];if(cp)a.push({area:area26,x:cp[0],z:cp[1],label:'พัก / จุดเดินทางด่วน',type:'rest'});if(area26==='bedroom')a.push(...portals26.filter(p=>p.area===area26&&p.gate211).map(p=>({...p,type:'portal'})));return a;}
function update211(){near211=null;let best=near==='expansion'&&near26?Math.min(2.8,dist(player.x,player.z,absolute26(near26),near26.z)):2.8;for(let p of candidates211()){let d=dist(player.x,player.z,absolute26(p),p.z);if(d<best){best=d;near211=p;}}if(near211){near='world211';$('prompt').style.display='block';$('prompt').textContent='E · '+near211.label;}return !!near211;}
function danger211(){return attackTime>0||dodge25>0||bossAvailable25()&&boss25.engaged||enemies.some(e=>enemyActive(e)&&dist(e.x,e.z,player.x,player.z)<9);}
function interact211(){let p=near211;if(!p||p.area!==area26||dist(player.x,player.z,absolute26(p),p.z)>3)return false;
 if(p.type==='portal'){if(!unlocked211(p)){toast(why211(p));return true;}enter26(p.to,p.tx,p.tz);return true;}
 if(p.type==='rest'){if(danger211()){toast('กำจัดศัตรูใกล้จุดพักก่อน');return true;}if(!journal211.waypoints.includes(area26))journal211.waypoints.push(area26);journal211.rest=area26;player.hp=player.energy=100;spirit25=Math.max(spirit25,50);save();updateHUD();updateCombatHUD();openJournal211();return true;}
 if(journal211.mem.includes(p.id))return true;
 if(p.area==='mushroom'&&memories211.filter(m=>m.area===p.area&&m.index<p.index).some(m=>!journal211.mem.includes(m.id))){toast('เปิดโคมสีฟ้า → ชมพู → ทอง ตามลำดับ');return true;}
 if(['garden','castle'].includes(p.area)&&p.index===2&&enemies.some(e=>e.area26===p.area&&e.hp>0)){toast('ปราบศัตรูในพื้นที่ให้หมดก่อน');return true;}
 journal211.mem.push(p.id);pickupSfx();if(complete211(p.area)){dialog('สมุดความทรงจำ',realms211[p.area].story,'เก็บความทรงจำครบ 3 ชิ้น · ได้รับ '+realms211[p.area].reward+' ทอง และปลดล็อกหีบลับ');}else toast('บันทึกความทรงจำ '+p.label);updateHUD();save();return true;
}
function travelAllowed211(id){if(!journal211.waypoints.includes(id)||!checkpoints211[id])return false;let h=house211.includes(id),here=house211.includes(area26);if(h&&!homeAllowed211())return false;if(h!==here&&!won)return false;if(!h&&story29.stage<4)return false;if(id==='ice'&&!complete211('mushroom')||id==='castle'&&(!won||!complete211('ice'))||id==='ruins'&&!sealed26())return false;return true;}
function openJournal211(){if(mode!=='play')return;clearInput();mode='journal211';overlay('journal211',true);let rows=$('journalRows211');rows.replaceChildren();let addRow=(title,desc,action=null)=>{let row=document.createElement('div');row.className='rpgRow27';let text=document.createElement('div'),b=document.createElement('b'),small=document.createElement('small');b.textContent=title;small.textContent=desc;text.append(b,small);row.appendChild(text);if(action){let btn=document.createElement('button');btn.textContent='เดินทาง';btn.disabled=danger211();btn.onclick=action;row.appendChild(btn);}rows.appendChild(row);};$('journalCount211').textContent=journal211.mem.length+'/18 · '+new211.filter(complete211).length+'/6 บท';for(let id of new211){let found=memories211.filter(m=>m.area===id&&journal211.mem.includes(m.id));addRow((complete211(id)?'✓ ':'')+realms211[id].name+' · '+found.length+'/3',complete211(id)?realms211[id].story:realms211[id].hint);if(found.length)addRow('บันทึก',found.map(m=>m.label).join(' · '));}for(let id of journal211.waypoints)addRow('จุดพัก · '+regions26[id].name,travelAllowed211(id)?'เปิดใช้งานแล้ว':'ยังเดินทางไม่ได้ในช่วงเนื้อเรื่องนี้',travelAllowed211(id)&&id!==area26?()=>{if(danger211()||!travelAllowed211(id))return;closeJournal211();enter26(id,...checkpoints211[id]);}:null);}
function closeJournal211(){if(mode!=='journal211')return;overlay('journal211',false);mode='play';clearInput();}
const memMesh211=simple(diamond,'f3cc85'),mushColors211=['7ed6e2','df92c4','f5cd79'].map(c=>simple(diamond,c)),restMesh211=simple(torus(1,.065,32,8),'9dd7cb');
function draw211(){for(let p of candidates211()){if(p.type==='portal')continue;let x=absolute26(p),y=floorAt(x,p.z);if(p.type==='rest'){draw(restMesh211,mul(T(x,y+.14,p.z),S(.95)),.45);draw(runeGem26,mul(T(x,y+.65,p.z),S(.18,.42,.18)),.55);}else{let m=p.area==='kitchen'?ringMesh:p.area==='mushroom'?mushColors211[p.index]:memMesh211;draw(m,mul(T(x,y+1.1+Math.sin(t*2+p.index)*.12,p.z),mul(RY(t),S(.42))),.6);}}}
function map211(){let r=regions26[area26];for(let p of candidates211()){let x=area26==='main'?(p.x+56)/112*180:(p.x+r.w)/(2*r.w)*180,y=area26==='main'?180-(p.z+36)/130*180:180-(p.z+r.l)/(2*r.l)*180;mc.fillStyle=p.type==='rest'?'#95f4dc':p.type==='portal'?'#86ece3':'#ffe28b';mc.fillRect(x-2.5,y-2.5,5,5);}}
function iceMove211(dx,dz,dt){if(area26!=='ice'){iceVX211=dx;iceVZ211=dz;return [dx,dz];}let a=1-Math.exp(-dt*3.4);iceVX211=lerp(iceVX211,dx,a);iceVZ211=lerp(iceVZ211,dz,a);return [iceVX211,iceVZ211];}
function checkpointDeath211(){let id=journal211.rest;if(id===area26&&checkpoints211[id]&&travelAllowed211(id)){enter26(id,...checkpoints211[id],false);return true;}if(house211.includes(area26)&&homeAllowed211()){enter26('bedroom',...checkpoints211.bedroom,false);return true;}return false;}
// Stable IDs appended after Phase 11's final boss, never renumber existing saves.
for(let [area,kind,x,z] of [['garden','bear',-9,5],['garden','knight',9,11],['mushroom','mage',-9,12],['mushroom','bear',9,10],['ice','knight',-8,8],['ice','mage',9,14],['castle','knight',-8,6],['castle','mage',9,16],['castle','caveBoss',0,17]]){let id=enemies.length,hp=types210[kind].hp,gx=regions26[area].x+x;enemies.push({id,kind210:kind,area26:area,sx:gx,sz:z,x:gx,z,hp,max210:hp,yaw:0,cd:1.1,flash:0,wind:0,phase:id*1.7});}
'''

# This code is inserted after all existing region/encounter declarations, so no new TDZ dependencies.
def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:110],html.count(a));html=html.replace(a,b,1)
 rep('ADVENTURE · v2.10.1 CINEMATIC SURFACES','ADVENTURE · v2.11 WORLD EXPANSION II')
 rep('function drawEnemies(){',WORLD_JS+'\nfunction drawEnemies(){')
 rep('function makeRegion26(id){if(id===\'main\'||localChunks26[id])return;',"function makeRegion26(id){if(id==='main'||localChunks26[id])return;if(realms211[id]){buildRealm211(id);return;}")
 rep("function height26(x,z){let id=regionAt26(x),lx=x-regions26[id].x;", "function height26(x,z){let id=regionAt26(x),lx=x-regions26[id].x;if(realms211[id])return realmHeight211(id,lx,z);")
 rep("for(let id of ['grove','cave','ruins'])if(Math.abs(x-regions26[id].x)<40)","for(let id of ['grove','cave','ruins',...new211])if(Math.abs(x-regions26[id].x)<40)")
 rep('function resetWorld26(s){let w=s?.expansion26;', 'function resetWorld26(s){evict211(area26);resetJournal211(s);let w=s?.expansion26;')
 rep("['grove','cave','ruins','bedroom','tunnel'].filter(id=>w?.visited?.includes(id))", "['grove','cave','ruins','bedroom','tunnel',...new211].filter(id=>w?.visited?.includes(id))")
 rep('rpg27,story29,yaw:player.yaw,quest,won,','rpg27,story29,journal211,yaw:player.yaw,quest,won,')
 # Stage 1 house save: restoreStory first then restore house location; don't bypass story milestones.
 rep('restore26(s);restoreStory29(s);updateHUD();','restore26(s);restoreStory29(s);let w211=s.expansion26;if(house211.includes(w211?.area)&&realms211[w211.area]&&homeAllowed211()){let r=regions26[w211.area];enter26(w211.area,clamp(Number(w211.x)||0,-r.w+1,r.w-1),clamp(Number(w211.z)||0,-r.l+1,r.l-1),false);}updateHUD();')
 rep("if(w?.area==='bedroom'||w?.area==='tunnel')return;", "if(w?.area==='bedroom'||w?.area==='tunnel'||house211.includes(w?.area))return;")
 rep("if(w.area==='ruins'&&!sealed26())return;", "if(w.area==='ruins'&&!sealed26()||w.area==='ice'&&!complete211('mushroom')||w.area==='castle'&&(!won||!complete211('ice')))return;")
 rep('clearPolish290();makeRegion26(id);area26=id;', 'clearPolish290();let previous211=area26;makeRegion26(id);area26=id;if(previous211!==id)evict211(previous211);iceVX211=iceVZ211=0;near211=null;')
 rep("player.z=id==='main'?17:id==='grove'?-24:id==='cave'?-19:-23;", "player.z=checkpoints211[id]?.[1]??(id==='main'?17:id==='grove'?-24:id==='cave'?-19:-23);")
 rep('if(p.to){if(p.requires===',"if(p.to){if(!unlocked211(p)){toast(why211(p));return true;}if(p.requires===")
 rep('if(loot26.includes(p.id))return true;if(p.seal',"if(loot26.includes(p.id))return true;if(p.requires211&&!complete211(p.requires211)){toast('รวบรวมความทรงจำในพื้นที่ให้ครบก่อน');return true;}if(p.seal")
 rep("locked=p.requires==='quest'&&quest<1||p.requires==='seals'&&!sealed26()", "locked=!unlocked211(p)||p.requires==='quest'&&quest<1||p.requires==='seals'&&!sealed26()")
 rep("function interact(){if(mode!=='play')return;if(homeArea29())", "function interact(){if(mode!=='play')return;if(near==='world211'&&interact211())return;if(homeArea29())")
 rep('if(updateStory29()){saving+=dt;', 'if(updateStory29()){update211();saving+=dt;')
 rep('updateExplore26();saving+=dt;combat(dt);','updateExplore26();update211();saving+=dt;combat(dt);')
 rep("function earned27(){return gold26}","function earned27(){return gold26+bonusGold211()}")
 rep('spent:int(q.spent,0,500)','spent:int(q.spent,0,2000)')
 rep("'สมบัติ '+loot26.length+'/8 · ทอง '","'สมบัติ '+loot26.length+'/'+chests26.length+' · ทอง '")
 rep('hud26();hud27();storyHUD29();',"hud26();hud27();storyHUD29();if(realms211[area26])$('questText').textContent=realms211[area26].hint+' · '+memories211.filter(m=>m.area===area26&&journal211.mem.includes(m.id)).length+'/3';")
 rep('drawExplore26();if(!homeArea29())','drawExplore26();draw211();if(!homeArea29())')
 rep('mapClock24=0;minimap();','mapClock24=0;minimap();map211();')
 rep("if(area26!=='main')enter26('main',0,-19,false);clearInput();toast('ปุยปุยพามิกกี้กลับหมู่บ้านแล้ว');", "let rested211=checkpointDeath211();if(!rested211&&area26!=='main')enter26('main',0,-19,false);clearInput();toast(rested211?'กลับมาที่จุดพัก':'ปุยปุยพามิกกี้กลับหมู่บ้านแล้ว');")
 rep('let nx=player.x+dx*speed*dt,nz=player.z+dz*speed*dt;', 'let [vx211,vz211]=iceMove211(dx*speed,dz*speed,dt);let nx=player.x+vx211*dt,nz=player.z+vz211*dt;')
 rep('}else step=lerp(step,0,Math.min(1,dt*10));let floor=', '}else{step=lerp(step,0,Math.min(1,dt*10));if(area26===\'ice\'){let [vx,vz]=iceMove211(0,0,dt);if(canMove(player.x+vx*dt,player.z))player.x+=vx*dt;if(canMove(player.x,player.z+vz*dt))player.z+=vz*dt;}}let floor=')
 rep("if(homeArea29())return area26==='tunnel'?'shadow':'home';", "if(homeArea29()||house211.includes(area26)&&area26!=='garden')return area26==='tunnel'?'shadow':'home';")
 rep("if(combatHold283>0)return 'combat';return 'explore';", "if(combatHold283>0)return 'combat';return area26==='castle'?'shadow':area26==='garden'?'home':'explore';")
 rep("if(m==='dialog'||m==='rpg')return 'dialog';","if(m==='dialog'||m==='rpg'||m==='journal211')return 'dialog';")
 rep("let p=palette292[id]||palette292.main;", "let p=palette292[id]||({living:palette292.bedroom,kitchen:palette292.bedroom,garden:palette292.main,mushroom:[.016,[.35,.48,.57],1.45,1.20,[.86,.96,1],[.80,.82,1],[.40,.40,.53],.45],ice:[.012,[.72,.82,.90],1.82,1.3,[.93,.97,1],[.86,.94,1],[.55,.66,.76],.38],castle:palette292.ruins})[id]||palette292.main;")
 rep("sky.setEnabled(id==='main'||id==='grove');", "sky.setEnabled(['main','grove','garden','ice'].includes(id));")
 rep('<button id="bag27"', '<button id="journalButton211" aria-label="สมุดความทรงจำและจุดเดินทาง" title="Journal">MAP</button><button id="bag27"')
 rep('<div class="overlay hidden" id="paused">', '<div class="overlay hidden" id="journal211"><div class="panel"><h2>สมุดความทรงจำ</h2><p id="journalCount211"></p><p>แตะจุดพักเพื่อเปิดใช้ Fast Travel</p><div id="journalRows211" style="max-height:48vh;overflow-y:auto;touch-action:pan-y"></div><button class="primary" id="closeJournal211">กลับเกม</button></div></div><div class="overlay hidden" id="paused">')
 rep("'i','h','escape'", "'i','h','j','escape'")
 rep("if(k==='escape'){if(mode==='help')", "if(k==='j'){if(mode==='journal211')closeJournal211();else openJournal211();}if(k==='escape'){if(mode==='journal211')closeJournal211();else if(mode==='help')")
 rep("$('bag27').onclick=", "$('journalButton211').onclick=openJournal211;$('closeJournal211').onclick=closeJournal211;$('bag27').onclick=")
 rep("['dialog','paused','win','cinema29']", "['dialog','paused','win','cinema29','journal211']")
 rep('window.__mickeyStatus=()=>',"window.__world211=()=>({area:area26,memories:journal211.mem.slice(),waypoints:journal211.waypoints.slice(),rest:journal211.rest,complete:new211.filter(complete211),built:Object.keys(localChunks26),regions:Object.keys(regions26)});window.__mickeyStatus=()=>")
 return html.replace('?v=2.10.1','?v=2.11').replace("safe.searchParams.set('v','2.10.1')","safe.searchParams.set('v','2.11')")

def build_v211(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v2101.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v2101-core','mickey-v211-core'),encoding='utf-8');print('v2.11 World Expansion II: six lazy regions, memories, checkpoints, journal, fast travel and legacy saves',flush=True)
