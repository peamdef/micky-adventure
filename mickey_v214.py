from pathlib import Path
import re

RC_JS=r'''
// RC: validation, explicit destructive actions, rollback slots; never silently replace a damaged save.
function validSave214(s){
 const obj=v=>v!==null&&typeof v==='object'&&!Array.isArray(v),num=v=>typeof v==='number'&&Number.isFinite(v),bool=v=>typeof v==='boolean'||v===0||v===1;
 const list=(v,n,test)=>Array.isArray(v)&&v.length<=n&&v.every(test),str=v=>typeof v==='string'&&v.length<=100;
 if(!obj(s)||s.v!==1||!Number.isInteger(s.quest)||s.quest<0||s.quest>3||!num(s.x)||!num(s.z)||Math.abs(s.x)>=10000||Math.abs(s.z)>=10000||!list(s.rings,24,bool)||s.rings.length!==24||!list(s.crystals,3,bool)||s.crystals.length!==3)return false;
 for(let k of ['hp','yaw','spirit25','defeated'])if(s[k]!=null&&!num(s[k]))return false;
 for(let k of ['won','bossDefeated25'])if(s[k]!=null&&!bool(s[k]))return false;
 if(s.enemies!=null&&!list(s.enemies,256,bool))return false;
 for(let [k,fields] of [['expansion26',['visited','loot','runes']],['journal211',['mem','waypoints']],['party212',['solved']],['rpg27',['owned']]]){
  let v=s[k];if(v==null)continue;if(!obj(v))return false;for(let f of fields)if(v[f]!=null&&!list(v[f],256,str))return false;
 }
 if(s.expansion26){let v=s.expansion26;if(v.area!=null&&!str(v.area)||v.x!=null&&!num(v.x)||v.z!=null&&!num(v.z))return false;}
 if(s.story29!=null&&(!obj(s.story29)||!Number.isInteger(s.story29.stage)||s.story29.stage<0||s.story29.stage>5))return false;
 if(s.party212?.bond!=null&&!num(s.party212.bond))return false;
 if(s.rpg27){let v=s.rpg27;for(let k of ['spent','potions'])if(v[k]!=null&&!num(v[k]))return false;for(let k of ['skills','equipped'])if(v[k]!=null&&!obj(v[k]))return false;if(v.skills&&Object.values(v.skills).some(x=>!num(x)))return false;}
 try{return JSON.stringify(s).length<=90000}catch(e){return false}
}
function parseSave214(raw){try{if(!raw||raw.length>100000)return null;let s=JSON.parse(raw);return validSave214(s)?s:null}catch(e){return null}}
function getSave214(){try{return parseSave214(localStorage.getItem(SAVE))}catch(e){return null}}
function saveIssue214(msg){let n=document.getElementById('saveState214');if(n)n.textContent=msg;}
function writeSave214(raw){if(!parseSave214(raw))throw Error('invalid save');let old=localStorage.getItem(SAVE);if(old===raw)return;if(old){if(!parseSave214(old))throw Error('existing save damaged; export or recover it first');localStorage.setItem('mickey_rc_previous214',old);}localStorage.setItem(SAVE,raw);saveIssue214('เซฟในเครื่องพร้อมใช้งาน');}
function replaceSave214(s){if(!validSave214(s))throw Error('invalid save');let old=localStorage.getItem(SAVE);if(old)localStorage.setItem('mickey_rc_manual214',old);localStorage.setItem(SAVE,JSON.stringify(s));refreshSave214();}
function refreshSave214(){try{let raw=localStorage.getItem(SAVE),valid=parseSave214(raw),manual=parseSave214(localStorage.getItem('mickey_rc_manual214')),prev=parseSave214(localStorage.getItem('mickey_rc_previous214'));$('continue').classList.toggle('hide',!valid);$('recover214').disabled=!manual&&!prev;$('exportRaw214').disabled=!raw;saveIssue214(raw&&!valid?'เซฟปัจจุบันอ่านไม่ได้ · กู้คืนสำเนาหรือสำรองไฟล์ก่อน':valid?'เซฟในเครื่องพร้อมใช้งาน':'ยังไม่มีเซฟ');}catch(e){saveIssue214('ไม่สามารถอ่านเซฟในเครื่องได้');}}
function startGame214(){try{let raw=localStorage.getItem(SAVE);if(raw){if(!confirm('เริ่มเกมใหม่แทนเซฟปัจจุบันหรือไม่? ระบบจะเก็บสำเนาเดิมไว้'))return;localStorage.setItem('mickey_rc_manual214',raw);if(!parseSave214(raw))localStorage.removeItem(SAVE);}begin(false);}catch(e){saveIssue214('เริ่มเกมใหม่ไม่ได้ · สำรองเซฟก่อน');}}
function recoverSave214(){try{let s=parseSave214(localStorage.getItem('mickey_rc_manual214'))||parseSave214(localStorage.getItem('mickey_rc_previous214'));if(!s||!confirm('กู้คืนเซฟสำรองแทนเซฟปัจจุบันหรือไม่?'))return;replaceSave214(s);saveIssue214('กู้คืนแล้ว · เลือกเล่นต่อ');}catch(e){saveIssue214('กู้คืนไม่สำเร็จ · เซฟเดิมยังอยู่');}}
function bindRC214(){
 $('start').onclick=startGame214;$('continue').onclick=()=>{if(getSave214())begin(true);else refreshSave214();};$('recover214').onclick=recoverSave214;
 $('exportRaw214').onclick=()=>{try{let raw=localStorage.getItem(SAVE);if(!raw)return;let u=URL.createObjectURL(new Blob([raw],{type:'application/json'})),a=document.createElement('a');a.href=u;a.download='mickey-save-raw.json';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),30000);}catch(e){saveIssue214('ส่งออกไม่สำเร็จ');}};
 const background=()=>{if(mode==='play'){save();clearInput();}};document.addEventListener('visibilitychange',()=>{if(document.hidden)background()});window.addEventListener('pagehide',background);window.addEventListener('blur',()=>{if(mode==='play')clearInput()});refreshSave214();
}
'''

