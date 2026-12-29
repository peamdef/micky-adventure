from pathlib import Path

RPG=r'''
// Phase 8: achievements are the EXP source of truth, so migrated saves and reloads never double-award.
const gear27={glove:{name:'ถุงมือผู้พิทักษ์',slot:'weapon',price:90,desc:'พลังโจมตีหมัด +1'},vest:{name:'เสื้อเกราะผ้า',slot:'armor',price:110,desc:'ลดความเสียหาย 20%'},charm:{name:'จี้วิญญาณ',slot:'charm',price:100,desc:'Spirit Burst แรงขึ้น 1'}};
const skills27={power:{name:'Power Paw',desc:'หมัด +1 ต่อระดับ'},guard:{name:'Forest Guard',desc:'ลดความเสียหาย 10% ต่อระดับ'},spirit:{name:'Spirit Mastery',desc:'เวทใช้ Spirit ลด 5 และคูลดาวน์ลด 0.5 วิ/ระดับ'}};
let rpg27={spent:0,potions:1,owned:[],equipped:{weapon:null,armor:null,charm:null},skills:{power:0,guard:0,spirit:0}},tab27='stats',lastLevel27=1,lastHUD27='';
function xp27(){return count(rings)*10+count(crystals)*35+enemies.filter(e=>e.hp<=0).length*25+loot26.length*30+runes26.length*15+(boss25.dead?150:0)+(quest>=1?40:0)+(quest>=2?60:0)+(won?100:0)}
function level27(){return Math.min(10,1+Math.floor(xp27()/100))}
function points27(){return Math.max(0,level27()-1-Object.values(rpg27.skills).reduce((a,b)=>a+b,0))}
function earned27(){return gold26}
function wallet27(){return Math.max(0,earned27()-rpg27.spent)}
function resetRPG27(s){let q=s?.rpg27||{},int=(v,lo,hi)=>Math.max(lo,Math.min(hi,Math.floor(Number(v)||0)));rpg27={spent:int(q.spent,0,500),potions:q.potions===undefined?1:int(q.potions,0,9),owned:Object.keys(gear27).filter(k=>q.owned?.includes(k)),equipped:{weapon:null,armor:null,charm:null},skills:{power:0,guard:0,spirit:0}};for(let k of rpg27.owned){let slot=gear27[k].slot;if(q.equipped?.[slot]===k)rpg27.equipped[slot]=k}let budget=level27()-1;for(let k of Object.keys(skills27)){let v=int(q.skills?.[k],0,Math.min(3,budget));if(level27()<4)v=Math.min(v,1);if(level27()<7)v=Math.min(v,2);rpg27.skills[k]=v;budget-=v;}rpg27.spent=Math.min(earned27(),Math.max(rpg27.spent,rpg27.owned.reduce((n,k)=>n+gear27[k].price,0)));lastLevel27=level27();lastHUD27='';}
function attack27(){return rpg27.skills.power+(rpg27.equipped.weapon==='glove'?1:0)}
function defense27(){return .10*rpg27.skills.guard+(rpg27.equipped.armor==='vest'?.20:0)}
function spiritCost27(){return 50-5*rpg27.skills.spirit}
function spiritCooldown27(){return 5-.5*rpg27.skills.spirit}
function spellBonus27(){return rpg27.equipped.charm==='charm'?1:0}
function shopNear27(){return area26==='main'&&quest>=1&&dist(player.x,player.z,npcX,npcZ)<4}
function hud27(){let xp=xp27(),lv=level27(),gold=wallet27(),key=[xp,lv,gold,rpg27.potions].join(':');if(key!==lastHUD27){lastHUD27=key;$('rpgHUD27').textContent='LV '+lv+' · EXP '+(lv===10?'MAX':xp%100+'/100')+' · '+gold+' G';$('xpFill27').style.width=(lv===10?100:xp%100)+'%';}if(lv>lastLevel27){lastLevel27=lv;toast('LEVEL UP! LV '+lv+' · ได้แต้มสกิลเพิ่ม');tone(660,.19,'triangle',.13,0,1.2,'fx');tone(880,.3,'sine',.13,.15,1,'fx');}else lastLevel27=lv;}
function usePotion27(){if(!['play','rpg'].includes(mode)||rpg27.potions<=0||player.hp>=100)return;rpg27.potions--;player.hp=Math.min(100,player.hp+40);pickupSfx();toast('ใช้ขนมฟื้นพลัง +40 HP');updateCombatHUD();hud27();save();if(mode==='rpg')renderRPG27();}
function buy27(k){if(mode!=='rpg'||!shopNear27())return;let price=k==='potion'?20:gear27[k]?.price;if(!price||wallet27()<price)return;if(k==='potion'){if(rpg27.potions>=9)return;rpg27.potions++;}else{if(rpg27.owned.includes(k))return;rpg27.owned.push(k);rpg27.equipped[gear27[k].slot]=k;}rpg27.spent+=price;pickupSfx();save();hud27();renderRPG27();}
function equip27(k){if(mode!=='rpg'||!rpg27.owned.includes(k))return;let slot=gear27[k].slot;rpg27.equipped[slot]=rpg27.equipped[slot]===k?null:k;save();renderRPG27();}
function learn27(k){if(mode!=='rpg'||!skills27[k])return;let n=rpg27.skills[k];if(n>=3||points27()<1||level27()<[2,4,7][n])return;rpg27.skills[k]++;pickupSfx();save();renderRPG27();}
function openRPG27(tab='stats'){if(mode!=='play')return;clearInput();mode='rpg';tab27=tab;save();overlay('rpg27',true);renderRPG27();}
function closeRPG27(){if(mode!=='rpg')return;overlay('rpg27',false);mode='play';clearInput();updateCombatHUD();hud27();}
function renderRPG27(){let lv=level27(),xp=xp27();$('rpgTitle27').textContent='มิกกี้ · LV '+lv+' · '+wallet27()+' G';$('rpgInfo27').textContent='EXP '+xp+' · แต้มสกิล '+points27()+' · HP '+Math.ceil(player.hp)+'/100';for(let k of ['stats','skills','bag','shop'])$('tab27'+k).classList.toggle('active27',k===tab27);let rows=[];function row(name,desc,label,fn,disabled=false){rows.push({name,desc,label,fn,disabled})}
 if(tab27==='stats'){row('พลังโจมตี','หมัดพื้นฐาน 1/1/2 · โบนัส +'+attack27(),'');row('พลังป้องกัน','ลดความเสียหาย '+Math.round(defense27()*100)+'%','');row('Spirit Burst','ใช้ '+spiritCost27()+' Spirit · คูลดาวน์ '+spiritCooldown27()+' วิ · โบนัส '+spellBonus27(),'');}
 if(tab27==='skills')for(let [k,v] of Object.entries(skills27)){let n=rpg27.skills[k];row(v.name+' '+n+'/3',v.desc,n>=3?'เต็มแล้ว':level27()<[2,4,7][n]?'LV '+[2,4,7][n]:'เรียน 1 SP',()=>learn27(k),n>=3||points27()<1||level27()<[2,4,7][n]);}
 if(tab27==='bag'){row('ขนมฟื้นพลัง ×'+rpg27.potions,'ฟื้น HP 40','ใช้',usePotion27,rpg27.potions<=0||player.hp>=100);for(let [k,v] of Object.entries(gear27)){let has=rpg27.owned.includes(k),on=rpg27.equipped[v.slot]===k;row(v.name,v.desc,has?(on?'ถอด':'สวม'):'ยังไม่มี',()=>equip27(k),!has)}}
 if(tab27==='shop'){if(!shopNear27())row('ร้านค้าปุยปุย','กลับไปใกล้ปุยปุยในหมู่บ้านเพื่อซื้อของ','');else{row('ขนมฟื้นพลัง','HP +40 · มี '+rpg27.potions+'/9','20 G',()=>buy27('potion'),wallet27()<20||rpg27.potions>=9);for(let [k,v] of Object.entries(gear27))row(v.name,v.desc,rpg27.owned.includes(k)?'ซื้อแล้ว':v.price+' G',()=>buy27(k),rpg27.owned.includes(k)||wallet27()<v.price);}}
 let box=$('rpgRows27');box.replaceChildren();for(let r of rows){let item=document.createElement('div');item.className='rpgRow27';let text=document.createElement('div'),name=document.createElement('b'),desc=document.createElement('small');name.textContent=r.name;desc.textContent=r.desc;text.append(name,desc);item.appendChild(text);if(r.label){let b=document.createElement('button');b.textContent=r.label;b.disabled=r.disabled;b.onclick=r.fn;item.appendChild(b)}box.appendChild(item);}}
'''
CSS='''#rpgHUD27{font-size:10px;color:#f7dda2;white-space:nowrap}#xpTrack27{height:4px;background:#283e35;border-radius:4px;overflow:hidden}#xpFill27{height:100%;background:#e4b962;width:0}#rpg27 .panel{width:min(520px,94vw);padding:12px 15px;text-align:left;max-height:96dvh;overflow:auto}#rpg27 h2{font-size:18px;margin:0 0 3px}#rpgInfo27{font-size:11px;color:#c6dfd5}#rpgTabs27{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin:7px 0}#rpg27 button{padding:6px 8px;font-size:12px;min-height:32px;margin:0;width:auto;white-space:nowrap}#rpg27 button:disabled{opacity:.5}#rpg27 .active27{background:#dfba71;color:#20362b}.rpgRow27{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:5px 0;border-bottom:1px solid #ffffff20}.rpgRow27 b,.rpgRow27 small{display:block;font-size:12px}.rpgRow27 small{font-size:10px;color:#bfd5cb}#closeRPG27{margin-top:8px!important;width:100%!important}@media(max-height:440px){#rpg27 .panel{padding:7px 12px}#rpg27 h2{font-size:15px}#rpgTabs27{margin:4px 0}.rpgRow27{padding:3px 0}#rpg27 button{min-height:28px;padding:4px 7px}#closeRPG27{margin-top:4px!important}}'''
PANEL='''<div class="overlay hidden" id="rpg27"><div class="panel"><h2 id="rpgTitle27">มิกกี้</h2><div id="rpgInfo27"></div><div id="rpgTabs27"><button id="tab27stats">สถานะ</button><button id="tab27skills">สกิล</button><button id="tab27bag">กระเป๋า</button><button id="tab27shop">ร้านค้า</button></div><div id="rpgRows27"></div><button class="primary" id="closeRPG27">กลับเกม</button></div></div>'''

