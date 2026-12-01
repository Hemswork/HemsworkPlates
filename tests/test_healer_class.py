# El mago no puede salir como healer aunque le llegue un aura o un aviso de healer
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
L.execute('%sDB = { width = 120, setupDone = true }' % NAME)
L.execute('function UnitThreatSituation() end')
L.execute('''SPELLS = SPELLS or {}''')
g, SP = L.globals(), L.eval('{}')
load = L.eval('function(src, name, SP, an) assert(load(src, "@" .. name))(an, SP) end')
for l in io.open(B + NAME + '.toc', encoding='utf-8'):
    l = l.strip()
    if l.endswith('.lua'):
        load(io.open(B + l.replace('\\', '/'), encoding='utf-8').read(), l, SP, NAME)
g.Fire('ADDON_LOADED', NAME); g.Fire('PLAYER_ENTERING_WORLD')
def frames(n):
    for _ in range(n): g.Frame(0.02)
L.execute('''
UNITS.arena1 = { name = "Mago", guid = "M", player = true, class = "MAGE", hp = 100 }
UNITS.arena2 = { name = "Druida", guid = "D", player = true, class = "DRUID", hp = 100 }
UNITS.arena3 = { name = "Sombras", guid = "P", player = true, class = "PRIEST", hp = 100 }
P1 = MakePlate("Mago", 0.41, 0.8, 0.94); P2 = MakePlate("Druida", 1, 0.49, 0.04); P3 = MakePlate("Sombras", 1, 1, 1)
P1._cx, P2._cx, P3._cx = 100, 300, 500
function CL(sub, src, name, id, spell) Fire("COMBAT_LOG_EVENT_UNFILTERED", NOW, sub, src, name, 0, src, name, 0, id, spell) end
''')
frames(20)
sm, sd, spr = g.P1.sp, g.P2.sp, g.P3.sp
res = {}
# el aura de la forma de Arbol del druida le llega al mago (y al priest) como si fuera suya
g.CL('SPELL_AURA_APPLIED', 'M', 'Mago', 33891, 'Tree of Life')
g.CL('SPELL_AURA_APPLIED', 'P', 'Sombras', 33891, 'Tree of Life')
frames(5)
res['mago con aura de Arbol: SIN cruz'] = not sm.heal._shown
res['priest con aura de Arbol: SIN cruz'] = not spr.heal._shown
# el druida usa Swiftmend: el si es healer
g.CL('SPELL_CAST_SUCCESS', 'D', 'Druida', 18562, 'Swiftmend')
frames(5)
res['druida que usa Swiftmend: CON cruz'] = sd.heal._shown
# Gladius se equivoca con el mago
L.execute('''Gladius = { DetectSpec = function() end }
LibStub = setmetatable({}, { __call = function() return { GetLocale = function() return { Holy = "Holy", Discipline = "Discipline", Restoration = "Restoration" } end } end })''')
SP.HookGladius()
L.execute('Gladius.DetectSpec(Gladius, "arena1", "Restoration")')
frames(20)
res['Gladius dice "Restoration" del mago: SIN cruz'] = not sm.heal._shown
# el priest despues usa Penance: ahora si
g.CL('SPELL_HEAL', 'P', 'Sombras', 47540, 'Penance')
frames(20)
res['priest que usa Penance: CON cruz'] = spr.heal._shown
for k, v in res.items():
    print('%-48s %s' % (k, 'OK' if v else 'FALLA'))
errs = [m for m in g.LOG.values() if 'error' in m.lower()]
print('errores:', errs or 'ninguno')
assert all(res.values()) and not errs
print('OK:', NAME)
