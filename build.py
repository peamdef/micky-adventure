import base64, hashlib, io, zipfile
from pathlib import Path
parts = sorted(Path('game_parts').glob('*.b64'))
assert len(parts) == 11
data = base64.b64decode(''.join(p.read_text() for p in parts), validate=True)
assert hashlib.sha256(data).hexdigest() == '0cf64322be397fca37e2f873555d61f007bfc3fb38f5b3779a706355aceb6912'
out = Path('public')
out.mkdir(exist_ok=True)
with zipfile.ZipFile(io.BytesIO(data)) as z:
    (out / 'index.html').write_bytes(z.read('index.html'))
print('Mickey Adventure ready:', (out / 'index.html').stat().st_size, 'bytes')

from mickey_patch_v12 import patch
p = out / 'index.html'
p.write_text(patch(p.read_text(encoding='utf-8')), encoding='utf-8')
print('Mickey Adventure v1.2 combat and mobile input patch applied')

from mickey_patch_v13 import patch as patch_v13
p = out / 'index.html'
p.write_text(patch_v13(p.read_text(encoding='utf-8')), encoding='utf-8')
print('Mickey Adventure v1.3 audio and art patch applied')

from mickey_patch_v131 import patch as patch_v131, make_music
p = out / 'index.html'
p.write_text(patch_v131(p.read_text(encoding='utf-8')), encoding='utf-8')
make_music(out / 'mickey-theme-v131.wav')
print('Mickey Adventure v1.3.1 native media and iOS audio unlock applied')

from mickey_patch_v14 import patch as patch_v14
from mickey_patch_model_v14 import patch as patch_model_v14
p = out / 'index.html'
p.write_text(patch_model_v14(patch_v14(p.read_text(encoding='utf-8'))), encoding='utf-8')
print('Mickey Adventure v1.4: environment and plush hooded character upgrade')

from mickey_patch_v15 import patch as patch_v15
p = out / 'index.html'
p.write_text(patch_v15(p.read_text(encoding='utf-8')), encoding='utf-8')
print('Mickey Adventure v1.5: hood removed and painterly forest graphics')

from mickey_patch_v16 import patch as patch_v16
p = out / 'index.html'
p.write_text(patch_v16(p.read_text(encoding='utf-8')), encoding='utf-8')
print('Mickey Adventure v1.6: dynamic shadow maps and procedural material textures')

from mickey_v20 import build_v20
build_v20(out)

from mickey_v21 import build_v21
build_v21(out)

from mickey_v23 import build_v23
build_v23(out)

from mickey_v24 import build_v24
build_v24(out)

from mickey_v25 import build_v25
build_v25(out)

from mickey_v251 import build_v251
build_v251(out)

from mickey_v252 import build_v252
build_v252(out)

from mickey_v26 import build_v26
build_v26(out)

from mickey_v261 import build_v261
build_v261(out)

from mickey_v27 import build_v27
build_v27(out)

from mickey_v29 import build_v29
build_v29(out)

from mickey_pui_v282 import build_v282
build_v282(out)

from mickey_v283 import build_v283
build_v283(out)

from mickey_v284 import build_v284
build_v284(out)

from mickey_v290 import build_v290
build_v290(out)

from mickey_v291 import build_v291
build_v291(out)

from mickey_v292 import build_v292
build_v292(out)

from mickey_v293 import build_v293
build_v293(out)

from mickey_v294 import build_v294
build_v294(out)

from mickey_v296 import build_v296
build_v296(out)

from mickey_v297 import build_v297
build_v297(out)

from mickey_v298 import build_v298
build_v298(out)

from mickey_v210 import build_v210
build_v210(out)

from mickey_v2101 import build_v2101
build_v2101(out)

from mickey_v211 import build_v211
build_v211(out)

from mickey_v212 import build_v212
build_v212(out)

from mickey_v213 import build_v213
build_v213(out)

from mickey_v214 import build_v214
build_v214(out)
