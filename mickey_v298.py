from pathlib import Path
import hashlib

ANIM_JS=r'''
// Phase 10.1: pose layers, surface-aware sagittal leg IK, damped ears and narrative gestures.
const anim298={area:null,x:0,z:0,speed:0,cycle:0,idle:0,wasAir:false,land:0,hurt:0,recover:0,ear:[0,0],earV:[0,0],state:'idle',feet:[],groundError:0};
const clamp298=(x,a,b)=>Math.max(a,Math.min(b,x)),ease298=x=>{x=clamp298(x,0,1);return x*x*(3-2*x)};
// The Meshy bind pose has knee and ankle offsets along both y and z.
// Solve the two-bone chain in the sagittal plane; keep the paw level during stance.
function legIK298(z,y){
 const l1=Math.hypot(.31,.01),l2=Math.hypot(.23,.10),restA=Math.atan2(-.01,.31),restB=Math.atan2(-.10,.23);
 let dist=Math.hypot(y,z),r=clamp298(dist,.16,l1+l2-.006),a=Math.atan2(-z,-y),k=Math.acos(clamp298((r*r-l1*l1-l2*l2)/(2*l1*l2),-1,1));
 let thigh=a-Math.atan2(l2*Math.sin(k),l1+l2*Math.cos(k))-restA,knee=k-(restB-restA),foot=-thigh-knee;
 return {thigh,knee,foot,reach:r,limited:Math.abs(r-dist)>.001};
}
function gait298(cycle,run,speed){
 const duty=lerp(.58,.45,run),freq=clamp298(speed/(run>.5?1.95:1.6),.7,4.3),stride=clamp298(speed*duty/(2*freq),.05,lerp(.23,.29,run));
 const p=((cycle%1)+1)%1,stance=p<duty,q=stance?p/duty:(p-duty)/(1-duty);
 return {z:stance?lerp(stride,-stride,q):lerp(-stride,stride,ease298(q)),lift:stance?0:Math.sin(Math.PI*q)*lerp(.10,.16,run),stance,freq};
}
function dampEar298(side,target,dt){let i=side<0?0:1;let a=anim298; a.earV[i]+=(target-a.ear[i])*75*dt;a.earV[i]*=Math.exp(-10*dt);a.ear[i]+=a.earV[i]*dt;return clamp298(a.ear[i],-.30,.30)}
function blendPose298(r,targets,dt,rate=14,immediate=false){r.pose=r.pose||{};let k=immediate?1:1-Math.exp(-rate*dt);for(let [name,v] of Object.entries(targets)){if(!r.bones[name])continue;let old=r.pose[name]||[0,0,0];let p=old.map((x,i)=>lerp(x,v[i],k));r.pose[name]=p;r.bones[name].setRotation(new B.Vector3(...p),B.Space.LOCAL);}}
function heroAnim298(base,walk){
 const r=remaster,a=anim298,dt=clamp298(remasterDt,1/120,.045),fx=cine29?.shots[cine29.i]?.fx||'',still=['owner','ownerLeave'].includes(fx)||(story29.stage===5&&cine29?.i===2),cin=mode==='cinematic',playing=mode==='play',frozen=!playing&&!cin&&!['menu','win'].includes(mode);
 if(frozen){for(let m of r.meshes)m.freezeWorldMatrix(a.world||B.Matrix.FromArray(base));return;}
 let dx=player.x-a.x,dz=player.z-a.z,dist=Math.hypot(dx,dz);if(a.area!==area26||dist>2.0){dist=0;a.speed=0;a.cycle=0;a.idle=0;a.wasAir=false;a.land=0;a.area=area26;}
 a.x=player.x;a.z=player.z;
 const speed=playing&&!still?Math.min(12,dist/dt):0;a.speed=lerp(a.speed,speed,1-Math.exp(-dt*17));
 let run=clamp298((a.speed-4.8)/3.6,0,1),move=ease298(a.speed/.8),air=player.y>floorAt(player.x,player.z)+.10;
 if(a.wasAir&&!air&&playing)a.land=.28;a.wasAir=air;a.land=Math.max(0,a.land-dt);a.hurt=Math.max(0,a.hurt-dt);a.recover=Math.max(0,a.recover-dt);
 if(move>.2||air||attackTime>0||dodge25>0||skillPose25>0)a.idle=0;else a.idle+=dt;
 if(move>.3)a.recover=0;
 let hit=attackPose25(),dodge=dodge25>0,magic=skillPose25>0,celebrate=fx==='play'||fx==='reunion'||fx==='memory'||mode==='win',sad=fx==='steal'||fx==='sad',sit=playing&&area26==='bedroom'&&story29.stage===1&&a.idle>14&&!hit;
 if(still){move=0;celebrate=sad=sit=false;hit=0;air=false;dodge=magic=false;a.ear.fill(0);a.earV.fill(0);}
 const gait=gait298(a.cycle,run,a.speed);if(playing&&!air&&!dodge&&!still)a.cycle=(a.cycle+gait.freq*dt*move)%1;
 let pose={},put=(n,x=0,y=0,z=0)=>pose[n]=[x,y,z],swing=Math.sin(a.cycle*TAU),land=Math.sin(Math.PI*a.land/.28)*.13,recoil=a.hurt/.26,recover=a.recover/.8;
 let crouch=move*.11+land+(sit?.24:0)+(a.recover>0?Math.sin(Math.PI*recover)*.20:0),bodyBob=move*.024*Math.cos(a.cycle*TAU*2),hipY=-crouch+bodyBob;
 if(air||dodge||magic)hipY=dodge?-.10:0;if(still)hipY=0;
 put('hips',dodge?.28:0,0,0);put('spine',dodge?.20:run*move*.12+land*.7+recoil*.12+(sit?-.08:0),0,move*swing*.035);put('chest',-.05*hit,attackSide*hit*.16-move*swing*.055,0);
 put('head',sad?.15:celebrate?-.06+Math.sin(t*5)*.06:air?-.10:Math.sin(t*1.7)*.018-recoil*.13,-attackSide*hit*.08,sad?-.09:celebrate?Math.sin(t*3)*.085:move*swing*.035);
 put('tail',.035,Math.sin(t*5)*(move*.25+(celebrate?.5:.09)),0);
 a.feet=[];
 for(let side of [-1,1]){let s=side<0?'L':'R',g=gait298(a.cycle+(side<0?0:.5),run,a.speed),stride=g.z*move,arc=g.lift*move;
  const lx=side*.30,lz=.03+stride,wx=player.x+Math.cos(player.yaw)*lx+Math.sin(player.yaw)*lz,wz=player.z-Math.sin(player.yaw)*lx+Math.cos(player.yaw)*lz;
  let diff=clamp298(floorAt(wx,wz)-floorAt(player.x,player.z),-.09,.09),targetY=-.54+diff*move+arc-hipY,targetZ=.11+stride;
  let ik=legIK298(targetZ,targetY),ikBlend=clamp298(move+(land>0?.9:0)+(sit?1:0),0,1);
  let thigh=ik.thigh*ikBlend,knee=ik.knee*ikBlend,foot=ik.foot*ikBlend;
  if(air){thigh=-.33+(side<0?-.12:.12);knee=.48;foot=-.09;}if(dodge){thigh=-.48;knee=.75;foot=-.18;}if(sit){thigh=-.82;knee=.95;foot=-.10;}if(still)thigh=knee=foot=0;
  put('thigh'+s,thigh,0,0);put('knee'+s,knee,0,0);put('foot'+s,foot,0,0);a.feet.push({side:s,stance:g.stance&&!air&&!dodge,terrain:diff,limited:ik.limited});
  let active=combo25===3?hit*.86:side===attackSide?hit:0,armSwing=-Math.sin((a.cycle+(side<0?0:.5))*TAU)*move*lerp(.38,.68,run);
  put('upper'+s,magic?-1.12:dodge?-.68:air?-.48:celebrate?-.62+.20*Math.sin(t*5+side):sad?.10:armSwing-active*1.28-recoil*.20,side*active*.18,side*(celebrate?-.30:-.035-active*.30));
  put('elbow'+s,magic?-.4:air?-.35:celebrate?-.42:-.08-move*.13-active*.30,0,0);put('paw'+s,active*.07,0,0);
  let earTarget=move*Math.sin((a.cycle+(side<0?0:.5))*TAU-.65)*lerp(.13,.25,run)+(air?.12:0)-(land*.9)+(celebrate?Math.sin(t*4)*.07:0);
  put('ear'+s,still?0:dampEar298(side,earTarget,dt),0,still?0:side*(move*.055+Math.abs(a.ear[side<0?0:1])*.5));put('eye'+s,0,0,0);
  // Meshy button eyes are part of the textured surface; don't squash neighbouring fabric.
  r.bones['eye'+s]?.setScale(new B.Vector3(1,1,1));
 }
 if(still){for(let name in pose)pose[name]=[0,0,0];}
 a.state=still?'toy-still':a.recover>0?'recover':dodge?'dodge':magic?'spirit':hit>.01?'combo-'+combo25:air?'jump':a.land>0?'landing':celebrate?'joy':sad?'sad':sit?'sit':a.hurt>0?'flinch':move>.15?(run>.5?'run':'walk'):'idle';r.state=a.state;
 // Short visual recovery after the existing respawn; never changes collision or save state.
 if(a.recover>0&&!still&&move<.1){pose.spine[0]+=.58*Math.sin(Math.PI*recover);pose.head[0]+=.20*Math.sin(Math.PI*recover);}
 blendPose298(r,pose,dt,hit>.01?22:still?30:16,still);
 a.world=B.Matrix.FromArray(mul(T(player.x,player.y+hipY,player.z),RY(player.yaw)));for(let m of r.meshes)m.freezeWorldMatrix(a.world);
}
function puiPose298(r,expression,clock){
 const still=['owner','ownerLeave','still'].includes(expression),happy=['play','reunion','memory'].includes(expression),sad=['steal','sad'].includes(expression),scared=expression==='dark',dt=clamp298(remasterDt,1/120,.045),pose={};
 if(!r.pose)r.pose={};let put=(n,x=0,y=0,z=0)=>pose[n]=[x,y,z];
 put('hips');put('spine',sad?.10:scared?-.10:happy?-.03+Math.sin(clock*4)*.035:.012*Math.sin(clock*2));put('chest',0,happy?Math.sin(clock*4)*.045:0,0);put('head',sad?.18:scared?-.14:happy?-.06+.06*Math.sin(clock*5):Math.sin(clock*1.8)*.025,scared?-.12:0,sad?-.10:happy?.09*Math.sin(clock*4):.026*Math.sin(clock*1.3));
 for(let side of [-1,1]){let s=side<0?'L':'R';put('upper'+s,happy?-.62+.16*Math.sin(clock*5+side):scared?-.38:sad?.10:0,0,side*(happy?-.20:0));put('elbow'+s,happy?-.38:scared?-.30:0);put('paw'+s);put('thigh'+s);put('knee'+s);put('foot'+s);put('ear'+s);put('eye'+s);}
 if(still)for(let n in pose)pose[n]=[0,0,0];blendPose298(r,pose,dt,12,still);r.state=still?'toy-still':happy?'joy':sad?'sad':scared?'surprised':'idle';
}
'''

