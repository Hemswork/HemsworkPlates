# Carga el addon entero en un cliente simulado y lo hace funcionar: arena con
# placas, casts, interrupciones, dano, healers, estilos y el panel de opciones.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, sys
from lupa import LuaRuntime
B = sys.argv[1] if len(sys.argv) > 1 else _ROOT
S = _HERE
L = LuaRuntime(unpack_returned_tuples=True)
L.execute(io.open(S + 'wowmock.lua', encoding='utf-8').read())
import os
if os.path.exists(S + 'stubs.lua'): L.execute(io.open(S + 'stubs.lua', encoding='utf-8').read())
g = L.globals()
SP = L.eval('{}')
load = L.eval('function(src, name, SP) local f = assert(load(src, "@" .. name)); f("HemsworkPlates", SP) end')
toc = io.open(B + 'HemsworkPlates.toc', encoding='utf-8').read().split('\n')
files = [l.strip() for l in toc if l.strip().endswith('.lua')]
for f in files:
    load(io.open(B + f.replace('\\', '/'), encoding='utf-8').read(), f, SP)
print('cargado:', ', '.join(files))

def errors():
    return [m for m in g.LOG.values() if 'error' in m.lower()]

def frames(n, dt=0.02):
    for _ in range(n):
        g.Frame(dt)

g.Fire('ADDON_LOADED', 'HemsworkPlates')
g.Fire('PLAYER_LOGIN')
g.Fire('PLAYER_ENTERING_WORLD')
frames(3)

L.execute('''
UNITS.arena1 = { name = "Picaro", guid = "G1", player = true, class = "ROGUE", hp = 100 }
UNITS.arena2 = { name = "Cura", guid = "G2", player = true, class = "PRIEST", hp = 100 }
UNITS.party1 = { name = "Amigo", guid = "P1", player = true, class = "MAGE", hp = 100, friend = true }
P1, HB1 = MakePlate("Picaro", 1, 0.96, 0.41)
P2, HB2 = MakePlate("Cura", 1, 1, 1)
P3, HB3 = MakePlate("Lobo", 1, 0, 0)
P1._cx = 300; P2._cx = 500; P3._cx = 700
''')
frames(30)
P1 = g.P1
sp = P1.sp
assert sp, 'la placa no se construyo'
print('placas construidas:', sum(1 for p in [g.P1, g.P2, g.P3] if p.sp))
assert not errors(), errors()

# --- texturas por placa (antes habia 10 de puntas redondas + 6 de fondos interiores) ---
L.execute('''
function CountTex(o)
  local n = 0
  for _, r in ipairs(o._regions) do if r._kind == "Texture" then n = n + 1 end end
  for _, k in ipairs(o._kids) do n = n + CountTex(k) end
  return n
end''')
print('texturas por placa:', g.CountTex(sp))

# --- posicion: con las placas quietas ya no se recolocan cada frame ---
before = sp._n['SetPoint'] or 0
frames(60)
after = sp._n['SetPoint'] or 0
print('SetPoint de la placa en 60 frames quietos:', after - before)
assert after - before <= 1
g.P1._cx = 310  # se mueve medio pixel... el anclaje a la placa ya la mueve, el ajuste solo si cambia el redondeo
frames(5)

# --- cast: el nombre y el icono se ponen una vez, el tiempo cuando cambia la decima ---
L.execute('UNITS.arena1.cast = { name = "Polymorph", icon = "Interface\\\\Icons\\\\poly", st = NOW * 1000, et = (NOW + 1.5) * 1000 }')
g.Fire('UNIT_SPELLCAST_START', 'arena1')
cb = sp.cast
t0, i0 = cb.text._n['SetText'] or 0, cb.icon._n['SetTexture'] or 0
tm0 = cb.time._n['SetText'] or 0
frames(60, 0.0166)  # ~1 s a 60 fps
print('cast 1 s a 60 fps -> nombre puesto %d veces, icono %d, tiempo %d' % (
    (cb.text._n['SetText'] or 0) - t0, (cb.icon._n['SetTexture'] or 0) - i0, (cb.time._n['SetText'] or 0) - tm0))