def core(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a));html=html.replace(a,b,1)
 rep("function getSave(){try{return JSON.parse(localStorage.getItem(SAVE)||'null')}catch(e){return null}}",RC_JS+'\nfunction getSave(){return getSave214()}')
 rep('function save(){try{localStorage.setItem(SAVE,JSON.stringify({','function save(){try{writeSave214(JSON.stringify({')
 rep('crystals:crystals.map(r=>r.taken)}))}catch(e){}}','crystals:crystals.map(r=>r.taken)}))}catch(e){saveIssue214(\'บันทึกไม่สำเร็จ · กรุณาสำรองเซฟ\');}}')
 rep('player.z=clamp(Number(s.z)||-19,-34,91);','player.z=clamp(s.z,-34,90);player.vy=0;player.energy=100;')
 # A saved position can become obstructed after changing maps or upgrading versions.
 rep('updateHUD();updateCombatHUD()}\nconst count=arr=>','if(!canMove(player.x,player.z)){let p=nearWalk212(player.x,player.z);if(p){player.x=p[0];player.z=p[1];}else if(area26===\'main\'){player.x=0;player.z=-19;}else{let cp=checkpoints211[area26]||[0,-9];enter26(area26,...cp,false);}}player.y=floorAt(player.x,player.z);eye=[player.x,player.y+4,player.z-7];at=[player.x,player.y+1.45,player.z];updateHUD();updateCombatHUD()}\nconst count=arr=>')
 rep("$('start').onclick=()=>begin(false);$('continue').onclick=()=>begin(true);",'bindRC214();')
 rep("if(!s||s.v!==1||!Array.isArray(s.rings)||s.rings.length!==24||!Array.isArray(s.crystals)||s.crystals.length!==3||!Number.isFinite(s.quest)||s.quest<0||s.quest>3||!Number.isFinite(s.x)||!Number.isFinite(s.z))throw Error('format');if(getSave()&&!window.confirm('นำเข้าเซฟนี้แทนเซฟปัจจุบันหรือไม่?'))return;localStorage.setItem(SAVE,JSON.stringify(s));", "if(!validSave214(s))throw Error('format');if(localStorage.getItem(SAVE)&&!window.confirm('นำเข้าเซฟนี้แทนเซฟปัจจุบันหรือไม่? ระบบจะสำรองเซฟเดิม'))return;replaceSave214(s);")
 rep('<div id="backup283">','<p id="saveState214" class="foot" aria-live="polite"></p><div style="display:flex;gap:5px;justify-content:center"><button id="recover214" class="secondary" disabled>กู้คืนเซฟสำรอง</button><button id="exportRaw214" class="secondary">ส่งออกเซฟดิบ</button></div><div id="backup283">')
 rep("$('continue').classList.toggle('hide',!getSave())}","refreshSave214()}")
 # Reset inputs when browser loses focus and stop attack update after respawn.
 rep("function enemyActive(e){if(e.kind210==='final'", "function enemyActive(e){if(!e||!Number.isFinite(e.hp))return false;if(e.kind210==='final'")
 return html

def patch(html):
 html=core(html)
 assert html.count('ADVENTURE · v2.13 ONLINE READY')==1
 html=html.replace('ADVENTURE · v2.13 ONLINE READY','ADVENTURE · v2.14 RELEASE CANDIDATE')
 # Reuse the stronger validator for cloud import and backup corrupted local data too.
 a=html.index('function validSave213(s){');b=html.index('function achievements213(s){',a)
 html=html[:a]+'function validSave213(s){return validSave214(s)}\n'+html[b:]
 a=html.index('function replaceLocal213(s){');b=html.index('function bindCloud213(){',a)
 html=html[:a]+"function replaceLocal213(s){if(!validSave214(s))throw Error('รูปแบบเซฟไม่รองรับ');let old=localStorage.getItem(SAVE);if(old)localStorage.setItem('mickey_cloud_backup213',old);replaceSave214(s);}\n"+html[b:]
 return html.replace('?v=2.13','?v=2.14').replace("safe.searchParams.set('v','2.13')","safe.searchParams.set('v','2.14')")

def build_v214(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v213.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v213-core','mickey-v214-core'),encoding='utf-8');print('v2.14 RC: strict save shape, rollback, confirmed restart, background saves, shared cloud validation',flush=True)
