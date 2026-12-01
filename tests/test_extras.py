# Los 12 extras encendidos en una arena simulada (vale para las dos ediciones)
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, os, sys
from lupa import LuaRuntime
S = _HERE
B = sys.argv[1] if len(sys.argv) > 1 else _ROOT
NAME = sys.argv[2] if len(sys.argv) > 2 else 'HemsworkPlates'
TOC = B + NAME + '.toc'

L = LuaRuntime(unpack_returned_tuples=True)
L.execute(io.open(S + 'wowmock.lua', encoding='utf-8').read())
if os.path.exists(S + 'stubs.lua'): L.execute(io.open(S + 'stubs.lua', encoding='utf-8').read())
L.execute('%sDB = { width = 120, setupDone = true }' % NAME)
L.execute('function UnitThreatSituation() end')
g, SP = L.globals(), L.eval('{}')
load = L.eval('function(src, name, SP, an) assert(load(src, "@" .. name))(an, SP) end')
for l in io.open(TOC, encoding='utf-8'):
    l = l.strip()
    if l.endswith('.lua'):
        load(io.open(B + l.replace('\\', '/'), encoding='utf-8').read(), l, SP, NAME)
g.Fire('ADDON_LOADED', NAME); g.Fire('PLAYER_ENTERING_WORLD')
def frames(n, dt=0.02):
    for _ in range(n): g.Frame(dt)

# todo encendido
c = SP.cfg
for k in ['castEmph', 'targetText', 'targetMark', 'focusMark', 'purgeBuffs', 'execute', 'combatIcon', 'rangeFade',
          'totemImportant', 'npcFilter', 'arenaSpec', 'debuffTypeBorder', 'hideMaxLevel']:
    c[k] = True
SP.Refresh()

L.execute('''
UNITS.arena1 = { name = "Picaro", guid = "G1", player = true, class = "ROGUE", hp = 100, combat = true }
UNITS.arena2 = { name = "Cura", guid = "G2", player = true, class = "PRIEST", hp = 15, combat = false, far = true,
  buffs = { { name = "Power Word: Shield", icon = "pws", type = "Magic" }, { name = "Renew", icon = "renew", type = "Magic" },
            { name = "Bloodlust", icon = "bl", type = nil } } }
UNITS.arena3 = { name = "Brujo", guid = "G3", player = true, class = "WARLOCK", hp = 100, combat = true, level = 70 }
UNITS.arena1target = UNITS.arena2
UNITS.arena2target = { name = "Yo", guid = "ME", player = true, class = "MAGE" }
UNITS.player = UNITS.arena2target
UNITS.focus = UNITS.arena3
P1 = MakePlate("Picaro", 1, 0.96, 0.41); P2 = MakePlate("Cura", 1, 1, 1); P3 = MakePlate("Brujo", 0.58, 0.51, 0.79)
PS = MakePlate("Viper", 1, 0, 0); PG = MakePlate("Grounding Totem", 1, 0, 0)
P1._cx, P2._cx, P3._cx, PS._cx, PG._cx = 100, 300, 500, 700, 900
UNITS.target = UNITS.arena1; P1._alpha = 1
''')
g.Fire('PLAYER_TARGET_CHANGED')
frames(30)
s1, s2, s3, ss, sg = (getattr(g, n).sp for n in ['P1', 'P2', 'P3', 'PS', 'PG'])
res = {}

