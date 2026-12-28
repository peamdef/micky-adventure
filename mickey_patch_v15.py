from pathlib import Path

def patch(html:str)->str:
    def rep(a,b):
        nonlocal html
        c=html.count(a)
        if c!=1:
            raise ValueError(f'Expected one match ({c}) for: {a[:120]!r}')
        html=html.replace(a,b,1)

    rep('ADVENTURE · v1.4','ADVENTURE · v1.5')
    rep('#game{filter:none}.glass{background:linear-gradient(145deg,#163b46eb,#284b45da);border:1px solid #ffebbd70;box-shadow:0 4px 18px #102b4350}.primary{background:linear-gradient(135deg,#fff0b7,#eeb869);color:#3e3424}.tools #quality{font-size:11px;min-width:38px;color:#ffedbc}.zone{letter-spacing:.03em;text-shadow:0 2px 5px #0009}.overlay .panel{border-color:#f7d8a184}.actions button{background:linear-gradient(150deg,#214f52e8,#193745dc);border-color:#f5e9c377}.actions #punch{background:linear-gradient(140deg,#d9894a,#914329)}',
        '#game{filter:saturate(1.06) contrast(1.03)}.glass{background:linear-gradient(145deg,#173642ea,#35564be0);border:1px solid #ffedbf70;box-shadow:0 7px 24px #081a2559}.primary{background:linear-gradient(135deg,#fff0ba,#d9a85f);color:#3c3327}.tools #quality{font-size:11px;min-width:38px;color:#ffefc8}.zone{letter-spacing:.03em;text-shadow:0 2px 8px #000a}.overlay .panel{border-color:#f5d9a484}.actions button{background:linear-gradient(150deg,#264e53e8,#21433edc);border-color:#f5e9c377}.actions #punch{background:linear-gradient(140deg,#d68849,#8b4a2c)}')

    # Remove hood draw while keeping the soft outfit body/arms.
    rep("if(outfit[k])draw(outfit[k],m,0,3)", "if(outfit[k]&&k!=='head')draw(outfit[k],m,0,3)")

    # Higher-detail painterly rendering inspired by lush fantasy adventure games.
    old = "// Subtle procedural color breakup on grass/stone, no texture downloads.\nif(vP.y<.15&&n.y>.8){float grain=sin(vP.x*17.4+vP.z*11.7)*sin(vP.z*19.3-vP.x*6.2);c*=1.+grain*.045;}\nif(uEffect>2.5){float grey=1.-smoothstep(.045,.15,abs(vC.r-vC.b));float dark=1.-smoothstep(.075,.20,max(max(vC.r,vC.g),vC.b));float yarn=sin(vLocal.x*196.+sin(vLocal.y*118.)*1.2)*sin(vLocal.y*154.+vLocal.z*103.);float pile=sin(dot(vLocal,vec3(113.,173.,71.)))*sin(dot(vLocal,vec3(137.,-87.,153.)));float detail=mix(pile*.095,yarn*.075,grey);float nearDetail=1.-smoothstep(4.,13.,length(uEye-vP));c*=1.+detail*nearDetail*(1.-dark);c+=vec3(.22,.15,.075)*rim*.11*(1.-grey)*(1.-dark);c=mix(c,base*.64+vec3(.99,.94,.85)*pow(max(dot(n,normalize(sun+view)),0.),62.)*.68+vec3(.035)*rim,dark*.95);}c=mix(c,base*1.7,uGlow*.7);c=pow(max(c,vec3(0.)),vec3(1./2.2));float fog=1.-exp(-pow(length(uEye-vP)*.009,1.55));c=mix(c,vec3(.72,.83,.90),clamp(fog,0.,.95));frag=vec4(clamp(c,0.,1.),1.);}"
    new = "// Richer painted breakup on grass, stone and soil.\nif(vP.y<.15&&n.y>.8){float grain=sin(vP.x*17.4+vP.z*11.7)*sin(vP.z*19.3-vP.x*6.2);float grain2=sin(vP.x*5.2-vP.z*4.4)*sin(vP.z*7.1+vP.x*3.7);float meadow=smoothstep(.15,.85,.5+.5*grain2);c*=1.+grain*.04+grain2*.028;c=mix(c,c*vec3(.90,1.05,.92),meadow*.16);}\n// Plush-fur and knit shading for Mickey and clothing.\nif(uEffect>2.5){float grey=1.-smoothstep(.045,.15,abs(vC.r-vC.b));float dark=1.-smoothstep(.075,.20,max(max(vC.r,vC.g),vC.b));float yarn=sin(vLocal.x*196.+sin(vLocal.y*118.)*1.2)*sin(vLocal.y*154.+vLocal.z*103.);float pile=sin(dot(vLocal,vec3(113.,173.,71.)))*sin(dot(vLocal,vec3(137.,-87.,153.)));float tuft=sin(dot(vLocal,vec3(41.,67.,97.)))*sin(dot(vLocal,vec3(89.,53.,131.)));float detail=mix(pile*.10+tuft*.055,yarn*.085,grey);float nearDetail=1.-smoothstep(4.,13.,length(uEye-vP));c*=1.+detail*nearDetail*(1.-dark);c+=vec3(.26,.18,.09)*rim*.12*(1.-grey)*(1.-dark);c=mix(c,base*.62+vec3(.99,.95,.86)*pow(max(dot(n,normalize(sun+view)),0.),62.)*.72+vec3(.04)*rim,dark*.96);}\n// Painterly grade with warm key light and cool ambient fill.\nc=mix(c,base*1.72,uGlow*.72);c=mix(c,c*vec3(1.05,.99,.94),diffuse*.22);c+=vec3(.045,.03,.02)*hemi;float fog=1.-exp(-pow(length(uEye-vP)*.0086,1.48));c=pow(max(c,vec3(0.)),vec3(1./2.2));c=mix(c,vec3(.76,.86,.93),clamp(fog,0.,.92));frag=vec4(clamp(c,0.,1.),1.);}"
    rep(old,new)

    # More foliage / detail instances for a denser world.
    rep('const petal=uvSphere(5,7),blade=cone;for(let i=0;i<720;i++)', 'const petal=uvSphere(5,7),blade=cone;for(let i=0;i<920;i++)')
    rep('for(let i=0;i<145;i++){', 'for(let i=0;i<210;i++){')
    rep('for(let i=0;i<42;i++){', 'for(let i=0;i<64;i++){')

    # Default graphics slightly sharper on modern phones/desktops.
    rep("let quality='auto';try{let q=localStorage.getItem('mickey_quality');if(['auto','high','eco'].includes(q))quality=q}catch(e){}let adaptiveDpr=mobileGPU?1.15:1.5,renderAverage=.025,qualityClock=0;",
        "let quality='auto';try{let q=localStorage.getItem('mickey_quality');if(['auto','high','eco'].includes(q))quality=q}catch(e){}let adaptiveDpr=mobileGPU?1.24:1.62,renderAverage=.024,qualityClock=0;")

    return html

if __name__=='__main__':
    import sys
    p=Path(sys.argv[1])
    p.write_text(patch(p.read_text(encoding='utf-8')), encoding='utf-8')
