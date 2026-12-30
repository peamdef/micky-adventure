
/* MapLibre renderer adapter. Loaded on demand; 2D Leaflet remains independent. */
(function(){
'use strict';
const URL='https://unpkg.com/maplibre-gl@5.6.0/dist/';
let library=null;
function loadLibrary(){
 if(window.maplibregl)return Promise.resolve(window.maplibregl);
 if(library)return library;
 library=new Promise((resolve,reject)=>{
  const css=document.createElement('link');css.rel='stylesheet';css.href=URL+'maplibre-gl.css';document.head.appendChild(css);
  const s=document.createElement('script');s.src=URL+'maplibre-gl.js';s.async=true;
  const timer=setTimeout(()=>{s.remove();reject(Error('โหลด MapLibre หมดเวลา'))},18000);
  s.onload=()=>{clearTimeout(timer);window.maplibregl?resolve(window.maplibregl):reject(Error('ไม่พบ MapLibre'))};
  s.onerror=()=>{clearTimeout(timer);reject(Error('โหลด MapLibre ไม่สำเร็จ'))};document.head.appendChild(s);
 }).catch(e=>{library=null;throw e});
 return library;
}
const style='https://tiles.openfreemap.org/styles/liberty';
const lineData=points=>({type:'FeatureCollection',features:points.length>1?[{type:'Feature',properties:{},geometry:{type:'LineString',coordinates:points.map(p=>[p.lng,p.lat])}}]:[]});
function make(options){
 let map=null,lib=null,markers=[],gpsMarker=null,ready=false,dead=false,points=[],selected=-1,location=null,pitch=58,bearing=-28,pop=null,timeout=null,resolveInit=null,rejectInit=null,buildingLayer=null;
 function duration(ms){return options.motion()?ms:0}
 function clearMarkers(){markers.forEach(m=>m.remove());markers=[];if(pop){pop.remove();pop=null}}
 function styleBuildings(){
 const layers=map.getStyle().layers||[];
 const existing=layers.find(l=>l.type==='fill-extrusion'&&l['source-layer']==='building');
 if(existing){buildingLayer=existing.id;try{map.setPaintProperty(existing.id,'fill-extrusion-color',['interpolate',['linear'],['coalesce',['get','render_height'],0],0,'#668ba6',50,'#8ba9c1',150,'#99d0e5',300,'#c3ecf8'])}catch{}return}
 const source=layers.find(l=>l['source-layer']==='building')?.source;
 if(!source)return;
 const before=layers.find(l=>l.type==='symbol'&&l.layout?.['text-field'])?.id;
 try{map.addLayer({id:'jp-city-buildings',type:'fill-extrusion',source,'source-layer':'building',minzoom:14,filter:['!=',['get','hide_3d'],true],paint:{'fill-extrusion-color':['interpolate',['linear'],['coalesce',['get','render_height'],0],0,'#668ba6',50,'#8ba9c1',150,'#99d0e5',300,'#c3ecf8'],'fill-extrusion-height':['coalesce',['get','render_height'],0],'fill-extrusion-base':['coalesce',['get','render_min_height'],0],'fill-extrusion-opacity':.87}},before);buildingLayer='jp-city-buildings'}catch{}
 }
 function updateRoute(){
 if(!ready||dead)return;
 const src=map.getSource('jp-route');
 if(src)src.setData(lineData(points));else{map.addSource('jp-route',{type:'geojson',data:lineData(points)});map.addLayer({id:'jp-route-glow',type:'line',source:'jp-route',layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#075d90','line-width':9,'line-opacity':.52}});map.addLayer({id:'jp-route-line',type:'line',source:'jp-route',layout:{'line-cap':'round','line-join':'round'},paint:{'line-color':'#83e7ff','line-width':3.5,'line-dasharray':[2,2]}})}
 clearMarkers();
 markers=points.map((p,i)=>{let el=document.createElement('button');el.type='button';el.className='city-marker '+p.kind;el.textContent=String(i+1);el.setAttribute('aria-label',(i+1)+'. '+p.name);el.onclick=()=>options.select(i);let duplicates=points.slice(0,i).filter(q=>Math.abs(q.lat-p.lat)<.00003&&Math.abs(q.lng-p.lng)<.00003).length;return new lib.Marker({element:el,anchor:'center',offset:[duplicates*13,-duplicates*13]}).setLngLat([p.lng,p.lat]).addTo(map)});
 highlight(selected);
 }
 function highlight(i){selected=i;markers.forEach((m,j)=>m.getElement().classList.toggle('is-selected',i===j))}
 function fit(list=points){if(!ready||!list.length)return;if(pop){pop.remove();pop=null}const bounds=new lib.LngLatBounds();list.forEach(p=>bounds.extend([p.lng,p.lat]));const local=list.length===1||Math.max(...list.map(p=>p.lat))-Math.min(...list.map(p=>p.lat))<.00004&&Math.max(...list.map(p=>p.lng))-Math.min(...list.map(p=>p.lng))<.00004;if(local){map.easeTo({center:[list[0].lng,list[0].lat],zoom:16,pitch,bearing,duration:duration(800)})}else map.fitBounds(bounds,{padding:55,maxZoom:16,pitch,bearing,duration:duration(950)})}
 function focus(i,cinematic=false){if(!ready||!points[i])return;const p=points[i];highlight(i);if(pop)pop.remove();let z=cinematic?16.2:Math.max(map.getZoom(),16);const camera={center:[p.lng,p.lat],zoom:z,pitch,bearing:cinematic?(-32+(i%5)*19):bearing,duration:duration(cinematic?1300:700)};
 if(cinematic&&options.motion())map.flyTo(camera);else map.easeTo(camera);
 pop=new lib.Popup({offset:24,closeButton:true,closeOnClick:false,maxWidth:'235px',focusAfterOpen:false}).setLngLat([p.lng,p.lat]).setHTML(options.popup(p,i)).addTo(map);
 }
 function setGPS(coords){location=coords;if(!ready)return;if(gpsMarker){gpsMarker.remove();gpsMarker=null}if(coords){const e=document.createElement('div');e.className='city-gps';e.setAttribute('aria-label','ตำแหน่งของฉัน');gpsMarker=new lib.Marker({element:e}).setLngLat([coords.longitude,coords.latitude]).addTo(map)}}
 function centerGPS(){if(!ready||!location)return;map.easeTo({center:[location.longitude,location.latitude],zoom:16,pitch,bearing,duration:duration(650)})}
 async function init(){
 lib=await loadLibrary();if(dead)throw Error('ยกเลิกการโหลด');
 return new Promise((resolve,reject)=>{
 resolveInit=resolve;rejectInit=reject;
 try{
 map=new lib.Map({container:options.container,style,center:[139.71,35.72],zoom:12,pitch,bearing,maxPitch:65,maxZoom:19,antialias:false,attributionControl:true,scrollZoom:false});
 map.addControl(new lib.NavigationControl({visualizePitch:true}),'top-right');
 timeout=setTimeout(()=>{if(!ready){reject(Error('โหลดข้อมูลแผนที่หมดเวลา'));destroy()}},25000);
 map.on('error',e=>{if(ready)options.status('ข้อมูลแผนที่บางส่วนโหลดไม่ได้ · ลองซูมหรือสลับ 2D',true)});
 map.on('load',()=>{if(dead)return;clearTimeout(timeout);try{styleBuildings();ready=true;updateRoute();setGPS(location);resolve();options.status(buildingLayer?'3D CITY · อาคารจากข้อมูล OpenStreetMap แสดงเมื่อซูมใกล้':'3D camera · ไม่พบชั้นข้อมูลอาคารในแผนที่นี้',!buildingLayer)}catch(err){reject(err)}});
 map.on('webglcontextlost',()=>options.failure('WebGL หยุดทำงาน · กลับไปใช้แผนที่ 2D'));
 map.on('pitchend',()=>{pitch=Math.round(map.getPitch());options.camera(pitch)});
 map.on('rotateend',()=>{bearing=map.getBearing()});
 }catch(e){reject(e)}
 });
 }
 function destroy(){dead=true;ready=false;if(timeout!==null)clearTimeout(timeout);if(rejectInit)rejectInit(Error('ยกเลิกการโหลด 3D'));clearMarkers();if(gpsMarker)gpsMarker.remove();gpsMarker=null;if(map){try{map.remove()}catch{}map=null}}
 return {init,destroy,ready:()=>ready,points(list){points=list.slice();if(ready){updateRoute();fit()}},fit,focus,stop(){if(map&&ready)map.stop()},resize(){if(map&&ready)map.resize()},setGPS,centerGPS,pitch(v){pitch=Math.max(0,Math.min(65,+v));if(ready)map.easeTo({pitch,duration:duration(450)})},rotate(v){bearing=(bearing+v+540)%360-180;if(ready)map.easeTo({bearing,duration:duration(450)})},north(){bearing=0;if(ready)map.easeTo({bearing:0,duration:duration(450)})}};
}
window.JPCity3D={make};
})();
