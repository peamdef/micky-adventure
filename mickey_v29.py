from pathlib import Path

CSS='''#cinema29{position:absolute;inset:0;z-index:8;pointer-events:auto;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(#080c17d9 0%,transparent 18%,transparent 58%,#080c17eb 100%)}#cinema29.hidden{display:none}#cinemaTop29{background:#070b13e8;padding:max(8px,env(safe-area-inset-top)) 22px 8px;color:#dfc49b;letter-spacing:.16em;font-size:11px;display:flex;justify-content:space-between;align-items:center}#cinemaBottom29{background:#070b13e8;padding:12px max(20px,env(safe-area-inset-left)) max(12px,env(safe-area-inset-bottom));text-align:center;color:#f4e8d1}#cinemaTitle29{font-size:clamp(16px,3vw,24px);font-weight:800;color:#ffe1aa;margin:3px 0}#cinemaText29{max-width:720px;margin:4px auto 8px;font-size:clamp(12px,2.5vw,16px);line-height:1.5;min-height:2em}#cinema29 button{pointer-events:auto;padding:6px 16px;font-size:12px;min-height:36px;margin:0}#cinemaProgress29{height:3px;background:#ffffff24}#cinemaFill29{height:100%;background:#dfc084;width:0}body.cinematic29 #hud,body.cinematic29 .bottom,body.cinematic29 #prompt,body.cinematic29 #zone,body.cinematic29 #bossHUD25,body.cinematic29 #toast{visibility:hidden}#chapter29{font-size:10px;color:#ffe1a1;margin-top:4px} @media(max-height:420px){#cinemaBottom29{padding-top:6px;padding-bottom:6px}#cinemaText29{margin:2px auto 4px}#cinema29 button{min-height:30px}}'''
PANEL='''<div id="cinema29" class="hidden"><div id="cinemaTop29"><span id="cinemaChapter29">MICKEY ADVENTURE</span><button id="cinemaSkip29">ข้ามฉาก</button></div><div id="cinemaBottom29"><div id="cinemaTitle29"></div><div id="cinemaText29"></div><button id="cinemaNext29">ถัดไป ▸</button><div id="cinemaProgress29"><div id="cinemaFill29"></div></div></div></div>'''
STORY=r'''
// Phase 9.1: physical bedroom and underground passage; staged cinematic checkpoints.
let story29={stage:4,bossIntro:false},cine29=null,nearStory29='',homeBuilt29=0;
const homeArea29=()=>area26==='bedroom'||area26==='tunnel';
const chapter29=()=>story29.stage===0?'บทนำ · ตุ๊กตามีชีวิต':story29.stage===1?'บทที่ 1 · วันว่างของเรา':story29.stage===2?'บทที่ 2 · ความทรงจำที่หายไป':story29.stage===3?'บทที่ 3 · ทางลับใต้บ้าน':story29.stage===5?'บทส่งท้าย · กลับบ้าน':'บทที่ 4 · มิติแห่งความทรงจำ';
const shadowBody29=simple(bigSphere,'3f354e'),shadowEar29=simple(sph,'51415b'),shadowEye29=simple(sph,'e889e1'),shadowSmoke29=simple(sph,'392941'),doorGlow29=simple(diamond,'83e8e0'),ownerLeg29=simple(cube,'566174'),ownerShoe29=simple(sph,'53463f'),case29=simple(cube,'9f7852'),hatch29=simple(cube,'77513b');
function buildHome29(id){if(localChunks26[id])return;let r=regions26[id],v=[],ii=[];let put=(g,x,y,z,sx,sy,sz,c,ry=0,rx=0,rz=0)=>add(g,r.x+x,y,z,sx,sy,sz,c,ry,rx,rz,v,ii);let box=(x,y,z,sx,sy,sz,c)=>put(cube,x,y,z,sx,sy,sz,c);let wall=(x,z,w,l,h,c)=>{box(x,h/2,z,w,h,l,c);walls26[id].push({x,z,w,l})};let obstacle=(x,z,w,l)=>walls26[id].push({x,z,w,l});
 if(id==='bedroom'){
  // Doll-scale room: wooden floorboards, rug, giant bed, pillows, desk, books, cupboard and window.
  for(let x=-15;x<15;x+=1.5){box(x+.75,-.12,0,1.48,.24,36,Math.round(x/1.5)%2?'b18a65':'c49b75');}
  for(let z=-17;z<18;z+=5){box(0,-.005,z,30,.014,.025,'927457');}
  wall(-15.3,0,.6,36,11,'d7c5b4');wall(15.3,0,.6,36,11,'d1c3b2');wall(0,18.2,30,.5,11,'d6c9b9');
  // The near wall is cut away so the chase camera can see the room.
  box(0,.18,0,11,.12,14,'b9b6cf');box(0,.25,0,10.4,.03,13.4,'939ab6');for(let j=-6;j<=6;j+=2)box(0,.27,j,10.4,.018,.11,'c8c7d8');
  box(-9,1.25,4,8.8,2.5,15,'775842');box(-9,2.85,4,9,1.0,15,'e8dcc8');box(-9,3.48,2,9,.34,11,'91a6ba');box(-9,3.75,9.5,7.6,.9,2.6,'f6e6d6');box(-9,5,11.5,9,.7,1.1,'947050');obstacle(-9,4,9.2,15);
  for(let z of [-2,10])for(let x of [-12.8,-5.2])box(x,.65,z,.55,1.3,.55,'624831');
  box(10,3.0,9,7.5,6,5,'8c6952');box(10,3.6,6.4,7.4,4.3,.25,'a8896a');for(let j of [1.5,3,4.5]){box(10,j,6.2,7.4,.1,.13,'634a3b');box(10,j+.6,6.1,.7,.19,.3,'dab589');}obstacle(10,9,7.8,5.5);
  box(10,4.2,-7,7.5,.5,5,'a57951');for(let x of [7,13])for(let z of [-9,-5])box(x,2,z,.6,4,.6,'78583c');obstacle(10,-7,7.5,5);
  for(let j=0;j<6;j++)box(8+j*.6,4.85,-7,.45,1.1+j%3*.25,1.4,['b76f65','687c99','d8b66c'][j%3]);put(cyl,12,4.5,-8,.45,1.5,.45,'817c86');put(cone,12,6,-8,1.05,1.15,1.05,'e4c595');
  box(0,7.4,17.82,8,5,.12,'f5e5cd');box(0,7.4,17.69,7.2,4.3,.14,'92bdd6');box(0,7.4,17.52,.22,4.5,.24,'f8ead8');box(0,7.4,17.52,7.4,.22,.24,'f8ead8');for(let x of [-4.4,4.4])box(x,7.4,17.32,1.6,5.7,.28,'8299b8');
  box(8,5.2,17.88,5,10.4,.22,'765b4b');box(8,5.1,17.71,4.45,9.8,.2,'b89271');put(sph,6.5,4.7,17.45,.19,.19,.19,'d8b46c');
  for(let j=0;j<5;j++)box(-2.5+j*.7,.30,-4.8,.56,.60,.56,['d68f71','e4be78','7eacb5'][j%3]);
  // Hatch is at (0,14), reachable from the central aisle. Dark shaft and frame.
  box(0,.02,14,3.8,.12,3.5,'594735');box(0,.09,14,3.2,.11,2.9,'332d3a');for(let x of [-1.85,1.85])box(x,.13,14,.18,.24,3.5,'c1996f');for(let z of [12.3,15.7])box(0,.13,z,3.8,.24,.18,'c1996f');
 }else{
  // Walkable subterranean corridor with stone arches and glowing crystals.
  box(0,-.15,0,14,.3,42,'676778');wall(-7.2,0,.7,42,7,'514c62');wall(7.2,0,.7,42,7,'514c62');wall(0,21.2,14,.7,7,'625a71');
  for(let z=-18;z<=18;z+=4){box(0,.015,z,13.8,.025,.08,'98909f');for(let side of [-1,1]){box(side*5.9,2.8,z,.85,5.6,.85,'777184');put(diamond,side*4.9,1.1,z,.45,1.4,.45,'76c7d2');}box(0,6,z,13.8,.6,.8,'777184');}
  for(let z=-16;z<=16;z+=8)for(let x of [-4,4])put(sph,x,.45,z,.75,.55,1,'6a6377');
  box(0,.15,17.8,5,.3,3.7,'8c879f');for(let x of [-2.1,2.1])box(x,2.4,18,.65,4.8,.9,'a29bb7');box(0,4.8,18,4.9,.7,1,'a29bb7');
 }
 let chunks=chunkWorld24(v,ii,false);for(let c of chunks){c.area26=id;c.enabled=false;c.mesh.setEnabled(false);}localChunks26[id]=chunks;worldChunks24.push(...chunks);homeBuilt29++;}
function storyLight29(){if(homeArea29()){scene.fogDensity=area26==='tunnel'?.023:.006;scene.fogColor=area26==='tunnel'?new B.Color3(.31,.29,.40):new B.Color3(.72,.64,.58);sunLight.intensity=area26==='tunnel'?1.05:1.9;hemi.intensity=area26==='tunnel'?1.05:1.15;}}
function enterHome29(id,x,z){enter26(id,x,z,false);storyLight29();camDist=5.5;pitch=.36;eye=[player.x,player.y+3.2,player.z-5];at=[player.x,player.y+1.45,player.z];updateHUD();}
function restoreStory29(s){let st=s?.story29;if(!st){story29={stage:s?.won?5:4,bossIntro:!!s?.bossDefeated25};return;}let n=Math.floor(Number(st.stage));story29={stage:[0,1,2,3,4,5].includes(n)?n:4,bossIntro:!!st.bossIntro};let w=s.expansion26;if(story29.stage<=3){let id=story29.stage===3?'tunnel':'bedroom',r=regions26[id];let x=w?.area===id&&Number.isFinite(Number(w.x))?clamp(Number(w.x),-r.w+1,r.w-1):0,z=w?.area===id&&Number.isFinite(Number(w.z))?clamp(Number(w.z),-r.l+1,r.l-1):id==='tunnel'?-16:-9;enterHome29(id,x,z);}else if(story29.stage===5&&['bedroom','tunnel'].includes(w?.area)){let r=regions26[w.area];enterHome29(w.area,Number.isFinite(Number(w.x))?clamp(Number(w.x),-r.w+1,r.w-1):0,Number.isFinite(Number(w.z))?clamp(Number(w.z),-r.l+1,r.l-1):w.area==='tunnel'?-16:3);} }
function storyHUD29(){$('chapter29').textContent=chapter29();if(homeArea29())$('questText').textContent=area26==='tunnel'?'เดินไปตามแสงคริสตัลจนถึงประตูมิติ':story29.stage===0?'รอเจ้าของออกจากห้อง':story29.stage===1?'เดินไปหาปุยปุยแล้วกดคุย':story29.stage===2?'ตามแสงไปที่ช่องลับใต้พื้นห้อง (ด้านหน้าต่าง)':'ความทรงจำกลับคืนแล้ว · กลับสำรวจได้ผ่านทางลับ';}
function storyTarget29(){if(area26==='tunnel')return {x:regions26.tunnel.x,z:18,label:'เข้าสู่มิติแฟนตาซี'};if(area26==='bedroom'){if(story29.stage===1)return{x:regions26.bedroom.x+2,z:2,label:'เล่นกับปุยปุย'};if(story29.stage>=2)return{x:regions26.bedroom.x,z:14,label:'เปิดทางลับใต้พื้น'};}return null;}
function updateStory29(){if(!homeArea29())return false;nearStory29='';near26=null;let p=storyTarget29();near=p&&dist(player.x,player.z,p.x,p.z)<3?'story29':'';if(near)nearStory29=p.label;$('prompt').style.display=near?'block':'none';$('prompt').textContent=near?'E · '+nearStory29:'';$('zone').dataset.name=regions26[area26].name;$('zone').innerHTML='<span>YOU ARE HERE</span>'+regions26[area26].name;return true;}
function mapStory29(){let r=regions26[area26],mx=x=>(x-r.x+r.w)/(2*r.w)*180,mz=z=>180-(z+r.l)/(2*r.l)*180;mc.fillStyle=area26==='bedroom'?'#725d50':'#514c62';mc.fillRect(0,0,180,180);mc.fillStyle='#b4a4a0';for(let b of walls26[area26])mc.fillRect(mx(r.x+b.x-b.w/2),mz(b.z+b.l/2),b.w/(2*r.w)*180,b.l/(2*r.l)*180);let p=storyTarget29();if(p){mc.fillStyle='#ffdc80';mc.fillRect(mx(p.x)-4,mz(p.z)-4,8,8);}mc.fillStyle='#fff';mc.beginPath();mc.arc(mx(player.x),mz(player.z),3,0,TAU);mc.fill();}
// Each shot has real scene camera coordinates, subtitle and minimum scripted duration.
function shot29(title,text,eye,target,dur=6,fx=''){return {title,text,eye,target,dur,fx};}
function openCine29(chapter,shots,done){clearInput();moving=false;step=0;mode='cinematic';cine29={chapter,shots,i:0,elapsed:0,done};document.body.classList.add('cinematic29');overlay('cinema29',true);showShot29();}
function showShot29(){let s=cine29.shots[cine29.i];cine29.elapsed=0;$('cinemaChapter29').textContent=cine29.chapter+' · '+(cine29.i+1)+'/'+cine29.shots.length;$('cinemaTitle29').textContent=s.title;$('cinemaText29').textContent=s.text;$('cinemaFill29').style.width='0%';eye=s.eye.slice();at=s.target.slice();if(s.fx==='dark'){noise(.35,.16,450,0,'fx');tone(80,.4,'triangle',.13,0,.7,'fx');}else if(s.fx==='memory'){tone(660,.35,'sine',.12,0,1.2,'fx');tone(880,.55,'triangle',.10,.15,1,'fx');}}
function finishCine29(){if(!cine29)return;let done=cine29.done;cine29=null;overlay('cinema29',false);document.body.classList.remove('cinematic29');mode='play';clearInput();eye=[player.x,player.y+3.7,player.z-6];at=[player.x,player.y+1.45,player.z];done?.();updateHUD();save();}
function nextCine29(){if(!cine29)return;if(++cine29.i>=cine29.shots.length)finishCine29();else showShot29();}
function tickCine29(dt){if(!cine29)return;let s=cine29.shots[cine29.i];cine29.elapsed+=dt;$('cinemaFill29').style.width=Math.min(100,cine29.elapsed/s.dur*100)+'%';if(cine29.elapsed>=s.dur)nextCine29();}
function cameraStory29(){if(!cine29)return false;let s=cine29.shots[cine29.i],a=Math.min(1,cine29.elapsed/s.dur);eye=[s.eye[0]+a*.65,s.eye[1]+a*.12,s.eye[2]+a*.32];at=s.target.slice();camera.position.set(...eye);camera.setTarget(new B.Vector3(...at));return true;}
function bedroomIntro29(){let x=regions26.bedroom.x;openCine29('PROLOGUE · บ้านของเรา',[
 shot29('ความลับของตุ๊กตา','มิกกี้และปุยปุยมีชีวิต แต่ทุกครั้งที่เจ้าของอยู่ พวกเขาต้องแกล้งเป็นตุ๊กตาธรรมดา',[x+6,4.2,-13],[x+1,1.4,-8],7,'owner'),
 shot29('เจ้าของออกไปแล้ว','วันนี้เจ้าของหยิบกระเป๋าออกไปทำธุระหลายวัน บ้านจึงเงียบลง เหลือหมาน้อยสองตัวอยู่ด้วยกัน',[x+3,6,7],[x+8,3,16],7,'ownerLeave'),
 shot29('ถึงเวลาเล่น!','มิกกี้: ปุยปุย! วันนี้เราวิ่งเล่นกันได้ทั้งวันเลย ไปเล่นด้วยกันเถอะ!',[x+6,6,-9],[x+1,1.2,-3],6,'play')],()=>{story29.stage=1;toast('เดินไปหาปุยปุยเพื่อเล่นด้วยกัน');});}
function intrusion29(){let x=regions26.bedroom.x;openCine29('CHAPTER I · ผู้บุกรุก',[
 shot29('วันที่แสนสนุก','ปุยปุย: มิกกี้ ดูสิ! วันนี้ไม่มีใครห้ามเราเล่นเลย!',[x-3,3.2,-3],[x+2,1.3,2],6,'play'),
 shot29('เงามืดที่ประตู','เสียงประหลาดดังขึ้น ตุ๊กตาที่ไม่เคยเห็นมาก่อนเดินเข้ามา ดวงตาของมันเปล่งแสงจากวิญญาณร้ายที่ควบคุมอยู่',[x+2,3.4,6],[x+1,1.5,11],7,'dark'),
 shot29('ความทรงจำแตกสลาย','ปุยปุย: มิกกี้… ฉัน… จำอะไรไม่ได้แล้ว… ผลึกแสงถูกดึงออกจากตัวปุยปุยและลอยหนีไปกับเงามืด',[x-2,2.7,-1],[x+2,1.4,2],8,'steal'),
 shot29('คำสัญญาของมิกกี้','มิกกี้: ไม่ต้องกลัวนะปุยปุย ฉันจะเอาความทรงจำของเธอกลับมา! แสงประหลาดลอดขึ้นจากช่องลับใต้พื้นห้อง',[x+4,4.5,7],[x,1,14],8,'hatch')],()=>{story29.stage=2;toast('ค้นหาช่องลับด้านหน้าต่าง');});}
function portalCine29(){let x=regions26.tunnel.x;openCine29('CHAPTER III · ประตูอีกโลก',[
 shot29('เสียงเรียกจากอีกมิติ','ผลึกที่กระจัดกระจายทิ้งร่องรอยแสงไว้ในอุโมงค์ มิกกี้รู้ว่าต้องเดินทางต่อ',[x-3,3.5,10],[x,2,18],6,'memory'),
 shot29('ก้าวสู่โลกแฟนตาซี','มิกกี้: รอฉันก่อนนะปุยปุย! ไม่ว่าอีกฟากจะมีอะไร ฉันก็จะตามหาผลึกให้ครบ',[x+2,2.6,12],[x,2.4,18],7,'portal')],()=>{story29.stage=story29.stage===5?5:4;if(quest===0)quest=1;enter26('main',0,-19,false);camDist=7.2;toast('มิติแฟนตาซี · เก็บขนมวงเพื่อเปิดประตูภูเขา');});}
function interactStory29(){if(!homeArea29()||!updateStory29()||near!=='story29')return false;if(area26==='bedroom'&&story29.stage===1){intrusion29();return true;}if(area26==='bedroom'&&story29.stage>=2){if(story29.stage!==5)story29.stage=3;enterHome29('tunnel',0,-16);toast('ทางลับใต้บ้าน · เดินตามแสง');save();return true;}if(area26==='tunnel'){portalCine29();return true;}return false;}
function bossCine29(){story29.bossIntro=true;save();let x=boss25.x,z=boss25.z;openCine29('CHAPTER IV · ผู้พิทักษ์ต้องสาป',[
 shot29('ผู้พิทักษ์แห่งผลึก','วิญญาณร้ายแฝงอยู่ในผู้พิทักษ์แห่งภูเขา มันขวางเส้นทางไปยังแท่นคืนความทรงจำ',[x+7,5,z-6],[x,2.1,z],6,'dark'),
 shot29('ฉันจะไม่ยอมแพ้','มิกกี้: ฉันมาไกลขนาดนี้แล้ว! เพื่อปุยปุย ฉันจะผ่านไปให้ได้',[player.x+3,3,player.z-4],[player.x,1.3,player.z],5,'memory')],()=>{boss25.wind=0;boss25.cd=1.5;invuln=1.2;toast('ใช้หลบและ Spirit Burst เพื่อปราบผู้พิทักษ์');});}
function ending29(){won=true;quest=3;story29.stage=5;enterHome29('bedroom',0,2);save();let x=regions26.bedroom.x;openCine29('EPILOGUE · ความทรงจำของเรา',[
 shot29('แสงแห่งความทรงจำ','ผลึกทั้งสามเปล่งแสง มิกกี้นำมันกลับถึงห้องนอน แสงอ่อน ๆ คืนความทรงจำให้ปุยปุยทีละชิ้น',[x-3,3.3,-1],[x+2,1.5,2],8,'memory'),
 shot29('จำได้แล้ว','ปุยปุย: มิกกี้… ฉันจำได้แล้ว! จำได้ว่าเราเคยเล่นด้วยกัน และเธอไม่เคยทิ้งฉันไว้คนเดียว',[x+4,2.8,-2],[x+1,1.3,2],8,'reunion'),
 shot29('กลับมาเป็นตุ๊กตา','เสียงกุญแจดังขึ้นจากหน้าบ้าน เจ้าของกลับมาแล้ว ทั้งสองรีบแกล้งนิ่งอีกครั้ง แต่ความทรงจำของพวกเขาจะอยู่ด้วยกันเสมอ',[x+4,4,-4],[x+1,1.3,2],8,'reunion')],()=>{mode='win';$('winText').textContent='ปุยปุยได้ความทรงจำกลับคืนมาแล้ว · ผลึกครบ 3/3 · สามารถกลับไปสำรวจมิติแฟนตาซีได้ผ่านทางลับ';overlay('win',true);});}
function drawStory29(){if(!homeArea29())return;let x=regions26[area26].x,s=cine29?.shots[cine29.i],f=s?.fx||'',a=cine29?Math.min(1,cine29.elapsed/s.dur):0;
 if(area26==='bedroom'){let px=x+2,pz=story29.stage===0&&f!=='play'?-7:2;draw(npcMesh,mul(T(px,f==='play'?Math.sin(a*PI*4)*.12:0,pz),RY(-1.1)));if(story29.stage===0||f==='owner'||f==='ownerLeave'){let z=f==='ownerLeave'?12+a*6:12;for(let side of [-1,1]){draw(ownerLeg29,mul(T(x+8+side*.75,4.4,z),S(1.05,8.5,1.2)));draw(ownerShoe29,mul(T(x+8+side*.75,.38,z-.3),S(.68,.4,1.05)));}draw(case29,mul(T(x+10.7,1.8,z),S(2.1,3.3,1.2)));}
 if(f==='dark'||f==='steal'){let z=f==='dark'?12-a*6:4,ex=x+(f==='steal'?3:0);draw(shadowBody29,mul(T(ex,1,z),S(.65,1,.6)));draw(shadowBody29,mul(T(ex,2.2,z),S(.72,.7,.62)));for(let side of [-1,1]){draw(shadowEar29,mul(T(ex+side*.6,2.1,z),S(.22,.65,.25)));draw(shadowEye29,mul(T(ex+side*.23,2.25,z-.56),S(.12,.12,.11)));draw(shadowBody29,mul(T(ex+side*.72,1.15,z),S(.22,.63,.24)));}for(let j=0;j<7;j++){let ang=t*1.2+j*TAU/7;draw(shadowSmoke29,mul(T(ex+Math.cos(ang)*1.1,.35+j*.3,z+Math.sin(ang)*1.1),S(.23+.15*Math.sin(t+j))));}if(f==='steal')for(let j=0;j<3;j++)draw(doorGlow29,mul(T(lerp(px,ex,a),1.5+a*2+j*.3,lerp(pz,z,a)),mul(RY(t),S(.14,.3,.14))),.6);}
 if(story29.stage<2&&f!=='hatch')draw(hatch29,mul(T(x,.19,14),S(3.15,.18,2.95)));else{draw(doorGlow29,mul(T(x,.5+Math.sin(t*2)*.12,14),S(.3,.55,.3)),.8);}
 if(f==='memory'||f==='reunion')for(let j=0;j<3;j++){let ang=t+j*TAU/3;draw(doorGlow29,mul(T(px+Math.cos(ang)*.8,1.65+Math.sin(t+j)*.25,pz+Math.sin(ang)*.8),mul(RY(t),S(.13,.3,.13))),.7);}
 }else{draw(portalRing26,mul(T(x,2.35,18),mul(RX(PI/2),S(1.8))),.7);draw(doorGlow29,mul(T(x,2.3,18),mul(RY(t),S(.5,1.1,.5))),.7);}
 let p=storyTarget29();if(mode==='play'&&p)draw(doorGlow29,mul(T(p.x,2.7+Math.sin(t*2)*.15,p.z),mul(RY(t),S(.18,.35,.18))),.75);
}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a))
  html=html.replace(a,b,1)
 rep('ADVENTURE · v2.7 HERO PROGRESSION','ADVENTURE · v2.8.1 MEMORY OF PUI PUI')
 rep('<h2>ตำนานขนมวงทองคำ</h2><p>ออกสำรวจโลกของมิกกี้หมาน้อย ตามหาขนมวงที่หายไป ช่วยปุยปุย และปลดล็อกวิหารโบราณบนภูเขา</p>','<h2>ผลึกความทรงจำของปุยปุย</h2><p>ตุ๊กตาหมาน้อยสองตัวมีชีวิตเมื่อไม่มีใครเห็น เมื่อวิญญาณร้ายขโมยความทรงจำของปุยปุย มิกกี้จึงออกจากห้องนอนผ่านทางลับใต้บ้าน สู่มิติแฟนตาซีเพื่อนำความทรงจำกลับคืนมา</p>')
 rep('ผู้พิทักษ์<br>ขนมวง!</h1><h2>มิกกี้ทำสำเร็จแล้ว','ผู้พิทักษ์<br>ความทรงจำ!</h1><h2>มิกกี้ทำสำเร็จแล้ว')
 rep('</style></head>',CSS+'</style></head>')
 rep('<div class="overlay hidden" id="dialog">',PANEL+'<div class="overlay hidden" id="dialog">')
 rep('<div id="fps24"','<div id="chapter29"></div><div id="fps24"')
 rep("ruins:{x:480,name:'ดันเจียนวิหารสาบสูญ',w:21,l:27}};","ruins:{x:480,name:'ดันเจียนวิหารสาบสูญ',w:21,l:27},bedroom:{x:640,name:'ห้องนอนของเจ้าของ',w:15,l:18},tunnel:{x:800,name:'ทางลับใต้บ้าน',w:7,l:21}};")
 rep('walls26={grove:[],cave:[],ruins:[]};','walls26={grove:[],cave:[],ruins:[],bedroom:[],tunnel:[]};')
 rep("function makeRegion26(id){if(id==='main'||localChunks26[id])return;","function makeRegion26(id){if(id==='main'||localChunks26[id])return;if(id==='bedroom'||id==='tunnel'){buildHome29(id);return;}")
 rep("function restore26(s){let w=s?.expansion26;","function restore26(s){let w=s?.expansion26;if(w?.area==='bedroom'||w?.area==='tunnel')return;")
 rep("['grove','cave','ruins'].filter(id=>w?.visited?.includes(id))","['grove','cave','ruins','bedroom','tunnel'].filter(id=>w?.visited?.includes(id))")
 rep('function drawEnemies(){',STORY+'\nfunction drawEnemies(){')
 rep('},rpg27,yaw:player.yaw,quest,won,hp:player.hp,','},rpg27,story29,yaw:player.yaw,quest,won,hp:player.hp,')
 rep('resetRPG27(s);restore26(s);updateHUD();updateCombatHUD()}','resetRPG27(s);restore26(s);restoreStory29(s);updateHUD();updateCombatHUD()}')
 # start new adventure in bedroom; legacy saves retain fantasy progress.
 rep('camYaw=0;resetRPG27(null);updateHUD();save()}','camYaw=0;resetRPG27(null);story29={stage:0,bossIntro:false};enterHome29(\'bedroom\',0,-9);updateHUD();save()}')
 rep("toast('เดินไปหาปุยปุย — จุดสีทองบนแผนที่')}","if(story29.stage===0)bedroomIntro29();else toast(homeArea29()?'เดินตามเป้าหมายบนแผนที่':'เดินทางตามหาผลึกความทรงจำของปุยปุย')}")
 rep("function home(){for(let id of ['dialog','paused','win'])", "function home(){cine29=null;document.body.classList.remove('cinematic29');for(let id of ['dialog','paused','win','cinema29'])")
 rep("function interact(){if(mode!=='play')return;", "function interact(){if(mode!=='play')return;if(homeArea29()){interactStory29();return;}")
 # Original fantasy route keeps collectible counts / puzzles and RPG rules unchanged.
 rep("if(quest===0)dialog('ปุยปุย','ภารกิจ: ขนมวงที่หายไป','มิกกี้! ขนมวงทองคำกระจัดกระจายไปทั่วโลก ช่วยเก็บอย่างน้อย 12 ชิ้น แล้วนำพลังขนมไปเปิดประตูภูเขาหน่อยนะ!'", "if(quest===0)dialog('เสียงสะท้อนของปุยปุย','ภารกิจ: ตามหาความทรงจำ','ขนมวงทองคำมีพลังเปิดประตูภูเขา เก็บอย่างน้อย 12 ชิ้น แล้วออกตามหาผลึกความทรงจำทั้งสาม!'")
 rep("'พลังขนมวงปลุกประตูขึ้นมาแล้ว ตามหาคริสตัลสีฟ้าทั้ง 3 ชิ้นในเขตภูเขา แล้วนำไปที่วิหาร'", "'พลังขนมวงปลุกประตูขึ้นมาแล้ว ตามหาผลึกความทรงจำทั้ง 3 ชิ้นในเขตภูเขา แล้วนำไปที่แท่นคืนความทรงจำ'")
 a=html.index('else if(!won){won=true;quest=3;mode=\'win\';'); b=html.index("else toast('วิหารกลับมาส่องแสงแล้ว!')",a)
 html=html[:a]+"else if(!won){ending29()}"+html[b:]
 rep("'สำเร็จ! สำรวจโลกและเก็บขนมวงที่เหลือ'","'คืนความทรงจำสำเร็จ! สำรวจโลกต่อได้'")
 rep('ตามหาคริสตัล 3 ชิ้น (${count(crystals)}/3) และชนะผู้พิทักษ์ป่า','ตามหาผลึกความทรงจำ 3 ชิ้น (${count(crystals)}/3) และชนะผู้พิทักษ์ป่า')
 rep("'นำคริสตัลไปที่แท่นบูชาวิหาร'","'นำผลึกไปยังแท่นคืนความทรงจำ'")
 rep('hud26();hud27();}','hud26();hud27();storyHUD29();}')
 # Keep existing movement but isolate indoor objectives and encounters.
 rep('for(let r of rings){if(!r.taken&&dist(player.x,player.z,r.x,r.z)<1.02)',"if(updateStory29()){saving+=dt;combat(dt);if(saving>4){saving=0;save()}return;}if(area26==='main'&&quest>=2&&!boss25.dead&&!story29.bossIntro&&dist(player.x,player.z,boss25.x,boss25.z)<14){bossCine29();return;}\nfor(let r of rings){if(!r.taken&&dist(player.x,player.z,r.x,r.z)<1.02)")
 rep("function minimap(){if(area26!=='main')","function minimap(){if(homeArea29()){mapStory29();return;}if(area26!=='main')")
 rep('camera.position.set(...eye);camera.setTarget(new B.Vector3(...at));sunLight.position.set', 'camera.position.set(...eye);camera.setTarget(new B.Vector3(...at));cameraStory29();sunLight.position.set')
 rep('for(let j=0;j<6;j++){let x=-68+j*25','if(!homeArea29())for(let j=0;j<6;j++){let x=-68+j*25')
 rep('drawEnemies();drawCombat25();drawExplore26();magicFX();','drawEnemies();drawCombat25();drawExplore26();if(!homeArea29())magicFX();drawStory29();')
 rep('update(dt);audioTick(dt);render(dt);pumpMaps24()','if(mode===\'cinematic\')tickCine29(dt);update(dt);audioTick(dt);render(dt);pumpMaps24()')
 rep("$('start').onclick=()=>begin(false);","$('cinemaNext29').onclick=nextCine29;$('cinemaSkip29').onclick=finishCine29;$('start').onclick=()=>begin(false);")
 rep('rpg27:{level:level27(),xp:xp27(),','story29:{...story29,scene:cine29?.i??null,homeBuilt:homeBuilt29},rpg27:{level:level27(),xp:xp27(),')
 rep('>กลับ v2.6.1</a>','>กลับ v2.6.1</a><a class="legacy-link" href="./v27.html">กลับ v2.7</a>')
 rep('function rot(name,x=0,y=0,z=0){let old=p[name]||[0,0,0];',"function rot(name,x=0,y=0,z=0){let f=cine29?.shots[cine29.i]?.fx;if(f==='owner'||f==='ownerLeave'||(story29.stage===5&&cine29?.i===2)){x=0;y=0;z=0;}let old=p[name]||[0,0,0];")
 # Existing saves can still return to fantasy after ending; keep original shop available as an echo.
 rep("'ร้านค้าปุยปุย','กลับไปใกล้ปุยปุยในหมู่บ้านเพื่อซื้อของ'","'ร้านค้าปุยปุย','กลับไปใกล้ภาพสะท้อนของปุยปุยในมิติแฟนตาซีเพื่อซื้อของ'")
 html=html.replace('?v=2.7','?v=2.8.1').replace("safe.searchParams.set('v','2.7')","safe.searchParams.set('v','2.8.1')")
 return html

def build_v29(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v27.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');print('v2.8.1 story: playable bedroom, tunnel, cinematic intro/intrusion/guardian/ending; v2.7 retained',flush=True)