def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:100],html.count(a))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.6.1 MOBILE COMPATIBILITY','ADVENTURE · v2.7 HERO PROGRESSION')
    rep('</style></head>',CSS+'</style></head>')
    rep('<div id="explore26">','<div id="rpgHUD27">LV 1 · EXP 0/100 · 0 G</div><div id="xpTrack27"><div id="xpFill27"></div></div><div id="explore26">')
    rep('<button id="pause" aria-label="พักเกม">','<button id="bag27" aria-label="กระเป๋าและสกิล">RPG</button><button id="pause" aria-label="พักเกม">')
    rep('<div class="overlay hidden" id="paused">',PANEL+'<div class="overlay hidden" id="paused">')
    rep('function drawEnemies(){',RPG+'\nfunction drawEnemies(){')
    rep('yaw:player.yaw,quest,won,hp:player.hp,','rpg27,yaw:player.yaw,quest,won,hp:player.hp,')
    rep('restore26(s);updateHUD();updateCombatHUD()}','resetRPG27(s);restore26(s);updateHUD();updateCombatHUD()}')
    rep('camYaw=0;updateHUD();save()}overlay(\'menu\',false);','camYaw=0;resetRPG27(null);updateHUD();save()}overlay(\'menu\',false);')
    rep("'ชนะผู้พิทักษ์ป่าก่อนเข้าวิหาร';hud26();}","'ชนะผู้พิทักษ์ป่าก่อนเข้าวิหาร';hud26();hud27();}")
    rep("+'/8 · ทอง '+gold26+' · ตรา '","+'/8 · ทอง '+wallet27()+' · ตรา '")
    rep('damageEnemy25(e,a.damage);','damageEnemy25(e,a.damage+attack27());')
    rep('player.hp=Math.max(0,player.hp-dmg);','dmg=Math.max(1,Math.ceil(dmg*(1-defense27())));player.hp=Math.max(0,player.hp-dmg);')
    rep('spirit25-=50;skillCD25=5;','spirit25-=spiritCost27();skillCD25=spiritCooldown27();')
    assert html.count('spirit25<50')==2
    html=html.replace('spirit25<50','spirit25<spiritCost27()')
    rep('damageEnemy25(e,2);if(bossAvailable25()', 'damageEnemy25(e,2+spellBonus27());if(bossAvailable25()')
    rep('damageEnemy25(boss25,4);','damageEnemy25(boss25,4+spellBonus27());')
    rep("toast('ชนะศัตรู! ฟื้นพลัง +12');save();","toast('ชนะศัตรู! ฟื้นพลัง +12');hud27();save();")
    rep("else dialog('ปุยปุย','สู้ ๆ นะมิกกี้!',quest===1?'ลองเดินไปทางป่าและทะเลสาบ มีขนมวงอยู่ตามทาง ส่วนประตูภูเขาอยู่ทางเหนือสุด':'ไปที่วิหารบนภูเขาและใช้คริสตัลทั้งสามนะ!');","else openRPG27('shop');")
    rep("$('start').onclick=()=>begin(false);", "$('bag27').onclick=()=>openRPG27();$('closeRPG27').onclick=closeRPG27;for(let k of ['stats','skills','bag','shop'])$('tab27'+k).onclick=()=>{tab27=k;renderRPG27()};$('start').onclick=()=>begin(false);")
    rep("'shift','e','f','q','r','escape'","'shift','e','f','q','r','i','h','escape'")
    rep("if(k==='r')skillAction25();if(k==='escape'){if(mode==='play')pause();", "if(k==='r')skillAction25();if(k==='h'&&mode==='play')usePotion27();if(k==='i'){if(mode==='rpg')closeRPG27();else openRPG27()}if(k==='escape'){if(mode==='rpg')closeRPG27();else if(mode==='play')pause();")
    rep('combat25:{combo:combo25','rpg27:{level:level27(),xp:xp27(),points:points27(),gold:wallet27(),...rpg27},combat25:{combo:combo25')
    rep('>กลับ v2.5.2</a>','>กลับ v2.5.2</a><a class="legacy-link" href="./v261.html">กลับ v2.6.1</a>')
    html=html.replace('?v=2.6.1','?v=2.7').replace("safe.searchParams.set('v','2.6.1')","safe.searchParams.set('v','2.7')")
    return html

def build_v27(out):
    p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v261.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');print('v2.7 RPG progression and persistent shop; v2.6.1 retained',flush=True)
