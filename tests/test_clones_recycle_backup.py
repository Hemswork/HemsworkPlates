# Imagenes del mago, placas reutilizadas, copia de seguridad y opciones del estilo Classic
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, os, sys
from lupa import LuaRuntime
S = _HERE
B = sys.argv[1] if len(sys.argv) > 1 else _ROOT
NAME = 'HemsworkPlates'

def client(db):
    L = LuaRuntime(unpack_returned_tuples=True)
    L.execute(io.open(S + 'wowmock.lua', encoding='utf-8').read())
    if os.path.exists(S + 'stubs.lua'): L.execute(io.open(S + 'stubs.lua', encoding='utf-8').read())
    L.execute(db)
    L.execute('function UnitThreatSituation() end; function ReloadUI() RELOADED = true end')
    # vida real de jugador: 20000
    L.execute('''local hm, h = UnitHealthMax, UnitHealth
        function UnitHealthMax(t) return hm(t) * 200 end
        function UnitHealth(t) return h(t) * 200 end''')
    g, SP = L.globals(), L.eval('{}')
    load = L.eval('function(src, name, SP, an) assert(load(src, "@" .. name))(an, SP) end')
    for l in io.open(B + NAME + '.toc', encoding='utf-8'):
        l = l.strip()
        if l.endswith('.lua'):
            load(io.open(B + l.replace('\\', '/'), encoding='utf-8').read(), l, SP, NAME)
    g.Fire('ADDON_LOADED', NAME); g.Fire('PLAYER_ENTERING_WORLD')
    return L, g, SP

def frames(g, n):
    for _ in range(n): g.Frame(0.02)

res = {}
same = None

# ---------------- imagenes del mago ----------------
L, g, SP = client('HemsworkPlatesDB = { setupDone = true, arenaIDs = true }')
same = L.eval('function(a, b) return a == b end')
L.execute('''
ZONE = "arena"
UNITS.arena1 = { name = "Magox", guid = "M1", player = true, class = "MAGE", hp = 100 }
P1, H1 = MakePlate("Magox", 0.41, 0.8, 0.94)      -- el mago de verdad
P2, H2 = MakePlate("Magox", 1, 0, 0)              -- imagen: barra roja de PNJ
P3, H3 = MakePlate("Magox", 0.41, 0.8, 0.94)      -- imagen con el color de clase pero poca vida
for _, h in ipairs({ H1, H2 }) do h._max, h._value = 20000, 20000 end
H3._max, H3._value = 6000, 6000
P1._cx, P2._cx, P3._cx = 200, 400, 600
''')
g.Fire('ZONE_CHANGED_NEW_AREA'); g.Fire('ARENA_OPPONENT_UPDATE', 'arena1', 'seen')
frames(g, 30)
s1, s2, s3 = g.P1.sp, g.P2.sp, g.P3.sp
zone_ok = s1.idText._shown
res['el mago de verdad lleva su numero'] = zone_ok
res['el mago de verdad no se atenua'] = s1._alpha == 1 and not s1.cloneFaded
res['imagen (barra de PNJ): atenuada al 40%'] = s2.cloneFaded and abs(s2._alpha - 0.4) < 1e-6
res['imagen (poca vida): atenuada'] = s3.cloneFaded and abs(s3._alpha - 0.4) < 1e-6
res['imagenes sin numero, sin cast'] = not s2.idText._shown and not s3.idText._shown and s2.noCast and s3.noCast
res['imagenes sin token del mago'] = g.P2.spUnit is None and g.P3.spUnit is None
# si targeteas una imagen: se ve entera y el mago de verdad no se marca
L.execute('UNITS.target = { name = "Magox", guid = "C9", player = false, hp = 100 }; P2._alpha = 1; P1._alpha = 0.7; P3._alpha = 0.7')
g.Fire('PLAYER_TARGET_CHANGED'); frames(g, 10)
res['imagen targeteada: opaca y sin numero'] = s2._alpha == 1 and not s2.idText._shown
res['el mago no se cree target'] = not s1.isTarget
L.execute('UNITS.target = nil; P2._alpha = 0.7'); g.Fire('PLAYER_TARGET_CHANGED')
SP.cfg.cloneFade = False; SP.Refresh(); frames(g, 5)
res['opcion apagada: imagenes opacas'] = s2._alpha == 1 and s3._alpha == 1 and not s2.idText._shown
SP.cfg.cloneFade = True; SP.cfg.cloneAlpha = 0.25; SP.Refresh(); frames(g, 5)
res['opacidad configurable'] = abs(s2._alpha - 0.25) < 1e-6

