# Deteccion de sanadores y cruz verde con ajustes de rivales / grupo (codigo real del addon)
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'
_ROOT = _os.path.dirname(_HERE.rstrip('/')) + '/'  # carpeta del addon
import re
from lupa import LuaRuntime
B = _ROOT
src = open(B + 'Core/HemsworkPlates.lua', encoding='utf-8').read()
assert 'PET_OWNER' not in src and 'petStyle = true' not in src, 'quedan restos de mascotas'
chunk = src[src.index('-- healers: en 3.3.5'):src.index('function UpdatePlate(plate)')]
cl = re.search(r'function SP\.OnCombatLog\(.*?\n(\tif HEALER_EVENTS\[sub\] then.*?\n\tend\n)', src, re.S).group(1)

L = LuaRuntime(unpack_returned_tuples=True)
L.execute('''
SP = {}
SPELLS = { [20473] = "Holy Shock", [18562] = "Swiftmend" }
function GetSpellInfo(id) return SPELLS[id] end
cfg = { healerEnemy = true, healerEnemySize = 18, healerEnemyX = 0, healerEnemyY = 0,
        healerParty = true, healerPartySize = 14, healerPartyX = 5, healerPartyY = -3 }
function SnapSize(v) return v end
function Snap(v) return v end
GUIDS = { arena1 = "G1", arena2 = "G2", party1 = "P1", arena3 = "G3", arena4 = "G4" }
function UnitGUID(u) return GUIDS[u] end
function UnitName(u) return u end
CLASSES = { arena1 = "PALADIN", party1 = "DRUID", arena3 = "DRUID", arena4 = "WARRIOR", arena2 = "ROGUE" }
function UnitClass(u) return CLASSES[u], CLASSES[u] end
guidPlate, plateByName, dirty = {}, {}, {}
HOOKS = {}
function hooksecurefunc(t, m, f) HOOKS[m] = f end
GLOC = { Holy = "Sagrado", Discipline = "Disciplina", Restoration = "Restauracion", Arms = "Armas" }
LibStub = setmetatable({}, { __call = function() return { GetLocale = function() return GLOC end } end })
Gladius = { DetectSpec = function() end }
local function Tex()
  local t = { shown = false, pts = {} }
  function t:Hide() self.shown = false end
  function t:Show() self.shown = true end
  function t:ClearAllPoints() self.pts = {} end
  function t:SetPoint(...) self.pts[#self.pts + 1] = { ... } end
  function t:SetWidth(w) self.w = w end
  function t:SetHeight(h) self.h = h end
  function t:IsShown() return self.shown end
  return t
end
function NewSp()
  local name = Tex(); name.shown = true; function name:GetStringWidth() return 40 end
  return { mode = "normal", px = 1, heal = Tex(), name = name, clsSpace = 22 }
end
''')
L.execute(chunk + '''
function OnCL(_, sub, srcGUID, srcName, _, dstGUID, _, _, spellId, spellName)
''' + cl + '''
end
X = { healers = healers, UpdateHealerIcon = UpdateHealerIcon, HookGladius = HookGladius }
''')
X, g = L.globals().X, L.globals()

g.OnCL(0, 'SPELL_DAMAGE', 'G1', 'a', 0, 'X', 'x', 0, 20473, 'Holy Shock')
assert X.healers['G1'] is None, 'un golpe no cuenta'
g.OnCL(0, 'SPELL_HEAL', 'G1', 'a', 0, 'X', 'x', 0, 20473, 'Holy Shock')
g.OnCL(0, 'SPELL_CAST_SUCCESS', 'P1', 'b', 0, 'X', 'x', 0, 18562, 'Swiftmend')
assert X.healers['G1'] and X.healers['P1']

sp = L.eval('NewSp()')
X.UpdateHealerIcon(sp, 'arena1', True, 'normal', False)
pt = sp.heal.pts[1]
print('rival healer: visible=%s tam=%s x=%s y=%s' % (sp.heal.shown, sp.heal.w, pt[4], pt[5]))
assert sp.heal.shown and sp.heal.w == 18 and pt[4] == -23 and pt[5] == 0
X.UpdateHealerIcon(sp, 'party1', True, 'barless', True)
pt = sp.heal.pts[1]
print('healer del grupo: visible=%s tam=%s x=%s y=%s' % (sp.heal.shown, sp.heal.w, pt[4], pt[5]))
assert sp.heal.shown and sp.heal.w == 14 and pt[4] == -18 and pt[5] == -3

g.cfg.healerParty = False
X.UpdateHealerIcon(sp, 'party1', True, 'barless', True)
assert not sp.heal.shown, 'grupo desactivado'
X.UpdateHealerIcon(sp, 'arena1', True, 'normal', False)
assert sp.heal.shown, 'rivales siguen activos'
g.cfg.healerEnemy = False
X.UpdateHealerIcon(sp, 'arena1', True, 'normal', False)
assert not sp.heal.shown, 'rivales desactivados'

X.HookGladius()
g.HOOKS['DetectSpec'](None, 'arena4', 'Armas')
g.HOOKS['DetectSpec'](None, 'arena3', 'Restauracion')
assert X.healers['G3'] and X.healers['G4'] is None
print('OK: sanadores correctos, sin restos de mascotas')
