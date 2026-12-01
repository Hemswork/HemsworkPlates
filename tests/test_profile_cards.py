# Perfiles: tarjetas grandes de 2 en fila con las placas a tamano real (nitidas),
# y que en cada una quepa la placa entera. El asistente sigue con las pequenas.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, os
from lupa import LuaRuntime
L = LuaRuntime(unpack_returned_tuples=True)
L.execute(io.open(_HERE + 'wowmock.lua', encoding='utf-8').read())
if os.path.exists(_HERE + 'stubs.lua'): L.execute(io.open(_HERE + 'stubs.lua', encoding='utf-8').read())
L.execute('HemsworkPlatesDB = { width = 120, setupDone = true }')
g = L.globals(); SP = L.eval('{}')
load = L.eval('function(src, name, SP) assert(load(src, "@" .. name))("HemsworkPlates", SP) end')
for f in [l.strip() for l in io.open(_ROOT + 'HemsworkPlates.toc', encoding='utf-8') if l.strip().endswith('.lua')]:
    load(io.open(_ROOT + f.replace('\\', '/'), encoding='utf-8').read(), f, SP)
g.Fire('ADDON_LOADED', 'HemsworkPlates'); g.Fire('PLAYER_ENTERING_WORLD')
SP.OpenConfig()
L.execute('function FindAll(pred) local o = {} for _, f in ipairs(ALL) do if pred(f) then o[#o + 1] = f end end return o end')
cards = list(L.eval('FindAll(function(f) return f.UpdateStatus and f.status end)').values())
big = [c for c in cards if c._w == 248]
res = {}
res['6 tarjetas grandes en Perfiles'] = len(big) == len(list(SP.PRESETS.values()))
xs = sorted(set(round(c._pts[1][2]) for c in big))
res['2 columnas que caben en la pagina (516)'] = len(xs) == 2 and xs[1] + 248 <= 516 + 1e-6
fits = True
for c in big:
    zone = [k for k in c._kids.values() if k._scripts.OnShow][0]
    zone._scripts.OnShow(zone)
    for kind in ('enemy', 'ally'):
        pv = zone[kind]
        if pv._scale != 1:
            fits = False
        sp = pv.sp
        # barra + icono de clase a la izquierda + nivel a la derecha
        need = sp._w * (sp._scale or 1) + 60
        if need > zone._w if zone._w else need > 240:
            print('no cabe:', c.title._text, kind, need)
            fits = False
res['placas a tamano real (escala 1) y caben'] = fits
res['zona de la vista previa mas alta'] = all(abs([k for k in c._kids.values() if k._scripts.OnShow][0]._h - 143) < 1e-6 for c in big)
for k, v in res.items():
    print('%-44s %s' % (k, 'OK' if v else 'FALLA'))
errs = [m for m in g.LOG.values() if 'error' in m.lower()]
print('errores:', errs or 'ninguno')
assert all(res.values()) and not errs
print('OK: tarjetas de perfil nitidas')