assert cb.text._text == 'Polymorph' and cb._shown
assert (cb.text._n['SetText'] or 0) - t0 <= 1 and (cb.icon._n['SetTexture'] or 0) - i0 <= 1
assert (cb.time._n['SetText'] or 0) - tm0 <= 12, 'el tiempo solo cambia ~10 veces por segundo'
print('tiempo mostrado:', cb.time._text)

# --- interrupcion y el siguiente cast vuelve a poner su nombre ---
L.execute('Fire("COMBAT_LOG_EVENT_UNFILTERED", NOW, "SPELL_INTERRUPT", "G9", "Guerrero", 0, "G1", "Picaro", 0, 1766, "Kick", 1, 118, "Polymorph", 64)')
L.execute('UNITS.arena1.cast = nil')
g.Fire('UNIT_SPELLCAST_INTERRUPTED', 'arena1')
frames(2)
print('al cortar:', cb.text._text)
assert cb.text._text.startswith('Interrupted')
frames(150)
L.execute('UNITS.arena1.cast = { name = "Polymorph", icon = "Interface\\\\Icons\\\\poly", st = NOW * 1000, et = (NOW + 1.5) * 1000 }')
g.Fire('UNIT_SPELLCAST_START', 'arena1')
frames(3)
print('siguiente cast:', cb.text._text)
assert cb.text._text == 'Polymorph', 'tras la interrupcion el nombre del cast nuevo debe volver'
L.execute('UNITS.arena1.cast = nil')
frames(10)

# --- dano: rastro ---
L.execute('UNITS.arena1.hp = 60')
g.Fire('UNIT_HEALTH', 'arena1')
frames(2)
print('rastro tras golpe:', sp.trail.f._shown, ' ancho relleno:', round(sp.fillp.f._w, 1), ' rastro:', round(sp.trail.f._w, 1))
assert sp.trail.f._shown and sp.trail.f._w > sp.fillp.f._w
frames(80)
assert not sp.trail.f._shown

# --- healer ---
L.execute('Fire("COMBAT_LOG_EVENT_UNFILTERED", NOW, "SPELL_HEAL", "G2", "Cura", 0, "G1", "Picaro", 0, 47540, "Penance")')
frames(3)
print('cruz de healer en Cura:', g.P2.sp.heal._shown, ' en Picaro:', sp.heal._shown)
assert g.P2.sp.heal._shown and not sp.heal._shown

# --- estilos: Antiguo, Clasico y un perfil viejo con "round" ---
for shape in ['old', 'classic', 'round']:
    SP.cfg.shape = shape
    SP.Refresh()
    frames(3)
    print('estilo %-7s -> queda %-7s  contorno=%s marco dorado=%s' % (shape, SP.cfg.shape, sp.outline.f._shown, sp.border._shown))
assert SP.cfg.shape == 'classic'

# --- opciones guardadas viejas se limpian ---
for k in ['borderSize', 'levelOffset', 'castIconSize', 'borderColor', 'castExtraWidth', 'targetBorderColor', 'hoverBorderColor']:
    assert SP.cfg[k] is None, k

# --- panel de opciones ---
if SP.ToggleConfig:
    SP.ToggleConfig()
    frames(2)
    print('panel abierto')

# ================= funciones para principiantes =================
# --- vistas previas de cada perfil (con SU config, sin tocar la tuya) ---
mine_shape = SP.cfg.shape
holder = L.eval('CreateFrame("Frame", nil, UIParent)')
for p in SP.PRESETS.values():
    c = SP.PresetConfig(p)
    en = SP.NewPreview(holder, 'enemy', c).sp
    al = SP.NewPreview(holder, 'ally', c).sp
    print('preview %-10s estilo=%-7s rival: cast=%s barra=%s | aliado: modo=%-7s marca=%s nombre=%s' % (
        p.id, c.shape, en.cast._shown, en.fillp.f._shown, al.mode, al.ally._shown, al.name._text))
    assert en.cast._shown == bool(c.showCast)
    if p.id == 'arena_mark':
        assert al.mode == 'barless' and al.ally._shown and al.name.GetFont(al.name)[1] == 14
    if p.id == 'arena_both':
        assert al.mode == 'normal' and not al.ally._shown and al.fillp.f._shown
    if p.id == 'hemswork':
        assert c.shape == 'old' and c.scale == 0.8 and c.texture == SP.defaults.texture, 'sin Gladdy usa la textura de Blizzard'
