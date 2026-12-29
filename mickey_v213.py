from pathlib import Path
import os, json, re, base64
JS=r'''
const cloud213={config:null,token:null,user:null,remote:null,checked:false,busy:false};
const arr213=a=>Array.isArray(a)?a:[];
function validSave213(s){
 return !!s&&typeof s==='object'&&s.v===1&&Array.isArray(s.rings)&&s.rings.length===24&&Array.isArray(s.crystals)&&s.crystals.length===3&&Number.isInteger(s.quest)&&s.quest>=0&&s.quest<=3&&Number.isFinite(s.x)&&Number.isFinite(s.z)&&Math.abs(s.x)<10000&&Math.abs(s.z)<10000&&JSON.stringify(s).length<=90000;
}
function achievements213(s){
 const rings=arr213(s?.rings).filter(Boolean).length,crystals=arr213(s?.crystals).filter(Boolean).length,mem=arr213(s?.journal211?.mem).length,way=arr213(s?.journal211?.waypoints).length,pads=arr213(s?.party212?.solved).length,bond=Number(s?.party212?.bond)||0,loot=arr213(s?.expansion26?.loot).length;
 return [['first','ออกผจญภัยครั้งแรก',s?1:0,1],['rings','นักสะสมแหวน',rings,24],['crystals','ผลึกความทรงจำ',crystals,3],['ending','คำสัญญาของเรา',s?.won===true?1:0,1],['treasure','นักล่าสมบัติ',loot,14],['memory','สมุดความทรงจำ',mem,18],['travel','นักเดินทาง',way,11],['pair','เพื่อนร่วมใจ',pads,4],['bond','สายใยไม่สิ้นสุด',bond,100]];
}
function cloudMsg213(message){$('cloudStatus213').textContent=message;}
function renderCloud213(){
 let s=getSave(),a=achievements213(s),box=$('achievementRows213');box.replaceChildren();
 for(let [id,name,n,max] of a){const row=document.createElement('div');row.className='rpgRow27';const title=document.createElement('b'),progress=document.createElement('span');title.textContent=(n>=max?'✓ ':'○ ')+name;progress.textContent=Math.min(max,n)+'/'+max;row.append(title,progress);box.appendChild(row);}
 $('achievementCount213').textContent=a.filter(x=>x[2]>=x[3]).length+'/'+a.length+' Achievement';
 $('cloudAuth213').hidden=!!cloud213.user||!cloud213.config;
 $('cloudActions213').hidden=!cloud213.user;
 $('cloudIdentity213').textContent=cloud213.user?'บัญชี: '+(cloud213.user.email||'ผู้เล่น'):'ยังไม่ได้เข้าสู่ระบบ';
 $('cloudLocal213').textContent=s?'เซฟบนเครื่อง: ภารกิจ '+s.quest+' / 3 · ความทรงจำ '+arr213(s.journal211?.mem).length+'/18':'ยังไม่มีเซฟบนเครื่อง';
 $('cloudRemote213').textContent=!cloud213.checked?'ยังไม่ได้ตรวจสอบเซฟ Cloud':cloud213.remote?'Cloud revision '+cloud213.remote.revision+' · '+new Date(cloud213.remote.updated_at).toLocaleString():'ยังไม่มีเซฟ Cloud';
 $('cloudPush213').disabled=cloud213.busy||!cloud213.checked||!validSave213(s);
 $('cloudPull213').disabled=cloud213.busy||!cloud213.checked||!cloud213.remote;
 $('cloudCheck213').disabled=cloud213.busy;
 $('cloudRestore213').disabled=!localStorage.getItem('mickey_cloud_backup213');
}
async function request213(path,options={}){
 if(!cloud213.config)throw Error('Cloud ยังไม่ได้ตั้งค่า');
 const {url,key}=cloud213.config;
 const response=await fetch(url+path,{...options,cache:'no-store',headers:{apikey:key,Authorization:'Bearer '+(cloud213.token||key),'Content-Type':'application/json',...(options.headers||{})}});
 let data;try{data=await response.json();}catch(e){data=null;}
 if(!response.ok){if(response.status===401){cloud213.token=null;cloud213.user=null;cloud213.remote=null;cloud213.checked=false;}throw Error(data?.message==='save_conflict'?'เซฟ Cloud เปลี่ยนไป กรุณาตรวจสอบใหม่':response.status===401?'กรุณาเข้าสู่ระบบอีกครั้ง':'ดำเนินการไม่สำเร็จ ('+response.status+')');}
 return data;
}
async function runCloud213(fn){if(cloud213.busy)return;cloud213.busy=true;renderCloud213();for(let el of $('cloudAuth213').querySelectorAll('button'))el.disabled=true;$('cloudLogout213').disabled=true;$('cloudRestore213').disabled=true;$('cloudClose213').disabled=true;
 try{await fn();}catch(e){cloudMsg213(e.message||'เชื่อมต่อไม่สำเร็จ');}finally{cloud213.busy=false;for(let el of $('cloudAuth213').querySelectorAll('button'))el.disabled=false;$('cloudLogout213').disabled=false;$('cloudClose213').disabled=false;renderCloud213();}
}
async function checkCloud213(){cloud213.checked=false;cloud213.remote=null;const data=await request213('/rest/v1/mickey_saves?select=revision,updated_at,payload&limit=1');if(!Array.isArray(data))throw Error('ข้อมูล Cloud ไม่ถูกต้อง');if(data[0]&&!validSave213(data[0].payload))throw Error('รูปแบบเซฟ Cloud ไม่รองรับ');cloud213.remote=data[0]||null;cloud213.checked=true;}
async function openCloud213(){
 if(mode!=='menu')return;overlay('cloudPanel213',true);renderCloud213();
 await runCloud213(async()=>{if(!cloud213.config){const response=await fetch('./cloud213.json',{cache:'no-store'});if(!response.ok)throw Error('ไม่พบการตั้งค่า Cloud');const c=await response.json();if(!c.url||!c.key){cloudMsg213('Cloud Save ยังไม่ได้เชื่อมฐานข้อมูล · Achievement และเซฟในเครื่องยังใช้งานได้');return;}if(!/^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(c.url))throw Error('ที่อยู่ Cloud ไม่ถูกต้อง');cloud213.config=c;}if(cloud213.user){await checkCloud213();cloudMsg213('ตรวจสอบ Cloud แล้ว');}else cloudMsg213('เข้าสู่ระบบเพื่อใช้งาน Cloud Save');});
}
async function authCloud213(signup){
 await runCloud213(async()=>{let email=$('cloudEmail213').value.trim(),password=$('cloudPassword213').value;$('cloudPassword213').value='';if(!email.includes('@')||email.length>254||password.length<8||password.length>128)throw Error('กรอกอีเมลและรหัสผ่าน 8–128 ตัวอักษร');const data=await request213(signup?'/auth/v1/signup':'/auth/v1/token?grant_type=password',{method:'POST',body:JSON.stringify({email,password})});if(!data?.access_token){cloudMsg213('ตรวจอีเมลยืนยันบัญชี แล้วกลับมาเข้าสู่ระบบ');return;}cloud213.token=data.access_token;cloud213.user=data.user;cloud213.checked=false;cloud213.remote=null;await checkCloud213();cloudMsg213('เข้าสู่ระบบสำเร็จ · เลือกอัปโหลดหรือกู้คืนเซฟเอง');});
}
function replaceLocal213(s){if(!validSave213(s))throw Error('รูปแบบเซฟไม่รองรับ');const current=getSave();if(current){localStorage.setItem('mickey_cloud_backup213',JSON.stringify(current));}localStorage.setItem(SAVE,JSON.stringify(s));$('continue').classList.remove('hide');}
function bindCloud213(){
 $('cloud213').onclick=openCloud213;$('cloudClose213').onclick=()=>{if(!cloud213.busy){$('cloudPassword213').value='';overlay('cloudPanel213',false);}};
 $('cloudLogin213').onclick=()=>authCloud213(false);$('cloudSignup213').onclick=()=>authCloud213(true);
 $('cloudCheck213').onclick=()=>runCloud213(async()=>{await checkCloud213();cloudMsg213('ตรวจสอบเซฟ Cloud ล่าสุดแล้ว');});
 $('cloudPush213').onclick=()=>runCloud213(async()=>{const s=getSave();if(!cloud213.user||!cloud213.checked||!validSave213(s))return;if(!confirm(cloud213.remote?'อัปโหลดเซฟเครื่องนี้ทับเซฟ Cloud ที่ตรวจสอบล่าสุดหรือไม่?':'สร้างเซฟ Cloud จากเครื่องนี้หรือไม่?'))return;let expected=cloud213.remote?.revision||0;try{await request213('/rest/v1/rpc/mickey_put_save',{method:'POST',body:JSON.stringify({p_expected:expected,p_payload:s})});}finally{cloud213.checked=false;cloud213.remote=null;}await checkCloud213();cloudMsg213('อัปโหลดเซฟสำเร็จ');});
 $('cloudPull213').onclick=()=>runCloud213(async()=>{if(!cloud213.checked||!cloud213.remote)return;let revision=cloud213.remote.revision;await checkCloud213();if(cloud213.remote?.revision!==revision)throw Error('เซฟ Cloud เปลี่ยนไป กรุณาตรวจสอบใหม่');if(!confirm('ใช้เซฟ Cloud แทนเซฟในเครื่องหรือไม่? ระบบจะเก็บสำเนาเซฟเดิมก่อน'))return;replaceLocal213(cloud213.remote.payload);cloudMsg213('กู้คืนเซฟแล้ว · กลับไปเลือกเล่นต่อ');});
 $('cloudRestore213').onclick=()=>runCloud213(async()=>{let old=JSON.parse(localStorage.getItem('mickey_cloud_backup213')||'null');if(!validSave213(old)||!confirm('กู้คืนสำเนาเซฟก่อนหน้านี้หรือไม่?'))return;replaceLocal213(old);cloudMsg213('กู้คืนสำเนาแล้ว · เลือกเล่นต่อ');});
 $('cloudLogout213').onclick=()=>runCloud213(async()=>{try{if(cloud213.token)await request213('/auth/v1/logout',{method:'POST'});}finally{cloud213.token=null;cloud213.user=null;cloud213.remote=null;cloud213.checked=false;cloudMsg213('ออกจากระบบแล้ว · เซฟบนเครื่องยังอยู่');}});
 window.__online213=()=>({configured:!!cloud213.config,signedIn:!!cloud213.user,checked:cloud213.checked,revision:cloud213.remote?.revision||0,achievements:achievements213(getSave()).filter(x=>x[2]>=x[3]).length});
}
'''
PANEL=r'''<div class="overlay hidden" id="cloudPanel213" style="z-index:25"><div class="panel" style="width:min(480px,94vw);max-height:93dvh;overflow:auto;touch-action:pan-y;text-align:left"><h2>บัญชีและ Achievement</h2><p id="cloudStatus213" role="status">กำลังตรวจสอบการตั้งค่า</p><p id="cloudIdentity213"></p><p id="cloudLocal213"></p><p id="cloudRemote213"></p><div id="cloudAuth213" hidden><label for="cloudEmail213">อีเมล</label><input id="cloudEmail213" type="email" autocomplete="email" maxlength="254" style="width:100%"><label for="cloudPassword213">รหัสผ่าน</label><input id="cloudPassword213" type="password" autocomplete="current-password" maxlength="128" style="width:100%"><button class="secondary" id="cloudLogin213">เข้าสู่ระบบ</button><button class="secondary" id="cloudSignup213">สมัครบัญชี</button></div><div id="cloudActions213" hidden><button class="secondary" id="cloudCheck213">ตรวจสอบเซฟล่าสุด</button><button class="secondary" id="cloudPush213" disabled>อัปโหลดเซฟ</button><button class="secondary" id="cloudPull213" disabled>กู้คืน Cloud Save</button><button class="secondary" id="cloudLogout213">ออกจากระบบ</button></div><button class="secondary" id="cloudRestore213" disabled>กู้คืนเซฟก่อนหน้า</button><h3 id="achievementCount213"></h3><div id="achievementRows213"></div><button class="primary" id="cloudClose213">กลับเมนู</button></div></div>'''
def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a))
  html=html.replace(a,b,1)
 rep('ADVENTURE · v2.12 COMPANION SYSTEM','ADVENTURE · v2.13 ONLINE READY')
 rep('function drawEnemies(){',JS+'\nfunction drawEnemies(){')
 rep('<div id="backup283">','<button class="secondary" id="cloud213">บัญชี / Achievement</button><div id="backup283">')
 rep('<div class="overlay hidden" id="paused">',PANEL+'<div class="overlay hidden" id="paused">')
 rep("$('swap212').onclick=swap212;", "bindCloud213();$('swap212').onclick=swap212;")
 return html.replace('?v=2.12','?v=2.13').replace("safe.searchParams.set('v','2.12')","safe.searchParams.set('v','2.13')")
def public_config():
 url=os.environ.get('MICKEY_SUPABASE_URL','').rstrip('/')
 key=os.environ.get('MICKEY_SUPABASE_PUBLIC_KEY','')
 if not url or not key:return {}
 if not re.fullmatch(r'https://[a-z0-9-]+\.supabase\.co',url):raise ValueError('Invalid Supabase URL')
 if not key.startswith('sb_publishable_'):
  try:
   payload=key.split('.')[1]
   role=json.loads(base64.urlsafe_b64decode(payload+'='*(-len(payload)%4))).get('role')
  except Exception:raise ValueError('Use only public Supabase anon or publishable key') from None
  if role!='anon':raise ValueError('Never publish private Supabase service credentials')
 return {'url':url,'key':key}
def build_v213(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old)
 (p.parent/'v212.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8')
 (p.parent/'cloud213.json').write_text(json.dumps(public_config()),encoding='utf-8')
 sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v212-core','mickey-v213-core'),encoding='utf-8')
 print('v2.13: offline achievements and opt-in cloud save UI; configured public auth endpoint required',flush=True)
