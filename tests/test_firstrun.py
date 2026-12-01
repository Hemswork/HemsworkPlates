import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import io, os
from lupa import LuaRuntime
B = _ROOT
S = _HERE
def run(db_lua):
    L = LuaRuntime(unpack_returned_tuples=True)
    L.execute(io.open(S + 'wowmock.lua', encoding='utf-8').read())
    if os.path.exists(S + 'stubs.lua'): L.execute(io.open(S + 'stubs.lua', encoding='utf-8').read())
    if db_lua: L.execute('HemsworkPlatesDB = ' + db_lua)
    g = L.globals(); SP = L.eval('{}')
    load = L.eval('function(src, name, SP) assert(load(src, "@" .. name))("HemsworkPlates", SP) end')
    for f in [l.strip() for l in io.open(B + 'HemsworkPlates.toc', encoding='utf-8') if l.strip().endswith('.lua')]:
        load(io.open(B + f.replace('\\', '/'), encoding='utf-8').read(), f, SP)
    g.Fire('ADDON_LOADED', 'HemsworkPlates'); g.Fire('PLAYER_ENTERING_WORLD')
    for _ in range(200): g.Frame(0.02)
    wz = g.HemsworkPlatesWizard
    return SP.cfg.setupDone, bool(wz and wz._shown)
print('usuario nuevo      -> setupDone=%s asistente visible=%s' % run(None))
print('usuario de antes   -> setupDone=%s asistente visible=%s' % run('{ width = 128, shape = "old" }'))
print('ya hizo asistente  -> setupDone=%s asistente visible=%s' % run('{ width = 128, setupDone = true }'))
a, b, c = run(None), run('{ width = 128 }'), run('{ width = 128, setupDone = true }')
assert a == (False, True) and b == (True, False) and c == (True, False)
print('OK')
