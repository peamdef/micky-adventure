from pathlib import Path
import math, wave, array

def patch(html):
    def rep(old,new):
        nonlocal html
        if html.count(old)!=1: raise ValueError(f'Expected one match: {old[:90]} ({html.count(old)})')
        html=html.replace(old,new,1)
    rep('ADVENTURE · v1.3','ADVENTURE · v1.3.1')
    rep('<body>','<body><audio id="bgmMedia" src="./mickey-theme-v131.wav" loop preload="auto" playsinline hidden></audio>')
    rep('<button class="primary" id="start">','<button class="secondary" id="audioTest">♫ ทดสอบเสียง</button><div id="audioStatus" class="foot" aria-live="polite">แตะเพื่อเปิดเพลงและเสียงประกอบ</div><button class="primary" id="start">')
    start=html.index('let ac,masterGain,bgmGain,fxGain,ambGain,')
    end=html.index('function tone(',start)
    html=html[:start]+'''let ac,masterGain,bgmGain,fxGain,ambGain,musicClock=0,stepClock=0,wasGrounded=true;
const media=$('bgmMedia');let audioError='',mediaPending=false,menuAudio=false;media.volume=.72;
function audioStatus(){const playing=!media.paused&&!media.ended&&media.readyState>=2;const msg=muted?'ปิดเสียงอยู่':playing?'กำลังเล่นเพลง':audioError?'เสียงยังไม่พร้อม: แตะ ♫ อีกครั้ง':'แตะเพื่อเปิดเสียง';$('audioStatus').textContent=msg;$('audioTest').textContent=playing?'♫ หยุดทดสอบเสียง':'♫ ทดสอบเสียง';$('sound').textContent=muted?'♪×':playing?'♫':'♫!';$('sound').title=msg;$('sound').setAttribute('aria-label',msg);}
function audioBoot(){if(muted||!ac||ac.state!=='running')return null;return ac;}
function unlockContext(){if(muted)return;try{if(navigator.audioSession)navigator.audioSession.type='playback';}catch(e){}try{if(!ac){const C=window.AudioContext||window.webkitAudioContext;if(!C)return;ac=new C();masterGain=ac.createGain();masterGain.gain.value=.9;bgmGain=ac.createGain();bgmGain.gain.value=.45;fxGain=ac.createGain();fxGain.gain.value=.85;ambGain=ac.createGain();ambGain.gain.value=.45;bgmGain.connect(masterGain);fxGain.connect(masterGain);ambGain.connect(masterGain);masterGain.connect(ac.destination);}if(ac.state!=='running'){const p=ac.resume();if(p&&p.catch)p.catch(()=>{});}const b=ac.createBuffer(1,1,ac.sampleRate),s=ac.createBufferSource();s.buffer=b;s.connect(ac.destination);s.start(0);}catch(e){console.warn('AudioContext',e);}}
function openAudio(){if(muted)return;unlockContext();if(mediaPending||!media.paused)return;audioError='';try{media.muted=false;const p=media.play();if(p&&p.then){mediaPending=true;p.then(()=>{mediaPending=false;if(muted||document.hidden||mode==='pause'||(mode==='menu'&&!menuAudio)){media.pause();}audioStatus();}).catch(e=>{mediaPending=false;audioError=e.name||'playback';audioStatus();});}}catch(e){audioError=e.name||'playback';audioStatus();}}
function stopAudio(){menuAudio=false;media.pause();if(ac&&masterGain){masterGain.gain.value=muted?0:.9;}audioStatus();}
function muteAudio(value){muted=value;if(masterGain)masterGain.gain.value=muted?0:.9;if(muted)stopAudio();else openAudio();audioStatus();}
for(const event of ['playing','pause','ended','canplay','waiting'])media.addEventListener(event,audioStatus);media.addEventListener('error',()=>{audioError='media';audioStatus()});
$('audioTest').onclick=()=>{if(menuAudio&&!media.paused){stopAudio();return;}menuAudio=true;muted=false;if(masterGain)masterGain.gain.value=.9;openAudio();audioStatus();};
document.addEventListener('visibilitychange',()=>{if(document.hidden){media.pause();menuAudio=false;}else audioStatus();});
function gestureAudio(e){if(mode!=='play'||muted||e.target.closest?.('#sound,#pause'))return;if(media.paused||!ac||ac.state!=='running')openAudio();}
for(const event of ['touchend','pointerup','click','keydown'])document.addEventListener(event,gestureAudio,{capture:true,passive:true});
''' +html[end:]
    # Replace the inaudible synthesized music scheduler with a native looping audio element.
    a=html.index('function musicTick(dt)'); b=html.index('function ambienceTick(dt)',a)
    html=html[:a]+'function musicTick(dt){}'+html[b:]
    rep("clearInput();audioBoot();sound(360,.2);", "clearInput();menuAudio=false;openAudio();sound(360,.2);")
    rep("mode='play';audioBoot();}", "mode='play';openAudio();}")
    rep("mode='pause';clearInput();save();overlay('paused',true)","mode='pause';clearInput();save();stopAudio();overlay('paused',true)")
    rep("mode='menu';clearInput();overlay('menu',true)","mode='menu';clearInput();stopAudio();overlay('menu',true)")
    rep("$('sound').onclick=()=>{muted=!muted;$('sound').textContent=muted?'♪×':'♫';if(!muted){audioBoot();tone(440,.08,'triangle',.05,0,1.06,'fx')}};", "$('sound').onclick=()=>{if(muted){muteAudio(false)}else if(media.paused||audioError){openAudio();audioStatus();}else{muteAudio(true)}};")
    rep("run?.018:.014", "run?.075:.055")
    rep("run?.006:.004", "run?.035:.025")
    rep("function audioTick(dt){musicTick(dt);ambienceTick(dt);movementAudio(dt)}", "function audioTick(dt){try{ambienceTick(dt);movementAudio(dt)}catch(e){console.warn('Audio effects',e)}}")
    rep('webgl:!!gl,webglVersion:', "audio:{muted,mediaPlaying:!media.paused,mediaTime:media.currentTime,readyState:media.readyState,context:ac?.state??'not initialized',error:audioError},webgl:!!gl,webglVersion:")
    return html

