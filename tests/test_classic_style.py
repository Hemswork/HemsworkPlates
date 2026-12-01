# Estilo "Por defecto de WotLK Classic" (nombre a la izquierda)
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
SP.cfg.shape = 'modern'; SP.cfg.targetMark = True; SP.cfg.barlessArena = 2; SP.Refresh()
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
    'estilo guardado': SP.cfg.shape == 'modern',
    'nombre centrado sobre la barra': pt(sp.name)[1] == 'BOTTOM' and pt(sp.name)[3] == 'TOP' and sp.name._justifyH in (None, 'CENTER'),
    'nombre por encima del borde grueso': pt(sp.name)[5] > sp.olB,
    'cruz a la izquierda del texto del nombre': sp.heal._shown and pt(sp.heal)[1] == 'RIGHT' and pt(sp.heal)[3] == 'CENTER',
    'flecha del target sobre el nombre': sp.x.mark._shown and L.eval('function(a, b) return a == b end')(pt(sp.x.mark)[2], sp.name),
    'aliado solo con nombre: centrado': al.mode == 'barless' and pt(al.name)[1] == 'BOTTOM',
    'esquinas: radio ~1/3 de la altura, no pildora': 2 <= sp.fillp.rr < sp._h / 2 and sp.bgp.rr == sp.fillp.rr,
    'contorno negro tambien redondeado': sp.outline.f._shown and sp.outline.caps[1]._shown and sp.outline.caps[2]._shown,
    'centro y extremos con la misma textura (mismo brillo)': sp.fillp.m._tex.endswith('classic_bar.tga') and sp.fillp.caps[1]._tex.endswith('classic_cap.tga'),
    'sin sombra cuadrada': not sp.shf._shown,
    'fondo: extremo, centro, extremo = ancho': abs(sp.bgp.caps[1]._w + sp.bgp.m._w + sp.bgp.caps[2]._w - sp._w) < 1e-6,
    'vida al 100%: extremo derecho visible': sp.fillp.caps[2]._shown and abs(sp.fillp.caps[2]._w - sp.fillp.rr) < 1e-6,
    'borde de 4px': abs(abs(sp.outline.f._pts[1][4]) - 3 * sp.olB / 3) < 1e-6 and sp.olB > 0,
    'el borde envuelve el nivel': sp.lvbg._shown and abs(sp.outline.rw - (sp._w + 2 * sp.olB + sp.olExt)) < 1e-6 and abs(sp.outline.f._pts[2][4] - (sp.olB + sp.olExt)) < 1e-6,
    'nivel centrado en su hueco': pt(sp.level)[1] == 'CENTER',
    'aliado solo con nombre: sin hueco de nivel': not al.lvbg._shown,
}
L.execute('function SetHP(u, v) UNITS[u].hp = v end')
g.SetHP('arena1', 50); g.Fire('UNIT_HEALTH', 'arena1'); frames(10)
res['vida al 50%: sin extremo derecho'] = (not sp.fillp.caps[2]._shown) and sp.fillp.caps[1]._shown
SP.cfg.hideMaxLevel = True; g.SetHP('arena1', 49); SP.Refresh(); sp.lvlStr = None; g.Fire('UNIT_HEALTH', 'arena1'); frames(10)
res['sin nivel el borde se cierra en la barra'] = (not sp.lvbg._shown) and abs(sp.outline.rw - (sp._w + 2 * sp.olB)) < 1e-6
SP.cfg.hideMaxLevel = False
SP.cfg.shape = 'classic'; SP.Refresh(); frames(5)
res['al volver a Clasico el nombre va centrado'] = pt(sp.name)[1] == 'BOTTOM'
res['Clasico: vuelve la textura elegida'] = not sp.fillp.m._tex.endswith('classic_bar.tga') and sp.bgp.m._tex.endswith('WHITE8X8')
res['Clasico: barra cuadrada y sin circulo'] = sp.outline.f._shown and not sp.outline.caps[1]._shown and sp.fillp.rr is None and not sp.lvbg._shown
SP.cfg.shape = 'old'; SP.Refresh(); frames(5)
res['Antiguo: ni redondo ni cuadrado (marco dorado)'] = not sp.outline.f._shown and sp.border._shown and not sp.lvbg._shown
for k, v in res.items():
    print('%-48s %s' % (k, 'OK' if v else 'FALLA'))
errs = [m for m in g.LOG.values() if 'error' in m.lower()]
print('errores:', errs or 'ninguno')
assert all(res.values()) and not errs
print('OK:', NAME)
