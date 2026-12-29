/* JP27 visual cards: exact-place images when curated; explicit illustrative fallbacks. */
(function(){
const exact=[["daikokuya tempura","Tendon (Tempura over rice) @Daikoku-Ya, Asakusa, Tokyo (6639224619).jpg","Naotake Murayama","CC BY 2.0","restaurant"],["akihabara radio kaikan","AKIHABARA RADIO KAIKAN.jpg","Tokumeigakarinoaoshima","CC BY-SA 4.0","place"],["yodobashi akiba","Yodobashi-Akiba 20150628.jpg","rail02000","CC BY-SA 2.0","place"],["kanda myojin","KandaMyojin.jpg","Fg2","Public domain","place"],["senso ji","Sensoji Temple.JPG","Leonard V Carlson (Picturetokyo)","Public domain","place"],["sensoji","Sensoji Temple.JPG","Leonard V Carlson (Picturetokyo)","Public domain","place"],["meiji jingu","Meiji-jingu Torii 1.jpg","Zairon","CC BY-SA 4.0","place"],["sunshine aquarium","Sunshine Aquarium 01.jpg","Motokoka","CC BY-SA 4.0","place"],["teamlab planets","TeamLab Planets Tokyo.jpg","ScarletDesign","CC BY 4.0","place"],["oishi park","Mount Fuji from Oishi Park.jpg","Alpsdake","CC BY-SA 4.0","place"],["shibuya crossing","Shibuya_crossing_at_night.jpg","Syced","CC0","place"],["kaminarimon","Kaminarimon.jpg","Ph0kin","Public domain","place"],["tsukiji outer market","Tsukiji_Outer_Market.jpg","Christophe95","CC BY-SA 4.0","place"],["gala yuzawa snow","Gala_Yuzawa_01.jpg","Roodee","CC BY 2.0","place"],["omoide yokocho","2024-10-20 Omoide-Yokochō, Shinjuku.jpg","Alexkom000","CC BY 4.0","place"],["nakano broadway","Nakano broadway entrance.JPG","Kentin","CC BY-SA 3.0","place"]],dishes=[["onigiri|rice ball","Onigiri 001.jpg","Commons contributor","CC0","Onigiri"],["monjayaki|monja","Monjayaki.jpg","Masaaki Komori","CC BY-SA 2.0","Monjayaki"],["tempura|tendon","Tendon (Tempura over rice) @Daikoku-Ya, Asakusa, Tokyo (6639224619).jpg","Naotake Murayama","CC BY 2.0","Tempura / tendon"],["ramen|tsukemen","Tonkotsu ramen in Tokyo.jpg","Commons contributor","CC0","Ramen"],["tonkatsu|katsu|cutlet","Tonkatsu Plate.jpg","Commons contributor","CC0","Tonkatsu"],["curry","Japanese curry rice 1 2021-11-28.jpeg","Commons contributor","CC0","Curry rice"],["yakiniku|gyutan|wagyu|bbq|grill|yakitori","Yakiniku.jpg","Douglas Paul Perkins","CC BY 3.0","Grilled meat"],["sushi|sashimi|seafood|kaisendon","Nigiri Sushi (26505096851).jpg","Tim Reckmann","CC BY 2.0","Sushi / seafood"],["hoto|hōtō","Hōtō noodles.jpg","Commons contributor","CC0","Hōtō"],["matcha|gelato|ice cream|soft serve|dessert|parfait|sweets","Matcha ice cream 001.jpg","City Foodsters","CC BY 2.0","Dessert / matcha ice cream"],["coffee|cafe|café|tea|bakery","Cup Coffee.jpg","Commons contributor","CC0","Café"]];
const norm=x=>String(x||'').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
const e=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const zmap={'Ikebukuro / Nakano':'01','Shinjuku':'02','Shibuya / Harajuku':'04','Kawaguchiko':'09','GALA Yuzawa / Echigo-Yuzawa':'10','Asakusa':'11','Ueno / Okachimachi':'12','Akihabara':'13','Tsukiji / Ginza':'05','Odaiba':'08'};
const commons=file=>'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(file.replace(/ /g,'_'));
const src=file=>'https://commons.wikimedia.org/wiki/Special:FilePath/'+encodeURIComponent(file.replace(/ /g,'_'))+'?width=640';
function select(name,zone,type,kind){
const n=norm(name),key=String(zone||'').match(/^(\d{2})\s/)?.[1]||zmap[zone];
const m=exact.find(x=>x[4]===(kind==='food'?'restaurant':'place')&&n.includes(x[0]));
if(m)return {file:m[1],credit:m[2]+' · '+m[3],label:kind==='food'?'ภาพอาหารจากร้านจริง':'ภาพสถานที่จริง',exact:true};
if(kind==='food'){
const t=norm(type+' '+name);const k=dishes.find(x=>new RegExp(x[0],'i').test(t));if(k)return {file:k[1],credit:k[2]+' · '+k[3],label:'ภาพตัวอย่างเมนู · '+k[4],exact:false};
}
const p=window.JP27?.pics?.[key];if(p)return {file:p[0],credit:p[1],label:'ภาพบรรยากาศโซน · ไม่ใช่ภาพเฉพาะร้าน/สถานที่',exact:false,hash:p[2]};
return null;
}
function maps(name,zone){return 'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(name+' '+String(zone||'').replace(/^\d{2}\s/,'')+' Japan')}
function card(name,zone,type,kind='place'){
const p=select(name,zone,type,kind),q=maps(name,zone);
const u=p?(p.hash?'https://upload.wikimedia.org/wikipedia/commons/'+p.hash+'/'+encodeURIComponent(p.file.replace(/ /g,'_')):src(p.file)):'';
return '<figure class="jp-photo"><a class="jp-photo-frame" href="'+e(q)+'" target="_blank" rel="noopener" aria-label="ดูรูปจริงของ '+e(name)+'">'+(p?'<img loading="lazy" decoding="async" src="'+e(u)+'" alt="'+e(p.label)+'" onerror="this.hidden=true;this.parentElement.classList.add(\'photo-missing\')">':'')+'<span class="photo-placeholder">📷<small>เปิดภาพจริงใน Maps</small></span></a><figcaption><span>'+e(p?p.label:'ยังไม่มีภาพที่ยืนยันได้')+'</span>'+(p?' <a href="'+e(commons(p.file))+'" target="_blank" rel="noopener" title="'+e(p.credit)+'">'+e(p.credit)+'</a>':'')+'</figcaption><div class="jp-photo-actions"><a href="'+e(q)+'" target="_blank" rel="noopener">ดูรูปจริงของสถานที่ ↗</a><button type="button" class="jp-photo-lookup" data-name="'+e(name)+'" data-zone="'+e(zone)+'">ค้นภาพจาก Commons</button></div><div class="jp-photo-status" aria-live="polite"></div></figure>';
}
// Opt-in per-card exact-name search, never silently substitute an unrelated result.
async function lookup(button){
const f=button.closest('figure'),name=button.dataset.name,zone=button.dataset.zone,status=f.querySelector('.jp-photo-status'),n=norm(name);
if(n.length<5){status.textContent='ชื่อสั้นเกินไป เปิดรูปจาก Maps แทน';return}
button.disabled=true;status.textContent='กำลังค้นรูปที่ตรงชื่อ…';
try{
const p=new URLSearchParams({action:'query',generator:'search',gsrnamespace:'6',gsrsearch:'intitle:"'+String(name).replace(/"/g,'')+'"',gsrlimit:'8',prop:'imageinfo',iiprop:'url|extmetadata',iiurlwidth:'640',format:'json',origin:'*'});
const res=await fetch('https://commons.wikimedia.org/w/api.php?'+p.toString());if(!res.ok)throw Error('HTTP '+res.status);
const data=await res.json(),pages=Object.values(data.query?.pages||{}),matches=pages.filter(x=>norm(x.title.replace(/^File:/i,'')).includes(n)&&x.imageinfo?.[0]?.thumburl);
if(!matches.length){status.textContent='ไม่พบไฟล์ตรงชื่อจาก Commons — เปิดรูปจริงใน Maps';return}
const x=matches[0],ii=x.imageinfo[0],meta=ii.extmetadata||{},license=String(meta.LicenseShortName?.value||'');
if(!/^(CC BY(?:-SA)? [234]\.\d|CC0|Public domain)/i.test(license)){status.textContent='ไม่พบใบอนุญาตที่รองรับ — เปิด Maps แทน';return}
const author=String(meta.Artist?.value||'').replace(/<[^>]*>/g,'').trim();if(!author&&!/CC0|Public domain/i.test(license)){status.textContent='ไม่มีเครดิตผู้ถ่ายภาพที่ชัดเจน';return}
const frame=f.querySelector('.jp-photo-frame'),img=document.createElement('img');img.src=ii.thumburl;img.alt='ภาพที่ค้นพบจากชื่อ '+name;img.loading='lazy';img.onerror=()=>{img.hidden=true;frame.classList.add('photo-missing');status.textContent='โหลดรูปไม่สำเร็จ เปิด Maps แทน'};
frame.querySelector('img')?.remove();frame.prepend(img);frame.classList.remove('photo-missing');f.querySelector('figcaption').innerHTML='<span>ภาพจาก Commons · ชื่อตรงกัน (ตรวจสาขาอีกครั้ง)</span> <a href="'+e(ii.descriptionurl||commons(x.title.replace(/^File:/,'')))+'" target="_blank" rel="noopener">'+e(author+' · '+license)+'</a>';status.textContent='พบรูปชื่อเดียวกัน กรุณาตรวจสอบสาขาจากแหล่งภาพ';
}catch(err){status.textContent='แหล่งภาพยังไม่ตอบสนอง เปิด Maps แทน'}finally{button.disabled=false}
}
document.addEventListener('click',ev=>{const b=ev.target.closest?.('.jp-photo-lookup');if(b)lookup(b)});
window.JPPhoto={card,select,maps};
})();