def make_music(path):
    # Original, looping 16-bar fantasy theme: celesta-like melody, harp arpeggios, soft strings.
    sr=24000; beat=.46; bars=8; beats=bars*4; n=round(beats*beat*sr); data=[0.0]*n
    def add(note,start,duration,amp,voice):
        f=440*2**((note-69)/12); start=round(start*beat*sr); count=round(duration*beat*sr)
        for i in range(count):
            t=i/sr; p=i/max(1,count-1); attack=min(1,t/(.025 if voice!='pad' else .16)); release=min(1,(count-i)/sr/.12); env=attack*release
            if voice=='bell': s=(math.sin(2*math.pi*f*t)+.22*math.sin(2*math.pi*f*2*t)+.08*math.sin(2*math.pi*f*3*t))*math.exp(-2.8*t)
            elif voice=='pad': s=(math.sin(2*math.pi*f*t)+.22*math.sin(2*math.pi*f*2.002*t)+.15*math.sin(2*math.pi*f*.997*t))*.75
            else: s=(math.sin(2*math.pi*f*t)+.26*math.sin(2*math.pi*f*2*t))*math.exp(-3.8*t)
            data[(start+i)%n]+=amp*env*s
    chords=[(48,60,64,67),(45,57,60,64),(41,57,60,65),(43,55,59,62),(48,60,64,67),(45,57,60,64),(41,57,60,65),(43,55,59,62)]
    melody=[[(72,0,1),(76,1,1),(79,2,1.5)],[(76,0,1),(74,1,1),(72,2,1),(69,3,.8)],[(72,0,1),(77,1,1),(76,2,.5),(74,2.5,1.3)],[(71,0,1),(74,1,1),(67,2,1.8)],[(72,0,1),(76,1,1),(79,2,1),(81,3,.7)],[(84,0,1.2),(81,1.5,.5),(79,2,1),(76,3,.8)],[(77,0,1),(76,1,1),(72,2,1),(69,3,.8)],[(71,0,1),(74,1,1),(72,2,1.6)]]
    for b,ch in enumerate(chords):
        for note in ch:add(note,b*4,3.95,.043,'pad')
        for k in range(8):add(ch[[0,1,2,3,2,1,2,3][k]]+12,b*4+k*.5,.48,.055,'harp')
        for note,off,dur in melody[b]:add(note,b*4+off,dur,.13,'bell')
    peak=max(abs(x) for x in data); pcm=array.array('h',(round(x/peak*.72*32767) for x in data))
    import sys
    if sys.byteorder!='little':pcm.byteswap()
    with wave.open(str(path),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm.tobytes())
