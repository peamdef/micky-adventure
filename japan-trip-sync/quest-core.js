/* Quest engine: derived XP, no duplicate awards, demo state never saved. */
(function(){'use strict';
const smart=window.JPSmart,ice=[["5","Asakusa","Suzukien Asakusa Honten","Matcha No. 3 vs No. 7","900 ¥"],["2","Aoyama / Omotesando–Shibuya","Nanaya Aoyama","Matcha No. 7 / hojicha","700 ¥"],["2","Shibuya / Kamiyamacho","Shiroichi Shibuya","Milk nama-ice","650 ¥"],["1","Shinjuku","Premium Mario Gelateria — Isetan","Pistachio / seasonal fruit","650 ¥"],["6","Ginza","Venchi Ginza","Pistachio / chocolate","1,000 ¥"],["6","Tokyo Bay / Odaiba","Hobson's — Aqua City Odaiba","Chocolate / seasonal flavor","600 ¥"],["7","Ikebukuro / West","gelato pique cafe creperie — Lumine Ikebukuro","Milk / seasonal gelato","650 ¥"],["7","Ikebukuro / East","Baskin-Robbins — Sunshine City","Matcha / seasonal Japanese flavor","500 ¥"]],CHECK='jp27-live-checkins-v1',ICE='jp27-quest',BRANCH='jp27-live-branch';
const titles=['Arrival unlocked','Harajuku street explorer','Fuji adventurer','Snow expedition','Akiba collector','Tokyo Bay explorer','Last day memories'];
const names=['New Traveler','Tokyo Rookie','Urban Explorer','Snow Pathfinder','Akiba Hunter','Winter Adventurer','Japan Voyager','Neon Legend'];
const normalize=x=>String(x||'').toLowerCase().normalize('NFKC').replace(/[^\p{L}\p{N}]/gu,'');
const dayDate=d=>'2027-02-'+(20+d);
function jst(now=new Date()){return new Date(now.getTime()+9*3600000).toISOString().slice(0,10)}
function read(k){try{const x=JSON.parse(localStorage.getItem(k)||'{}');return x&&typeof x==='object'&&!Array.isArray(x)?x:{}}catch{return {}}}
function getBranch(){try{const b=localStorage.getItem(BRANCH);return ['a','b','c'].includes(b)?b:'a'}catch{return 'a'}}
function save(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true}catch{return false}}
function candidates(day,branch,alts){const list=smart.rows(day,branch);return smart.apply(list,alts).filter(r=>['visit','option','meal'].includes(r.s[6])).map(r=>({key:r.key,day,name:r.s[1],time:r.s[0],detail:r.s[2],kind:r.s[6],stamp:normalize(r.s[1]),alternative:!!r.alternative}));}
function allCandidates(alts){let seen=new Set(),list=[];for(let day=0;day<7;day++)for(const b of day===5?['a','b','c']:['a'])for(const r of candidates(day,b,alts)){if(!seen.has(r.key)){seen.add(r.key);list.push(r)}}return list}
function target(day,branch,alts){return Math.min(3,new Set(candidates(day,branch,alts).map(r=>r.stamp)).size)}
function evaluate({checks={},iceChecks={},branch='a',alts={},date='9999-12-31'}={}){
const all=allCandidates(alts),visited=all.filter(r=>dayDate(r.day)<=date&&checks[r.key]==='done'),stamps=new Map();for(const r of visited){if(!stamps.has(r.stamp))stamps.set(r.stamp,r)}
const days=Array.from({length:7},(_,day)=>{const done=new Set(visited.filter(r=>r.day===day).map(r=>r.stamp)).size,goal=target(day,branch,alts);return {day,title:titles[day],done,goal,clear:goal>0&&done>=goal}});
const sweets=ice.map((r,i)=>({id:i,day:Number(r[0])-1,zone:r[1],name:r[2],flavor:r[3],cost:r[4],done:dayDate(Number(r[0])-1)<=date&&iceChecks[i]===true}));
const cleared=days.filter(d=>d.clear).length,iceCount=sweets.filter(x=>x.done).length,stampCount=stamps.size,xp=stampCount*50+iceCount*80+cleared*100,level=1+Math.floor(xp/300);
const achievements=[['first','初旅','First Step','ตราประทับแรก',stampCount,1],['five','旅人','Tokyo Explorer','สะสม 5 สถานที่',stampCount,5],['ten','探検','Stamp Hunter','สะสม 10 สถานที่',stampCount,10],['twenty','伝説','Neon Voyager','สะสม 20 สถานที่',stampCount,20],['snow','雪','Snow Pathfinder','เช็กอินกิจกรรมวัน GALA',days[3].done,1],['akiba','秋葉','Akiba Collector','เช็กอิน 3 สถานที่ไม่ซ้ำใน Day 5',days[4].done,3],['ice','甘味','Sweet Tooth','ลองไอศกรีม 3 ร้าน',iceCount,3],['ice8','氷','Gelato Legend','ลองครบ 8 ร้าน',iceCount,8],['daily','完了','Daily Champion','เคลียร์ภารกิจรายวัน 3 วัน',cleared,3],['all','制覇','Winter Expedition','เคลียร์ภารกิจครบ 7 วัน',cleared,7]].map(([id,kanji,title,desc,n,goal])=>({id,kanji,title,desc,n,goal,unlocked:n>=goal}));
return {xp,level,rank:names[Math.min(names.length-1,level-1)],progress:xp%300,next:300-xp%300,stamps:Array.from(stamps.values()),stampCount,days,sweets,iceCount,cleared,achievements};
}
function real(now=new Date()){return evaluate({checks:read(CHECK),iceChecks:read(ICE),branch:getBranch(),alts:smart.read(),date:jst(now)})}
function markCheck(key,done,now=new Date()){const r=allCandidates(smart.read()).find(x=>x.key===key);if(!r||jst(now)<dayDate(r.day))return false;const v=read(CHECK);if(done)v[key]='done';else if(v[key]==='done')delete v[key];return save(CHECK,v)}
function markIce(i,done,now=new Date()){if(!Number.isInteger(i)||!ice[i]||jst(now)<dayDate(Number(ice[i][0])-1))return false;const v=read(ICE);v[i]=!!done;return save(ICE,v)}
window.JPQuest={CHECK,ICE,BRANCH,ice,titles,jst,dayDate,read,getBranch,candidates,allCandidates,target,evaluate,real,markCheck,markIce};
})();