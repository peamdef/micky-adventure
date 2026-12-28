from pathlib import Path

def patch(html):
    def rep(a,b):
        nonlocal html
        assert html.count(a)==1,(a[:90],html.count(a))
        html=html.replace(a,b,1)
    rep('ADVENTURE · v2.5 SPIRIT COMBAT','ADVENTURE · v2.5.1 SPIRIT COMBAT')
    a=html.index('// Attempt WebGPU first;')
    b=html.index('if(!engine){engine=new B.Engine',a)
    html=html[:a]+'''// Compatibility first: WebGL 2 by default; WebGPU is opt-in.
if(new URLSearchParams(location.search).get('backend')==='webgpu'&&navigator.gpu&&B.WebGPUEngine){try{const adapter=await navigator.gpu.requestAdapter();if(adapter){engine=new B.WebGPUEngine(canvas,{antialias:true,adaptToDeviceRatio:false});await engine.initAsync();backend='WebGPU';}else console.warn('No WebGPU adapter; using WebGL 2');}catch(e){console.warn('WebGPU unavailable; using WebGL 2',e);try{engine?.dispose()}catch(_){}engine=null;const replacement=canvas.cloneNode(false);canvas.replaceWith(replacement);canvas=replacement;}}
'''+html[b:]
    rep("window.mickeyFail=function(message){loading.classList.add('hide');", "window.mickeyFail=function(message){if(/webgpu|gpu.?adapter|adapter is null/i.test(String(message))&&new URLSearchParams(location.search).get('backend')==='webgpu'){const safe=new URL(location.href);safe.searchParams.set('backend','webgl');safe.searchParams.set('v','2.5.1');location.replace(safe.href);return;}loading.classList.add('hide');")
    rep('?v=2.5&backend=webgl','?v=2.5.1&backend=webgl')
    rep('?v=2.5&amp;character=classic','?v=2.5.1&amp;character=classic')
    return html

def build_v251(out):
    p=Path(out)/'v2'/'index.html'
    p.write_text(patch(p.read_text(encoding='utf-8')),encoding='utf-8')
    print('v2.5.1: WebGL2 default, WebGPU explicit opt-in and adapter fallback',flush=True)
