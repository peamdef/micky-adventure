from pathlib import Path

CSS = '''
/* v2.5.2: keep native iOS selection, tap highlight and double-tap zoom out of the game. */
html,body,body *{-webkit-user-select:none!important;user-select:none!important;-webkit-touch-callout:none!important;-webkit-tap-highlight-color:transparent!important;-webkit-user-drag:none;}
html,body,#game,#hud,.mobile,.joystick,.joystick *, .actions,.actions *, .tools,.tools *,button,#prompt{touch-action:none!important;overscroll-behavior:none;}
@media(hover:none),(pointer:coarse){button:active{transform:none;filter:brightness(1.15)}.actions button:focus:not(:focus-visible),.tools button:focus:not(:focus-visible),#game:focus:not(:focus-visible){outline:none}}
'''
GUARD = r'''
// Install before engine initialization; don't intercept normal clicks on menu or dialogue buttons.
(function installTouchGuard252(){
 const options={capture:true,passive:false};
 const cancel=e=>{if(e.cancelable)e.preventDefault();};
 const pointerSurface=e=>!!e.target?.closest?.('#game,#joystick,#run,#jump,#punch,#dodge,#skill,#pause');
 for(const type of ['contextmenu','selectstart','dragstart','dblclick','gesturestart','gesturechange','gestureend'])document.addEventListener(type,cancel,options);
 document.addEventListener('touchstart',e=>{if(e.touches.length>1)cancel(e)},options);
 document.addEventListener('touchmove',e=>{if(pointerSurface(e)||e.touches.length>1)cancel(e)},options);
 // These controls already act on pointerdown/up. Suppress synthesized touch clicks/zoom,
 // but allow the event to reach the audio-unlock listener and keep other fingers active.
 document.addEventListener('touchend',e=>{if(pointerSurface(e))cancel(e)},options);
})();
'''

def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:90],html.count(a))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.5.1 SPIRIT COMBAT','ADVENTURE · v2.5.2 SPIRIT COMBAT')
    rep('button:hover{background:#39675a}','@media(hover:hover) and (pointer:fine){button:hover{background:#39675a}}')
    rep('.primary:hover{background:#ffe1a1}','@media(hover:hover) and (pointer:fine){.primary:hover{background:#ffe1a1}}')
    rep('</style></head>',CSS+'</style></head>')
    rep('<script>(function(){var loading=', '<script>'+GUARD+'</script><script>(function(){var loading=')
    rep('?v=2.5.1&backend=webgl','?v=2.5.2&backend=webgl')
    rep('?v=2.5.1&amp;character=classic','?v=2.5.2&amp;character=classic')
    rep("safe.searchParams.set('v','2.5.1')", "safe.searchParams.set('v','2.5.2')")
    return html

def build_v252(out):
    p=Path(out)/'v2'/'index.html'
    p.write_text(patch(p.read_text(encoding='utf-8')),encoding='utf-8')
    print('v2.5.2: iOS touch guard, no selection/callout/tap highlight or double-tap zoom',flush=True)
