import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import re, io
B = _ROOT
cfg = io.open(B + 'Options/Config.lua', encoding='utf-8').read()
loc = io.open(B + 'Core/Locale.lua', encoding='utf-8').read()
used = set(re.findall(r'T\("((?:[^"\\]|\\.)*)"\)', cfg))
# tooltips: cadenas sueltas como argumento de L:Check / L:Slider / L:Color
used |= set(re.findall(r'L:\w+\(T\("(?:[^"\\]|\\.)*"\),\s*"[^"]*",\s*"((?:[^"\\]|\\.)*)"', cfg))
used |= set(re.findall(r'^\s*"((?:[^"\\]|\\.)*)"\)', cfg, re.M))
missing = sorted(u for u in used if '["%s"]' % u not in loc)
print('textos usados:', len(used), ' sin traduccion:', missing)
assert not missing, 'faltan traducciones'
print('OK: todo traducido')
