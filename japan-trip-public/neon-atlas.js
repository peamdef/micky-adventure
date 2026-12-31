
/* JP27 Neon Atlas motion. Progressive enhancement: never blocks navigation or data rendering. */
(function(){
'use strict';
const doc=document,win=window,body=doc.body;
if(!body)return;
const reduce=win.matchMedia?win.matchMedia('(prefers-reduced-motion: reduce)'):{matches:false};
let stored='';try{stored=localStorage.getItem('jp27-motion')||''}catch{}
let mode=['on','balanced','off'].includes(stored)?stored:(win.innerWidth<=850?'balanced':'on');let enabled=mode!=='off'&&!reduce.matches;let heroVisible=true;
let observer=null,mutator=null,frame=0,active=true;
const $=id=>doc.getElementById(id),q=(s,r=doc)=>r.querySelector(s),qa=(s,r=doc)=>Array.from(r.querySelectorAll(s));
const pathname=location.pathname;
const page=pathname.endsWith('/shopping.html')?'shopping':pathname.endsWith('/journal.html')?'journal':pathname.endsWith('/connected.html')?'connected':pathname.endsWith('/install.html')?'install':pathname.endsWith('/quests.html')?'quests':pathname.endsWith('/expenses.html')?'expenses':pathname.endsWith('/smart.html')?'smart':pathname.endsWith('/live.html')?'live':pathname.endsWith('/train.html')?'train':pathname.endsWith('/zones.html')?'zones':pathname.endsWith('/maps.html')?'maps':'home';
body.dataset.jpPage=page;body.classList.add('jp-enhanced');
const icons={
quests:'<path d="M12 2l2.8 5.6 6.2.9-4.5 4.4 1 6.2-5.5-2.9-5.5 2.9 1-6.2L3 8.5l6.2-.9z"/>',
expenses:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3 9h18m-6 5h3"/>',
smart:'<path d="M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5z"/>',
live:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>',
home:'<path d="M3 10 12 3l9 7v10H3z"/><path d="M9 20v-7h6v7"/>',
maps:'<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3zM9 3v15M15 6v15"/>',
train:'<rect x="5" y="3" width="14" height="15" rx="4"/><path d="M5 10h14M8 18l-3 3m11-3 3 3M9 14h.01M15 14h.01"/>',
zones:'<path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
food:'<path d="M5 3v7c0 3 6 3 6 0V3M8 3v18M17 3c-2 2-3 4-3 7h5V3zM19 10v11"/>'
};
icons.shopping='<path d="M4 8h16l-1 13H5zM9 9V6a3 3 0 0 1 6 0v3"/>';icons.journal='<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 3v18m3-13h5m-5 4h5m-5 4h4"/>';icons.connected='<circle cx="8" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M2 20v-3a6 6 0 0 1 12 0v3M15 14a5 5 0 0 1 7 5v1"/>';icons.install='<path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>';icons.more='<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>';const nav=[['live','/live.html','Live'],['quests','/quests.html','Quest'],['smart','/smart.html','Smart'],['expenses','/expenses.html','เงิน'],['home','/#itinerary','แพลน'],['maps','/maps.html','แผนที่'],['train','/train.html','รถไฟ'],['zones','/zones.html','เที่ยว'],['food','/#food-pick','อาหาร'],['install','/install.html','ออฟไลน์'],['connected','/connected.html','กลุ่ม'],['journal','/journal.html','บันทึก'],['shopping','/shopping.html','ช้อป']];
const dock=doc.createElement('div');dock.className='jp-dock';dock.setAttribute('role','navigation');dock.setAttribute('aria-label','เมนูเดินทาง');
const mainKeys=['home','live','maps','train'];const linkItem=([k,u,l])=>'<a data-jp-nav="'+k+'" href="'+u+'"><svg viewBox="0 0 24 24" aria-hidden="true">'+icons[k]+'</svg><span>'+l+'</span></a>';
dock.innerHTML=mainKeys.map(k=>linkItem(nav.find(x=>x[0]===k))).join('')+'<button type="button" class="jp-more" aria-expanded="false" aria-controls="jp-tool-menu"><svg viewBox="0 0 24 24" aria-hidden="true">'+icons.more+'</svg><span>เพิ่มเติม</span></button>';body.appendChild(dock);
const menu=doc.createElement('div');menu.id='jp-tool-menu';menu.className='jp-tool-menu';menu.hidden=true;menu.innerHTML='<div class="jp-tool-title"><b>NEON ATLAS / เครื่องมือ</b><button type="button" aria-label="ปิดเมนู">✕</button></div><div class="jp-tool-grid">'+nav.filter(x=>!mainKeys.includes(x[0])).map(linkItem).join('')+'</div>';body.appendChild(menu);
const more=q('.jp-more',dock);function menuOpen(open,focus=false){menu.hidden=!open;more.setAttribute('aria-expanded',String(open));if(!open&&focus)more.focus()}
more.onclick=()=>menuOpen(menu.hidden);q('button',menu).onclick=()=>menuOpen(false,true);menu.addEventListener('click',ev=>{if(ev.target.closest('a'))menuOpen(false)});doc.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&!menu.hidden)menuOpen(false,true)});doc.addEventListener('pointerdown',ev=>{if(!menu.hidden&&!menu.contains(ev.target)&&!dock.contains(ev.target))menuOpen(false)});
function updateNav(){const key=page==='home'&&location.hash==='#food-pick'?'food':page;qa('[data-jp-nav]').forEach(a=>{if(a.dataset.jpNav===key)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});more.classList.toggle('jp-more-active',!mainKeys.includes(key));}
updateNav();win.addEventListener('hashchange',updateNav);
const progress=doc.createElement('div');progress.className='jp-progress';progress.setAttribute('aria-hidden','true');body.appendChild(progress);
function paintProgress(){frame=0;const max=Math.max(1,doc.documentElement.scrollHeight-win.innerHeight);progress.style.transform='scaleX('+Math.min(1,Math.max(0,win.scrollY/max))+')'}
win.addEventListener('scroll',()=>{if(!frame)frame=win.requestAnimationFrame(paintProgress)},{passive:true});win.addEventListener('resize',paintProgress);paintProgress();
const footer=q('.foot')||q('footer');const controls=doc.createElement('div');controls.className='jp-motion-control';controls.innerHTML='<span>Motion effects</span><select aria-label="ระดับเอฟเฟกต์"><option value="on">Cinematic</option><option value="balanced">Balanced</option><option value="off">Off</option></select><small>Neon Atlas</small>';
if(footer)footer.appendChild(controls);else body.appendChild(controls);
const toggle=q('select',controls);
function motionMode(){enabled=mode!=='off'&&!reduce.matches;body.classList.toggle('jp-motion-off',!enabled);body.classList.toggle('jp-motion-lite',mode==='balanced');toggle.value=reduce.matches?'off':mode;toggle.disabled=reduce.matches;qa('.jp-ambient i,.jp-spark').forEach(e=>e.remove());if(!enabled){qa('[data-jp-animated]').forEach(e=>{if(e.getAnimations)e.getAnimations().forEach(a=>a.cancel())})}else snow()}
toggle.addEventListener('change',()=>{mode=toggle.value;try{localStorage.setItem('jp27-motion',mode)}catch{}motionMode()});if(reduce.addEventListener)reduce.addEventListener('change',motionMode);
win.JPMotion={enabled:()=>enabled&&!reduce.matches,mode:()=>enabled?mode:'off'};
function snow(){if(!enabled||reduce.matches||doc.hidden||!heroVisible)return;const hero=$('home');if(!hero||q('.jp-ambient i',hero))return;let layer=q('.jp-ambient',hero);if(!layer){layer=doc.createElement('div');layer.className='jp-ambient';layer.setAttribute('aria-hidden','true');hero.appendChild(layer)}
const count=mode==='balanced'?5:win.innerWidth<=640?12:24;for(let i=0;i<count;i++){let el=doc.createElement('i');const seed=(i*73+17)%101;el.style.cssText='--x:'+seed+'%;--s:'+(2+i%4)+'px;--t:'+(11+i%9)+'s;--d:-'+(i*1.13%14).toFixed(2)+'s;--o:'+(0.18+i%5*.085)+';--drift:'+(i%2?1:-1)*(22+i%5*10)+'px';layer.appendChild(el)}}
const hero=$('home');if(hero){let label=doc.createElement('div');label.className='jp-coordinate';label.textContent='35°N / 139°E · JAPAN';hero.appendChild(label);let index=doc.createElement('div');index.className='jp-hero-index';index.textContent='NEON ATLAS / WINTER 2027';hero.appendChild(index);const k=q('.eyebrow',hero);if(k)k.textContent='東京 · 富士山 · 雪国 / NEON ATLAS'}
else{const head=q('.hero');if(head){let k=doc.createElement('div');k.className='jp-kicker';k.innerHTML='<i></i> JAPAN 27 / NEON ATLAS';head.prepend(k)}}
if(hero&&'IntersectionObserver' in win){new IntersectionObserver(entries=>{heroVisible=entries.some(e=>e.isIntersecting);if(heroVisible)snow();else qa('.jp-ambient i').forEach(e=>e.remove())},{threshold:0}).observe(hero)}
motionMode();
const seen=new WeakSet();
function animate(el,delay=0,amount=12){if(!enabled||reduce.matches||doc.hidden||!el.animate||seen.has(el))return;seen.add(el);el.dataset.jpAnimated='1';el.animate([{opacity:.1,transform:'translate3d(0,'+amount+'px,0)'},{opacity:1,transform:'translate3d(0,0,0)'}],{duration:mode==='balanced'?240:460,delay:Math.min(delay,mode==='balanced'?70:240),easing:'cubic-bezier(.22,.8,.18,1)',fill:'none'})}
const candidates='.feature,.stat,.tile,.foodcard,.card,.localcard,.zonecard,.leg,.metric,.quick,.stop,.head,.photo,.cover';
function add(el){if(!enabled||!el||el.nodeType!==1)return;let nodes=[];if(el.matches(candidates))nodes.push(el);nodes.push(...qa(candidates,el));nodes.slice(0,mode==='balanced'?28:100).forEach((n,i)=>{if(seen.has(n))return;if(observer){n.dataset.jpDelay=String(Math.min((i%6)*34,170));observer.observe(n)}else if(n.getBoundingClientRect().top<win.innerHeight)animate(n,(i%5)*28)})}
if('IntersectionObserver' in win){observer=new IntersectionObserver(entries=>{entries.forEach(en=>{if(en.isIntersecting){observer.unobserve(en.target);animate(en.target,Number(en.target.dataset.jpDelay)||0)}})},{threshold:.08,rootMargin:'0px 0px 30px 0px'})}
add(body);
const targets=['daybody','dailyzones','foodcards','result','cards','cover','results','stops','sweets','escapes'];
let queued=new Set(),scheduled=false;
function flush(){scheduled=false;let current=Array.from(queued);queued.clear();current.forEach(add);const r=$('result');if(r&&r.querySelector('.eyebrow')?.textContent.includes('YOUR NEXT MEAL /')&&r.innerHTML!==lastWin){lastWin=r.innerHTML;if(enabled){r.classList.remove('jp-winning');void r.offsetWidth;r.classList.add('jp-winning');spark(r)}}paintProgress()}
let lastWin='';
function spark(r){if(!enabled||reduce.matches)return;for(let i=0;i<(mode==='balanced'?5:14);i++){let s=doc.createElement('i');s.className='jp-spark';s.setAttribute('aria-hidden','true');s.style.cssText='--sx:'+((i*37)%100)+'%;--sc:'+['#fbdca3','#a9edff','#ff91a8'][i%3]+';--sd:'+(i%4*.07)+'s;--dx:'+(i%2?1:-1)*(12+(i%6)*13)+'px;--rot:'+(i*63)+'deg';r.appendChild(s);s.addEventListener('animationend',()=>s.remove(),{once:true});setTimeout(()=>s.remove(),1800)}}
if('MutationObserver' in win){mutator=new MutationObserver(records=>{for(const rec of records){for(const n of rec.addedNodes){if(n.nodeType===1&&!n.classList.contains('jp-spark'))queued.add(n)}}if(!scheduled&&queued.size){scheduled=true;win.requestAnimationFrame(flush)}});targets.forEach(id=>{let el=$(id);if(el)mutator.observe(el,{childList:true})})}
doc.addEventListener('visibilitychange',()=>{if(doc.hidden){qa('.jp-ambient i').forEach(e=>e.remove())}else snow()});
if(enabled){const header=q('header.hero')||q('.foodhero');if(header)qa('h1,h2,p,.mode',header).slice(0,6).forEach((el,i)=>animate(el,i*65,14))}
})();
