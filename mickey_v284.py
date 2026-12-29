from pathlib import Path
import wave, array, sys

RECOVERY=r'''
// iOS standalone: play BGM with a real media element, outside AudioContext.
// WebAudio remains the effects bus. A gesture can rebuild it after OS interruption.
const native284=ios261&&(navigator.standalone===true||matchMedia('(display-mode: standalone)').matches)||params261.get('nativeaudio')==='1';
const media284=$('nativeMusic284');let nativeKey284='',nativeFile284='',nativePending284=false,nativeBlocked284=false,nativeTicket284=0,needsReset284=false,resuming284=null,contextFault284=false;
function audioSession284(){try{if(navigator.audioSession)navigator.audioSession.type='playback';}catch(e){}}
function nativePause284(){nativeTicket284++;nativePending284=false;media284.pause();}
function nativeSync284(gesture=false){if(!native284)return;let key=selectTheme283(),v=Math.max(0,Math.min(100,Math.round(volume283.music/5)*5));if(!key||!v){if(!media284.paused||nativePending284)nativePause284();nativeKey284='';return;}let file='./score284/'+key+'-'+v+'.wav';if(nativeFile284!==file){nativeTicket284++;nativePending284=false;nativeBlocked284=false;nativeFile284=file;media284.pause();media284.src=file;media284.loop=true;}nativeKey284=key;if(!media284.paused&&!media284.ended||nativePending284||nativeBlocked284&&!gesture)return;let ticket=++nativeTicket284;nativePending284=true;try{let p=media284.play();Promise.resolve(p).then(()=>{if(ticket!==nativeTicket284)return;nativePending284=false;nativeBlocked284=false;audioStatus();}).catch(()=>{if(ticket!==nativeTicket284)return;nativePending284=false;nativeBlocked284=true;audioStatus();});}catch(e){nativePending284=false;nativeBlocked284=true;}audioStatus();}
function resetContext284(){serial283++;pending283='';desired283='';if(score283){fadeOut283(score283,true);score283=null;}let old=ac;ac=null;resuming284=null;buffers283.clear();loading283.clear();contextFault284=false;needsReset284=false;ambienceTick.next=0;try{old?.close?.().catch(()=>{});}catch(e){}}
function recover284(){if(muted){muteAudio(false);return;}audioSession284();nativeBlocked284=false;contextFault284=false;retry283=0;resetContext284();unlockContext();syncMusic283(true);tone(560,.18,'triangle',.18);audioStatus();}
function foreground284(){if(document.hidden||muted)return;audioSession284();if(native284)nativeSync284();if(ac&&ac.state!=='running')unlockContext();audioStatus();}
function background284(){if(document.hidden){needsReset284=!!ac;silence283(true);audioStatus();}}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:100],html.count(a))
  html=html.replace(a,b,1)
 rep('ADVENTURE · v2.8.3 ADAPTIVE AUDIO & PWA','ADVENTURE · v2.8.4 PWA AUDIO RECOVERY')
 rep('<div class="overlay hidden" id="audio283">','<audio id="nativeMusic284" playsinline loop preload="none" hidden></audio><button id="audioRecover284" class="hidden" aria-label="เปิดเสียงอีกครั้ง">♫ เปิดเสียงอีกครั้ง</button><div class="overlay hidden" id="audio283">')
 rep('</style></head>','#audioRecover284{position:absolute;top:max(8px,env(safe-area-inset-top));left:50%;transform:translateX(-50%);z-index:14;background:#f4cf82;color:#24352d;font-weight:bold;border:0;padding:7px 14px;font-size:12px;pointer-events:auto}#audioRecover284.hidden{display:none!important}</style></head>')
 rep('muted=volume283.muted;','muted=volume283.muted;\n'+RECOVERY)
 # Preserve independent volume on iOS via pre-scaled media files. No .volume reliance.
 rep("const active=!!score283&&ac?.state==='running'&&!muted;const msg=muted?'ปิดเสียงทั้งหมด':audioError?'เสียงยังไม่พร้อม: แตะเปิดเสียงอีกครั้ง':pending283?'กำลังโหลดเพลง':active?'♫ '+themes283[score283.key]:'แตะเพื่อเปิดเสียง';", "const active=native284?!!nativeKey284&&!media284.paused&&!nativeBlocked284:!!score283&&ac?.state==='running'&&!muted;const blocked=!muted&&(nativeBlocked284||contextFault284||needsReset284||!!audioError);const msg=muted?'ปิดเสียงทั้งหมด':blocked?'แตะเปิดเสียงอีกครั้ง':(native284?nativePending284:pending283)?'กำลังโหลดเพลง':active?'♫ '+themes283[native284?nativeKey284:score283.key]:'แตะเพื่อเปิดเสียง';$('audioRecover284').classList.toggle('hidden',!blocked||document.hidden);")
 # Context creation/resume in synchronous real gesture; detect stuck promises and state changes.
 rep("applyAudio283();}if(ac.state!=='running'){let p=ac.resume();p?.then(()=>{audioError='';syncMusic283();audioStatus()}).catch(()=>{audioError='resume';audioStatus()});const b=ac.createBuffer(1,1,ac.sampleRate),s=ac.createBufferSource();s.buffer=b;s.connect(ac.destination);s.start(0);}}catch(e){audioError='context';audioStatus();}}", "applyAudio283();let ctx=ac;ctx.onstatechange=()=>{if(ctx!==ac)return;if(ctx.state==='running'){contextFault284=false;audioError='';}else if(!document.hidden&&!muted){contextFault284=true;}audioStatus();};}if(ac.state!=='running'&&resuming284!==ac){let ctx=ac;resuming284=ctx;let p=ctx.resume();Promise.resolve(p).then(()=>{if(ctx!==ac)return;resuming284=null;contextFault284=ctx.state!=='running';audioError=contextFault284?'resume':'';syncMusic283();audioStatus()}).catch(()=>{if(ctx!==ac)return;resuming284=null;contextFault284=true;audioError='resume';audioStatus()});setTimeout(()=>{if(ctx===ac&&ctx.state!=='running'){resuming284=null;contextFault284=true;audioError='resume timeout';audioStatus()}},1500);const b=ctx.createBuffer(1,1,ctx.sampleRate),s=ctx.createBufferSource();s.buffer=b;s.connect(ctx.destination);s.start(0);}}catch(e){contextFault284=true;audioError='context';audioStatus();}}")
 rep("function silence283(instant=false){desired283=", "function silence283(instant=false){if(native284)nativePause284();desired283=")
 rep("const p=(async()=>{let r=await fetch('./score283/'+key+'.wav');", "const ctx=ac;const p=(async()=>{let r=await fetch('./score283/'+key+'.wav');")
 rep('ac.decodeAudioData(data,resolve,reject));buffers283.set(key,b);','ctx.decodeAudioData(data,resolve,reject));if(ctx!==ac)throw Error(\'stale audio context\');buffers283.set(key,b);')
 rep('finally{loading283.delete(key);}', 'finally{if(loading283.get(key)===p)loading283.delete(key);}')
 rep("function syncMusic283(){if(!ac||ac.state!=='running')return;", "function syncMusic283(gesture=false){if(native284){nativeSync284(gesture);return;}if(!ac||ac.state!=='running')return;")
 rep('function openAudio(){if(muted)return;unlockContext();syncMusic283();}', 'function openAudio(){if(muted)return;audioSession284();unlockContext();syncMusic283(true);}')
 rep("function openSettings283(){if(mode==='audioSettings')return;", "function openSettings283(){if(mode==='audioSettings')return;") if False else None
 rep("$('audioPreview283').onclick=()=>{if(modeAudio283()==='menu')menuAudio=true;muteAudio(false);tone(560,.16,'triangle',.16);};", "$('audioRecover284').onclick=recover284;$('audioPreview283').onclick=()=>{if(modeAudio283()==='menu')menuAudio=true;if(muted){muted=false;volume283.muted=false;persistAudio283();}recover284();};")
 rep("document.addEventListener('visibilitychange',()=>{if(document.hidden){silence283(true);if(ac?.state==='running')ac.suspend?.().catch(()=>{});}else{audioStatus();if(!muted&&selectTheme283())openAudio();}});", "document.addEventListener('visibilitychange',()=>{if(document.hidden)background284();else foreground284();});window.addEventListener('pagehide',()=>{needsReset284=!!ac;silence283(true);});window.addEventListener('pageshow',foreground284);media284.addEventListener('error',()=>{nativePending284=false;nativeBlocked284=true;audioStatus();});media284.addEventListener('playing',()=>{nativeBlocked284=false;audioStatus();});")
 rep("function gestureAudio(e){if(muted||document.hidden||!selectTheme283()||e.target?.closest?.('#sound,#pause,#mute283'))return;if(!ac||ac.state!=='running'||audioError)openAudio();}", "function gestureAudio(e){if(muted||document.hidden||!selectTheme283()||e.target?.closest?.('#sound,#pause,#mute283,#audioRecover284,#audioPreview283'))return;if(needsReset284||contextFault284){resetContext284();audioError='';}if(!ac||ac.state!=='running'||audioError||nativeBlocked284||native284&&media284.paused)openAudio();}")
 rep("$('music283').oninput=volumeChange283;", "$('music283').oninput=volumeChange283;$('music283').onchange=()=>{if(native284)nativeSync284(true);};")
 # Native slider uses 5% steps; WebAudio remains exact.
 rep("let key=selectTheme283(),v=Math.max(0,Math.min(100,Math.round(volume283.music/5)*5));", "let key=selectTheme283(),v=Math.max(0,Math.min(100,Math.round(volume283.music/5)*5));") if False else None
 rep("$('music283').value=volume283.music;", "$('music283').step=native284?'5':'1';$('music283').value=volume283.music;")
 rep("track:score283?.key??null,desired:desired283,", "track:native284?(media284.paused?null:nativeKey284):score283?.key??null,nativeMusic:native284,nativeBlocked:nativeBlocked284,needsRecovery:needsReset284||contextFault284,desired:desired283,")
 html=html.replace('?v=2.8.3','?v=2.8.4').replace("safe.searchParams.set('v','2.8.3')","safe.searchParams.set('v','2.8.4')")
 return html

def build_v284(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');p.write_text(patch(old),encoding='utf-8');(p.parent/'v283.html').write_text(old,encoding='utf-8')
 # iOS ignores HTMLMediaElement.volume: bake amplitude, stream only one selected file.
 dst=p.parent/'score284';dst.mkdir(exist_ok=True)
 for src in (p.parent/'score283').glob('*.wav'):
  with wave.open(str(src),'rb') as w:params=w.getparams();samples=array.array('h',w.readframes(w.getnframes()))
  if sys.byteorder!='little':samples.byteswap()
  for volume in range(5,101,5):
   data=array.array('h',(round(n*volume/100*.9) for n in samples))
   if sys.byteorder!='little':data.byteswap()
   with wave.open(str(dst/f'{src.stem}-{volume}.wav'),'wb') as w:w.setparams(params);w.writeframes(data.tobytes())
 sw=p.parent/'sw283.js';s=sw.read_text();s=s.replace('mickey-v283-core','mickey-v284-core');sw.write_text(s)
 print('v2.8.4: native iOS standalone music, independent volume, gesture recovery and updated cache',flush=True)
