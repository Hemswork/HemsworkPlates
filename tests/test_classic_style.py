# La placa clásica sigue funcionando al cargar ajustes de versiones anteriores.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, os, sys
from lupa import LuaRuntime
S = _HERE
B = sys.argv[1] if len(sys.argv) > 1 else _ROOT
NAME = sys.argv[2] if len(sys.argv) > 2 else 'HemsworkPlates'
L = LuaRuntime(unpack_returned_tuples=True)
L.execute(io.open(S + 'wowmock.lua', encoding='utf-8').read())
if os.path.exists(S + 'stubs.lua'): L.execute(io.open(S + 'stubs.lua', encoding='utf-8').read())
L.execute('%sDB = { width = 120, setupDone = true, shape = "modern", targetMark = true, barlessArena = 2 }' % NAME)
L.execute('function UnitThreatSituation() end')
g, SP = L.globals(), L.eval('{}')
load = L.eval('function(src, name, SP, an) assert(load(src, "@" .. name))(an, SP) end')
for l in io.open(B + NAME + '.toc', encoding='utf-8'):
    l = l.strip()
    if l.endswith('.lua'):
        load(io.open(B + l.replace('\\', '/'), encoding='utf-8').read(), l, SP, NAME)
g.Fire('ADDON_LOADED', NAME); g.Fire('PLAYER_ENTERING_WORLD')
assert SP.cfg.shape == 'classic'
SP.cfg.targetMark = True; SP.cfg.barlessArena = 2; SP.Refresh()
def frames(n):
    for _ in range(n): g.Frame(0.02)
L.execute('''
UNITS.arena1 = { name = "Gekku", guid = "G1", player = true, class = "PRIEST", hp = 100 }
UNITS.party1 = { name = "Amigo", guid = "P1", player = true, class = "MAGE", hp = 100, friend = true }
UNITS.target = UNITS.arena1
P1 = MakePlate("Gekku", 1, 1, 1); P1._alpha = 1; P2 = MakePlate("Amigo", 0, 0, 1)
P1._cx, P2._cx = 200, 600
Fire("COMBAT_LOG_EVENT_UNFILTERED", NOW, "SPELL_HEAL", "G1", "Gekku", 0, "G1", "Gekku", 0, 47540, "Penance")
''')
g.Fire('PLAYER_TARGET_CHANGED')
frames(30)
sp, al = g.P1.sp, g.P2.sp
pt = lambda f, i=1: f._pts[i]
res = {
    'estilo guardado': SP.cfg.shape == 'classic',
    'nombre centrado sobre la barra': pt(sp.name)[1] == 'BOTTOM' and pt(sp.name)[3] == 'TOP' and sp.name._justifyH in (None, 'CENTER'),
    'nombre por encima de la barra': pt(sp.name)[5] > 0,
    'cruz a la izquierda del texto del nombre': sp.heal._shown and pt(sp.heal)[1] == 'RIGHT' and pt(sp.heal)[3] == 'CENTER',
    'flecha del target sobre el nombre': sp.x.mark._shown and L.eval('function(a, b) return a == b end')(pt(sp.x.mark)[2], sp.name),
    'aliado solo con nombre: centrado': al.mode == 'barless' and pt(al.name)[1] == 'BOTTOM',
    'marco sencillo': sp.outline.f._shown and not sp.border._shown,
    'textura elegida': sp.fillp.m._tex == SP.cfg.texture,
    'nivel junto a la barra': pt(sp.level)[1] == 'LEFT',
}
g.UNITS.arena1.hp = 50
g.Fire('UNIT_HEALTH', 'arena1')
frames(10)
res['vida al 50%'] = abs(sp.fillp.f._w - sp._w / 2) < 1e-6
SP.cfg.hideMaxLevel = True
SP.Refresh()
frames(10)
res['nivel máximo oculto'] = sp.level._text == ''
for k, v in res.items():
    print('%-48s %s' % (k, 'OK' if v else 'FALLA'))
errs = [m for m in g.LOG.values() if 'error' in m.lower()]
print('errores:', errs or 'ninguno')
assert all(res.values()) and not errs
print('OK:', NAME)
