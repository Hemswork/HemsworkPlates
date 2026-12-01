# 1) Compila todos los .lua con Lua real.  2) Prueba la logica del rastro de dano
# sacando ese trozo tal cual del archivo y ejecutandolo con dobles de prueba.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import glob, re
from lupa import LuaRuntime
B = _ROOT
lua = LuaRuntime(unpack_returned_tuples=True)
compile_ = lua.eval('function(src, name) local f, e = load(src, name) return f ~= nil, e end')
for p in sorted(glob.glob(B + '**/*.lua', recursive=True)):
    if 'tests' in p.replace(chr(92), '/').split('/'): continue
    ok, err = compile_(open(p, encoding='utf-8').read(), p.split('/')[-1].split('\\')[-1])
    print('compila' if ok else 'ERROR', p.split('\\')[-1], err or '')
    assert ok

src = open(B + 'Core/HemsworkPlates.lua', encoding='utf-8').read()
chunk = src[src.index('local trailing = {}'):src.index('function UpdatePlate(plate)')]
L = LuaRuntime(unpack_returned_tuples=True)
L.execute('''
NOW = 0
function GetTime() return NOW end
cfg = { healthTrail = true, height = 11, shape = "classic" }
SP = {}
fills = {}
function SetFill(p, w, h, pct, round) p.pct = pct; p.f.shown = true end
function NewSp()
  local f = { shown = false }
  function f:Hide() self.shown = false end
  return { mode = "normal", fw = 100, trail = { f = f } }
end
''')
L.execute(chunk + '\nT = { Update = UpdateTrail, Step = StepTrails, list = trailing }')
T = L.globals().T
sp = L.eval('NewSp()')
g = L.globals()

def st(label):
    f = sp.trail.f
    print('%-36s vida_rastro=%s objetivo=%s visible=%s' % (label, sp.trailPct, sp.trailTarget, f.shown))

T.Update(sp, 1.0, False); st('1) vida llena')
assert not sp.trail.f.shown
T.Update(sp, 0.7, False); st('2) golpe a 70%')
assert sp.trail.f.shown and sp.trailPct == 1.0 and sp.trailTarget == 0.7
g.NOW = 0.2; T.Step(0.2); st('3) 0.2 s: aun quieto')
assert sp.trailPct == 1.0
T.Update(sp, 0.7, False); st('4) repaso sin cambio (no reinicia)')
g.NOW = 0.5
for i in range(10):
    g.NOW += 0.05; T.Step(0.05)
st('5) 0.5 s despues: encogiendose')
assert 0.7 < sp.trailPct < 1.0
for i in range(40):
    g.NOW += 0.05; T.Step(0.05)
st('6) termina: llega al 70%')
assert not sp.trail.f.shown and abs(sp.trailPct - 0.7) < 1e-9 and sp.trailTarget is None
T.Update(sp, 0.4, False); st('7) otro golpe a 40%')
T.Update(sp, 0.9, False); st('8) le curan a 90%: sin rastro')
assert not sp.trail.f.shown and sp.trailPct == 0.9
g.cfg.healthTrail = False
T.Update(sp, 0.5, False); st('9) opcion desactivada')
assert not sp.trail.f.shown
print('OK: rastro de dano correcto')
