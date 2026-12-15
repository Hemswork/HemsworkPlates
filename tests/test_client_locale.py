# Los textos siguen al cliente aunque cargués un perfil hecho en otro idioma.
from pathlib import Path
from lupa.lua51 import LuaRuntime
from re import findall

tests = Path(__file__).resolve().parent
root = tests.parent
toc = (root / 'HemsworkPlates.toc').read_text(encoding='utf8')
locale_src = (root / 'Core/Locale.lua').read_text(encoding='utf8')
files = [f.replace('\\','/') for f in toc.splitlines() if f.endswith('.lua')]
sources = {f:(root / f).read_text(encoding='utf8') for f in files}
for filename, source in sources.items():
    for key in findall(r'\bT\("((?:[^"\\]|\\.)*)"\)', source):
        assert '["'+key+'"]' in locale_src, (filename,key)

for locale in ('esES', 'esMX', 'enUS', 'enGB', 'deDE'):
    spanish = locale.startswith('es')
    L = LuaRuntime(unpack_returned_tuples=True)
    L.execute('table.unpack = unpack; load = loadstring; SP = {}')
    for f in ['wowmock.lua','stubs.lua']:
        L.execute((tests / f).read_text(encoding='utf8'))
    L.globals().client = locale
    L.execute('''
        function GetLocale() return client end
        HemsworkPlatesDB = {setupDone=true, dbVersion=9, width=120,
            language = client:sub(1,2) == "es" and "en" or "es"}
    ''')
    load = L.eval('function(src, f) assert(loadstring(src, "@" .. f))("HemsworkPlates", SP) end')
    for filename,source in sources.items():
        if filename == "Core/Locale.lua":
            source += """
SP.translations, SP.seen = EN, {}
local translate = SP.T
function SP.T(key)
    if key then SP.seen[key] = true end
    return translate(key)
end
"""
        load(source,filename)
    g = L.globals()
    sp = g.SP
    g.Fire('ADDON_LOADED', 'HemsworkPlates')
    g.Fire('PLAYER_ENTERING_WORLD')
    sp.OpenConfig()
    sp.ShowWizard()
    g.HemsworkPlatesWizard.Go(2)
    sp.ShowProfiles()
    assert sp.cfg.language is None
    assert sp.T('Perfiles') == ('Perfiles' if spanish else 'Profiles')
    assert sp.T('Moderno WotLK Style') == ('Moderno WotLK Style' if spanish else 'Modern WotLK Style')
    assert len(sp.PRESETS) == 6
    for p in sp.PRESETS.values():
        assert p.name in sp.translations and p.desc in sp.translations
        sp.ApplyPreset(p.id)
        assert sp.cfg.language is None
        assert sp.cfg.shape in ('classic','modernThin')
        assert sp.T('Placa') == ('Placa' if spanish else 'Plate')
    translated = set(sp.translations.values())
    missing = [k for k in sp.seen if k not in sp.translations and k not in translated]
    assert not missing, (locale, missing)
    assert not [msg for msg in g.LOG.values() if 'error' in msg.lower()]
    print(locale, sp.T('Perfiles'), sp.T('Forma de las barras'))