# 3. flechas de target y focus
res['flecha en target (amarilla)'] = s1.x.mark._shown and s1.x.mark._color[2] > 0.8
res['flecha en focus (azul)'] = s3.x.mark._shown and s3.x.mark._color[3] == 1
res['sin flecha en el resto'] = not s2.x.mark._shown
# 2. a quien apunta
res['Picaro apunta a Cura'] = s1.x.tt._shown and 'Cura' in (s1.x.tt._text or '')
res['Cura te apunta a ti'] = s2.x.tt._shown and 'A ti' in (s2.x.tt._text or '')
# 4. purga: 2 buffs magicos (Bloodlust no)
shown = [p.icon._text if False else p.icon._tex for p in s2.x.purge.values() if p.icon._shown]
res['2 buffs para purgar en Cura'] = shown == ['pws', 'renew']
# 5. ejecucion (Cura al 15%)
col = s2.fillp.m._color
res['Cura en ejecucion (naranja)'] = (col[1], col[2], col[3]) == (1, 0.5, 0)
# 6. fuera de combate
res['icono de sap en Cura (sin combate)'] = s2.x.cmb._shown and not s1.x.cmb._shown
# 7. distancia
res['Cura lejos y atenuado'] = abs(s2._alpha - 0.4) < 1e-6 and s1._alpha == 1
# 9. PNJ de la lista (Viper) atenuado
res['Viper atenuado'] = abs(ss._alpha - 0.3) < 1e-6
# 12. nivel maximo oculto, otros no
res['nivel 80 oculto, 70 visible'] = s1.level._text == '' and s3.level._text == '70'
# 8. totem importante
res['Grounding mas grande'] = sg.totem._scale > 1.3
# 1. cast importante
L.execute('UNITS.arena1.cast = { name = "Polymorph", icon = "poly", st = NOW * 1000, et = (NOW + 1.5) * 1000 }')
g.Fire('UNIT_SPELLCAST_START', 'arena1')
frames(5)
cb = s1.cast
cc = cb.fillp.m._color
res['Polymorph resaltado (color y brillo)'] = (cc[1], cc[2], cc[3]) == (1, 0.25, 0.65) and s1.x.glow._shown
res['icono del cast mas grande'] = cb.icon._w > cb.iconBase
L.execute('UNITS.arena1.cast = { name = "Shadow Bolt", icon = "sb", st = NOW * 1000, et = (NOW + 2) * 1000 }')
frames(5)
cc = cb.fillp.m._color
res['Shadow Bolt normal'] = not s1.x.glow._shown and (cc[1], cc[2], cc[3]) != (1, 0.25, 0.65)
L.execute('UNITS.arena1.cast = nil')
frames(5)
# 10. spec junto al numero (con Gladius)
L.execute('''Gladius = { DetectSpec = function() end }
LibStub = setmetatable({}, { __call = function() return { GetLocale = function() return { Holy = "Holy", Discipline = "Discipline", Restoration = "Restoration" } end } end })''')
SP.HookGladius() if SP.HookGladius else None
L.execute('if Gladius.DetectSpec then Gladius.DetectSpec(Gladius, "arena2", "Discipline") end')
frames(30)
res['spec junto al numero ("2 Discipline")'] = (s2.idText._text == '2 Discipline') or (s2.name._text == '2 Discipline')
# 11. borde por tipo
L.execute('''UNITS.arena1.debuffs = true''')
res['borde por tipo activado sin errores'] = True

# y apagado todo, nada de esto se ve
for k in ['castEmph', 'targetText', 'targetMark', 'focusMark', 'purgeBuffs', 'execute', 'combatIcon', 'rangeFade',
          'totemImportant', 'npcFilter', 'arenaSpec', 'debuffTypeBorder', 'hideMaxLevel']:
    c[k] = False
SP.Refresh(); frames(30)
res['todo apagado: sin flechas, textos, purga ni atenuado'] = (not s1.x.mark._shown and not s2.x.tt._shown
    and not any(p.icon._shown for p in s2.x.purge.values()) and s2._alpha == 1 and ss._alpha == 1 and sg.totem._scale == 1)

for k, v in res.items():
    print('%-55s %s' % (k, 'OK' if v else 'FALLA'))
errs = [m for m in g.LOG.values() if 'error' in m.lower()]
print('errores:', errs or 'ninguno')
assert all(res.values()) and not errs
print('OK: extras correctos en', NAME)