def patch(html):
 def rep(a,b):
  nonlocal html
  assert html.count(a)==1,(a[:120],html.count(a));html=html.replace(a,b,1)
 rep('ADVENTURE · v2.9.7 MESHY DUO','ADVENTURE · v2.9.8 ADVANCED ANIMATION')
 # Load verified adjusted weights, not altered mesh or texture. If the patch asset is unavailable, retain original rig weights.
 rep("if(d.positions.length/3!==75198||d.indices.length/3!==137458||d.positions.length/3*4!==d.matricesWeights.length)throw Error('Bad full-resolution rig');", "if(d.positions.length/3!==75198||d.indices.length/3!==137458||d.positions.length/3*4!==d.matricesWeights.length)throw Error('Bad full-resolution rig');\n  try{const wr=await fetch('./assets298/weights.bin');if(!wr.ok)throw Error('Weights unavailable');const wb=await wr.arrayBuffer();if(wb.byteLength!==1503960)throw Error('Bad weights length');let j=new Uint8Array(wb,0,75198*4),w=new Float32Array(wb,75198*4,75198*4);for(let i=0;i<w.length;i+=4){let sum=w[i]+w[i+1]+w[i+2]+w[i+3];if(!Number.isFinite(sum)||Math.abs(sum-1)>.0001)throw Error('Invalid skin weights');for(let k=0;k<4;k++)if(j[i+k]>=22||w[i+k]<0)throw Error('Invalid joint');}d.matricesIndices=Float32Array.from(j);d.matricesWeights=w;weightsReady298=true;}catch(e){console.warn('Using original Meshy weights',e);}")
 rep('let remaster=null;','let remaster=null;\nlet weightsReady298=false;\n'+ANIM_JS)
 rep('swapRig296();let r=remaster,','swapRig296();if(remaster.source===\'Meshy GLB\'){heroAnim298(base,walk);return;}let r=remaster,')
 # Retain procedural fallback; replace Pui Meshy animation only, preserving hood attachment and draw transform.
 a=html.index(' const r=puiRig297,playful=');b=html.index(' const world=B.Matrix.FromArray(mul(base,S(.76,.76,.76)));',a)
 html=html[:a]+"  const r=puiRig297;puiPose298(r,expression,clock);\n"+html[b:]
 rep('invuln=.85;hurtSfx();','invuln=.85;anim298.hurt=.26;hurtSfx();')
 rep('if(player.hp<=0){let dead=boss25.dead;','if(player.hp<=0){anim298.recover=.8;let dead=boss25.dead;')
 rep('function begin(resume=false){','function begin(resume=false){anim298.area=null;anim298.recover=0;anim298.hurt=0;anim298.world=null;')
 rep('window.__puiRig297=()=>','window.__mickeyAnimation298=()=>({state:anim298.state,speed:anim298.speed,feet:anim298.feet,smoothedWeights:weightsReady298,puiPose:puiRig297?.state||null,source:remaster?.source||\'studio\'});window.__puiRig297=()=>')
 html=html.replace('?v=2.9.7','?v=2.9.8').replace("safe.searchParams.set('v','2.9.7')","safe.searchParams.set('v','2.9.8')")
 return html

def build_v298(out):
 p=Path(out)/'v2'/'index.html';old=p.read_text(encoding='utf-8');new=patch(old);(p.parent/'v297.html').write_text(old,encoding='utf-8');p.write_text(new,encoding='utf-8');a=p.parent/'assets298';a.mkdir(exist_ok=True)
 data=(Path(__file__).parent/'weights298.bin').read_bytes();assert hashlib.sha256(data).hexdigest()=='9dc59d411f4033c7a65852a75949558c53cf498637f878b6fc1c263947e9fdb9';(a/'weights.bin').write_bytes(data)
 sw=p.parent/'sw283.js';sw.write_text(sw.read_text(encoding='utf-8').replace('mickey-v297-core','mickey-v298-core'),encoding='utf-8');print('v2.9.8 advanced animation: same Meshy geometry, joint weights, terrain-aware leg IK, damped ears and cinematic gestures',flush=True)