assert SP.cfg.shape == mine_shape, 'pintar las vistas previas no debe cambiar tu config'

# --- marca sobre aliados en placas de verdad ---
SP.cfg.allyMarker = True
SP.cfg.barlessArena = 2
L.execute('P4, HB4 = MakePlate("Amigo", 0, 0, 1); P4._cx = 900')
frames(10)
a4 = g.P4.sp
print('aliado de grupo en arena: modo=%s marca=%s letra=%s' % (a4.mode, a4.ally._shown, a4.name.GetFont(a4.name)[1]))
assert a4.mode == 'barless' and a4.ally._shown
SP.cfg.allyMarker = False
SP.Refresh(); frames(3)
assert not a4.ally._shown
SP.cfg.barlessArena = 0
SP.Refresh(); frames(3)

# --- modo prueba en el target ---
L.execute('UNITS.target = UNITS.arena1; P1._alpha = 1')
g.Fire('PLAYER_TARGET_CHANGED')
frames(5)
SP.TestTarget()
frames(10)
print('prueba en target: cast=%s (%s) cruz=%s debuff=%s' % (sp.cast._shown, sp.cast.text._text, sp.heal._shown, sp.debuff._shown))
assert sp.cast._shown and sp.cast.text._text == 'Polymorph' and sp.heal._shown and sp.debuff._shown
frames(450)  # 9 s
print('tras la prueba: cast=%s cruz=%s' % (sp.cast._shown, sp.heal._shown))
assert not sp.cast._shown and not sp.heal._shown

# --- perfiles ya hechos ---
SP.cfg.language = 'en'
for p in SP.PRESETS.values():
    SP.ApplyPreset(p.id)
    frames(2)
    print('perfil %-9s -> estilo=%s escala=%s alto=%s idioma=%s' % (p.id, SP.cfg.shape, SP.cfg.scale, SP.cfg.height, SP.cfg.language))
    assert SP.cfg.language == 'en', 'el perfil no debe cambiar el idioma'
    for k, v in (p.set.items() if p.set else []):
        assert SP.cfg[k] == v, (p.id, k)
    if p.id == 'hemswork':
        assert SP.cfg.shape == 'old' and SP.cfg.width == 128 and SP.cfg.fontSize == 20
SP.cfg.language = 'auto'
SP.ApplyPreset('classic')

# --- buscador ---
L.execute('''
function FindSearch()
  for _, f in ipairs(ALL) do
    if f._kind == "EditBox" and f._scripts.OnTextChanged and f._parent and f._parent._parent == HemsworkPlatesConfig then return f end
  end
end''')
sb = g.FindSearch()
assert sb, 'no hay buscador'
sb._text = 'healer'
sb._scripts.OnTextChanged(sb)
L.execute('''
function ResultRows()
  local out = {}
  for _, f in ipairs(ALL) do
    if f._kind == "Button" and f.e and f._shown and f.text then out[#out + 1] = f end
  end
  return out
end''')
rows = list(g.ResultRows().values())
print('buscar "healer": %d resultados, el primero: %s' % (len(rows), rows[0].text._text if rows else '-'))
assert rows
rows[0]._scripts.OnClick(rows[0])
print('clic en el resultado -> seccion', g.HemsworkPlatesConfig.selected)
sb._text = 'zzzz'
sb._scripts.OnTextChanged(sb)

# --- asistente ---
SP.ShowWizard()
wz = g.HemsworkPlatesWizard
assert wz and wz._shown
wz.Go(2); wz.Go(3)
wz.Hide(wz)
print('asistente: visto y cerrado -> setupDone =', SP.cfg.setupDone)
assert SP.cfg.setupDone

# --- menu de Interfaz ---
ip = g.HemsworkPlatesInterfacePanel
ip._scripts.OnShow(ip)
print('entrada de Interfaz creada:', ip.name, ip.built)

errs = errors()
print('errores:', errs if errs else 'ninguno')
print('metodos que el mock no tenia:', sorted(g.UNKNOWN.keys()))
assert not errs
print('OK: el addon completo funciona en el cliente simulado')