# ---------------- placa reutilizada ----------------
L.execute('''
UNITS.arena2 = { name = "Curita", guid = "G2", player = true, class = "PRIEST", hp = 100,
  cast = { name = "Flash Heal", icon = "x", st = NOW * 1000, et = NOW * 1000 + 5000 } }
UNITS.target = UNITS.arena2
P4, H4 = MakePlate("Curita", 1, 1, 1); P4._alpha = 1; P4._cx = 800
H4._max, H4._value = 20000, 20000
Fire("COMBAT_LOG_EVENT_UNFILTERED", NOW, "SPELL_HEAL", "G2", "Curita", 0, "G2", "Curita", 0, 47540, "Penance")
''')
SP.cfg.targetMark = True; SP.cfg.healerEnemy = True; SP.Refresh()
g.Fire('PLAYER_TARGET_CHANGED'); frames(g, 20)
s4 = g.P4.sp
before = s4.idText._shown and s4.heal._shown and s4.cast._shown and s4.x.mark._shown
res['antes: numero, cruz, cast y marca'] = before
# la misma placa pasa a ser un lobo cualquiera
L.execute('''UNITS.target = nil
P4:Hide()
P4.spN.name._text = "Lobo"; H4._barColor = { 1, 0, 0 }; P4._alpha = 0.7
P4:Show()''')
g.Fire('PLAYER_TARGET_CHANGED'); frames(g, 20)
res['reutilizada: sin numero'] = not s4.idText._shown
res['reutilizada: sin cruz de healer'] = not s4.heal._shown
res['reutilizada: sin cast'] = not s4.cast._shown
res['reutilizada: sin marca de target'] = not s4.x.mark._shown
res['reutilizada: sin GUID ni token viejos'] = g.P4.spGUID is None and g.P4.spUnit is None
res['reutilizada: nombre nuevo'] = s4.nameStr == 'Lobo'
res['reutilizada: opaca'] = s4._alpha == 1
res['reutilizada: sin debuff'] = (s4.debuff is None) or not s4.debuff._shown

# ---------------- opciones del estilo Classic ----------------
SP.cfg.shape = 'modern'; SP.cfg.classicBorder = 6; SP.cfg.classicBright = 1; SP.Refresh(); frames(g, 5)
ob6 = abs(s1.outline.f._pts[1][4]); c = s1.fillp.m._color; full = [c[1], c[2], c[3]]
SP.cfg.classicBorder = 3; SP.cfg.classicBright = 0.5; SP.Refresh(); frames(g, 5)
ob3 = abs(s1.outline.f._pts[1][4]); c = s1.fillp.m._color; half = [c[1], c[2], c[3]]
res['Classic: el grosor del borde se aplica'] = ob3 > 0 and abs(ob6 / ob3 - 2) < 1e-6
res['Classic: brillo al 50% = color a la mitad'] = all(abs(half[i] - full[i] * 0.5) < 1e-6 for i in range(3)) and max(full[:3]) > 0.5
res['Classic: las puntas con el mismo brillo'] = all(abs(s1.fillp.caps[1]._color[i + 1] - half[i]) < 1e-6 for i in range(3))
ob = ob3
SP.cfg.shape = 'classic'; SP.Refresh(); frames(g, 5)
c2 = s1.fillp.m._color
res['Clasico: color sin oscurecer'] = max(c2[1], c2[2], c2[3]) > 0.6 and abs(s1.outline.f._pts[1][4]) < ob

errs = [m for m in g.LOG.values() if 'error' in m.lower()]

# ---------------- copia de seguridad ----------------
L2, g2, SP2 = client('HemsworkPlatesDB = { setupDone = true, width = 150, addonVersion = "1.3.0", dbVersion = 9 }')
bk = g2.HemsworkPlatesBackup
res['copia: se guarda al cambiar de version'] = bk is not None and bk.version == '1.3.0' and bk.data.width == 150
res['copia: la config queda en la version nueva'] = g2.HemsworkPlatesDB.addonVersion == SP2.VERSION
res['copia: aviso en el chat'] = any('/hms restaurar' in m for m in g2.LOG.values())
g2.HemsworkPlatesDB.width = 99
g2.SlashCmdList.HEMSWORKPLATES('restaurar')
res['restaurar: vuelve a la copia y recarga'] = g2.HemsworkPlatesDB.width == 150 and g2.RELOADED
L3, g3, SP3 = client('HemsworkPlatesDB = nil')
res['instalacion nueva: sin copia'] = g3.HemsworkPlatesBackup is None
L4, g4, SP4 = client('HemsworkPlatesDB = { setupDone = true, width = 150, addonVersion = "%s" }' % SP2.VERSION)
res['misma version: no se pisa la copia'] = g4.HemsworkPlatesBackup is None
errs += [m for m in g2.LOG.values() if 'error' in m.lower()]

for k, v in res.items():
    print('%-48s %s' % (k, 'OK' if v else 'FALLA'))
print('errores:', errs or 'ninguno')
assert all(res.values()) and not errs
print('OK: mejoras de Warmane')
