# Panel nuevo: menu, filas, interruptores, "Mas opciones", buscador y tarjetas "En uso"
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, os
from lupa import LuaRuntime
B = _ROOT
S = _HERE
L = LuaRuntime(unpack_returned_tuples=True)
L.execute(io.open(S + 'wowmock.lua', encoding='utf-8').read())
if os.path.exists(S + 'stubs.lua'): L.execute(io.open(S + 'stubs.lua', encoding='utf-8').read())
L.execute('HemsworkPlatesDB = { width = 120, setupDone = true }')
g = L.globals(); SP = L.eval('{}')
load = L.eval('function(src, name, SP) assert(load(src, "@" .. name))("HemsworkPlates", SP) end')
for f in [l.strip() for l in io.open(B + 'HemsworkPlates.toc', encoding='utf-8') if l.strip().endswith('.lua')]:
    load(io.open(B + f.replace('\\', '/'), encoding='utf-8').read(), f, SP)
g.Fire('ADDON_LOADED', 'HemsworkPlates'); g.Fire('PLAYER_ENTERING_WORLD')
SP.OpenConfig()
cf = g.HemsworkPlatesConfig
assert cf._shown

L.execute('''
function Find(pred) for _, f in ipairs(ALL) do if pred(f) then return f end end end
function FindAll(pred) local o = {} for _, f in ipairs(ALL) do if pred(f) then o[#o + 1] = f end end return o end
function Under(f, root) while f do if f == root then return true end f = f._parent end return false end
''')
side_buttons = list(L.eval('''FindAll(function(f) return f._kind == "Button" and f.text and f.bg and f.mark end)''').values())
names = [b.text._text for b in side_buttons]
print('menu:', names, ' abajo:', [b.text._text for b in side_buttons if b.bottom])
assert len(names) == 9

# --- un interruptor: la fila entera cambia la opcion y quita "En uso" ---
SP.ApplyPreset('arena_both')
assert SP.cfg.activePreset == 'arena_both'
cards = list(L.eval('FindAll(function(f) return f.UpdateStatus and f.status end)').values())
inuse = [c for c in cards if c.status._text == 'En uso']
print('tarjetas: %d, en uso: %d' % (len(cards), len(inuse)))
assert len(inuse) >= 1
row = L.eval('''Find(function(f) return f.label and f.label._text == "Centrar sobre la cabeza" and f.Refresh end)''')
btn = [k for k in row._kids.values() if k._kind == 'Button'][0]
before = SP.cfg.centerPlate
btn._scripts.OnClick(btn)
print('interruptor "Centrar sobre la cabeza": %s -> %s, perfil en uso: %s' % (before, SP.cfg.centerPlate, SP.cfg.activePreset))
assert SP.cfg.centerPlate != before and SP.cfg.activePreset is None
assert not [c for c in cards if c.status._text == 'En uso'], 'al tocar algo ya no esta "En uso"'

# --- "Mas opciones": plegado por defecto, al pulsar crece la pagina ---
more = L.eval('''Find(function(f) return f._kind == "Button" and f._scripts.OnClick and f._regions[2] and f._regions[2]._text
  and string.find(f._regions[2]._text, "Mas opciones", 1, true) end)''')
label = more._regions[2]
blk = L.eval('function(more) local p = more._parent._parent; return p end')(more)
h0 = blk._h
print('boton:', label._text, ' alto de la pagina:', h0)
more._scripts.OnClick(more)
print('desplegado:', label._text, ' alto:', blk._h)
assert blk._h > h0
more._scripts.OnClick(more)
assert blk._h == h0

# --- buscador: una opcion plegada se despliega al elegirla ---
sb = L.eval('''Find(function(f) return f._kind == "EditBox" and f._scripts.OnTextChanged and f._parent and f._parent._parent == HemsworkPlatesConfig end)''')
sb._text = 'sombra'
sb._scripts.OnTextChanged(sb)
rows = list(L.eval('FindAll(function(f) return f._kind == "Button" and f.e and f._shown end)').values())
print('buscar "sombra":', [r.text._text for r in rows])
target = [r for r in rows if 'Tamano de la sombra' in r.text._text][0]
grp = target.e.block.group
assert grp and not grp.open
target._scripts.OnClick(target)
print('tras elegir "Tamano de la sombra": grupo abierto =', grp.open, ' seccion =', cf.selected)
assert grp.open and cf.selected == 2

errs = [m for m in g.LOG.values() if 'error' in m.lower()]
print('errores:', errs or 'ninguno')
assert not errs
print('OK: panel nuevo correcto')
