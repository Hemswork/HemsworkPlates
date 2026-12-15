"""Moderno WotLK Style en el simulador con Lua 5.1."""
from pathlib import Path
from lupa.lua51 import LuaRuntime

tests = Path(__file__).resolve().parent
addon = tests.parent
lua = LuaRuntime(unpack_returned_tuples=True)
lua.execute("table.unpack = unpack; load = loadstring")
for path in ("wowmock.lua", "stubs.lua"):
    lua.execute((tests / path).read_text(encoding="utf-8"))
lua.execute("""
function UnitThreatSituation() end
HemsworkPlatesDB = {
    shape = "modern", modernCorners = "mage", modernOldMargin = true,
    castStyle = "hybrid", width = 121, height = 12, dbVersion = 9,
    language = "es", setupDone = true, levelY = -1,
    castSuccess = true, castSuccessHold = 0.75, castSuccessColor = {0,1,0},
}
""")
load = lua.eval('function(src, name) assert(loadstring(src, "@" .. name))("HemsworkPlates", SP) end')
lua.execute("SP = {}")
for line in (addon / "HemsworkPlates.toc").read_text(encoding="utf-8").splitlines():
    if line.endswith(".lua"):
        load((addon / line.replace("\\", "/")).read_text(encoding="utf-8"), line)

lua.execute("""
Fire("ADDON_LOADED", "HemsworkPlates")
Fire("PLAYER_ENTERING_WORLD")
local c = SP.cfg
assert(c.shape == "modernThin" and c.castStyle == "hybrid" and c.levelY == -1)
assert(HemsworkPlatesBackup.data.modernCorners == "mage")
assert(not c.castSuccess and not c.castSuccessHold and not c.castSuccessColor)
SP.OpenConfig()
local preset
for _, p in ipairs(SP.PRESETS) do if p.id == "modernThin" then preset = p end end
assert(preset and SP.PresetConfig(preset).shape == "modernThin")
c.customSpells[999] = {pri = 17}
SP.ApplyPreset(preset.id)
assert(c.customSpells[999].pri == 17 and c.customSpells[12051].pri == 50)
assert(c.width == 121 and c.height == 12 and c.scale == 0.85 and c.castHeight == 13)
assert(c.castX == 17 and c.castWidth == -22 and c.castY == 4 and c.castIconX == 8)
assert(c.castStyle == "hybrid" and c.shape == "modernThin" and c.castSparkHybrid)
assert(SP.DecodeProfile(SP.ExportProfile()).shape == c.shape)
assert(SP.T("WotLK Classic fino") == "WotLK Classic fino")

UNITS.arena1 = { name = "Picaro", guid = "G1", player = true, class = "ROGUE", hp = 100 }
UNITS.party1 = { name = "Aliado", guid = "G2", player = true, class = "MAGE", hp = 90, friend = true }
local p = MakePlate("Picaro", 1, 0.96, 0.41)
local ally = MakePlate("Aliado", 0, 0, 1)
p._cx, ally._cx = 200, 600
local function frames(n) for i=1,n do Frame(0.02) end end
frames(30)
local sp = p.sp
local cb = sp.cast
assert(sp._h == 12 and math.abs(sp._scale - 0.85 * 0.95) < 1e-6)
assert(sp.border._shown and sp.border._tex:find("WotLKThin.tga",1,true))
assert(not sp.outline.f._shown and not sp.lvbg._shown and sp.shf._shown)
assert(sp.ehl._shown and not ally.sp.ehl._shown)
assert(math.abs(sp.border._color[1] - 39/255) < 1e-6)
assert(math.abs(cb.border._color[1] - 251/255) < 1e-6)
assert(cb.border._tex:find("RefinedCast.tga",1,true))
local left, right = cb.border.leftCap, cb.shield.rightCap
local function cast(ni)
    UNITS.arena1.cast = { name="Polymorph", icon="poly", st=NOW*1000, et=(NOW+1.5)*1000, ni=ni }
    Fire("UNIT_SPELLCAST_START","arena1","Polymorph")
    frames(6)
end
cast(false)
assert(cb._shown and cb.spark._shown and left._shown and not right._shown)
local function kick(name)
    Fire("COMBAT_LOG_EVENT_UNFILTERED", NOW, "SPELL_INTERRUPT", "G9", "Guerrero", 0,
        "G1", "Picaro", 0, 1766, "Kick", 1, 118, name or "Polymorph", 64)
end
local function stop(event)
    UNITS.arena1.cast = nil
    Fire(event, "arena1", "Polymorph")
    frames(1)
    assert(not cb._shown and not sp.intUntil)
end

-- El perfil viejo dejaba la barra verde al terminar.
stop("UNIT_SPELLCAST_SUCCEEDED")
for _, event in ipairs({"UNIT_SPELLCAST_STOP", "UNIT_SPELLCAST_FAILED", "UNIT_SPELLCAST_INTERRUPTED"}) do
    cast(false)
    stop(event)
end
cast(true)
assert(cb.shield._shown and not left._shown and right._shown)
stop("UNIT_SPELLCAST_STOP")
cast(false)
UNITS.arena1.cast.et = NOW * 1000
frames(1)
assert(not cb._shown)
UNITS.arena1.cast = nil

-- El corte puede llegar antes o después de que desaparezca la barra.
cast(false)
stop("UNIT_SPELLCAST_INTERRUPTED")
kick("Frostbolt")
assert(not cb._shown)
kick()
frames(1)
assert(cb._shown and left._shown and not right._shown and sp.castNI == "int")
assert(cb.text._text == "Interrupted: Guerrero")
cast(false)
assert(not sp.intUntil and cb.text._text == "Polymorph")
kick()
frames(1)
assert(sp.intUntil and cb._shown)
UNITS.arena1.cast = nil
Fire("UNIT_SPELLCAST_STOP","arena1")
frames(1)
assert(cb._shown and sp.castNI == "int")
frames(55)
assert(not cb._shown)
cast(false)
stop("UNIT_SPELLCAST_INTERRUPTED")
frames(20)
kick()
assert(not cb._shown)

-- Una canalización tampoco deja la barra pegada al soltarla.
local channel = true
function UnitChannelInfo(unit)
    if channel and unit == "arena1" then
        return "Penance", nil, nil, "pen", NOW*1000, (NOW+1)*1000
    end
end
Fire("UNIT_SPELLCAST_CHANNEL_START","arena1")
frames(5)
assert(cb._shown and sp.castChannel)
channel = false
stop("UNIT_SPELLCAST_CHANNEL_STOP")

c.shape, c.castStyle = "modern", "classic"
SP.Refresh()
frames(5)
assert(not left._shown and not right._shown and not sp.ehl._shown)
assert(sp.outline.caps[1]._shown and not sp.border._shown)
assert(SP.DecodeProfile(SP.ExportProfile()).shape == "modern")
SP.ApplyPreset("modernThin")
frames(5)
assert(cb.border.leftCap == left and left._shown and not right._shown)
SP.ApplyPreset("hemswork")
frames(4)
assert(c.shape == "old" and not left._shown and not right._shown)
local function choose(label, option, count)
    for _, b in ipairs(ALL) do
        local row = b._parent
        if row and row.label and row.label._text == label and b._scripts.OnClick then
            b._scripts.OnClick(b)
            local list = HemsworkPlatesList
            assert(#list.opts == count)
            for _, entry in ipairs(list.rows) do
                if entry._shown and entry.text._text == option then
                    entry._scripts.OnClick(entry)
                    return
                end
            end
        end
    end
    error("Opcion ausente: " .. option)
end
choose("Forma de las barras", "Moderno WotLK Style", 4)
assert(c.shape == "modernThin" and c.castStyle == "hybrid")
choose("Estilo del castbar", "Clasico WotLK", 2)
assert(not left._shown and c.castStyle == "classic")
choose("Estilo del castbar", "WotLK Classic (borde Refined)", 2)
assert(left._shown and c.castStyle == "hybrid")
-- Si tenés al mismo jugador en target y focus, las dos barras van juntas.
UNITS.target, UNITS.focus = UNITS.arena1, UNITS.arena1
local function both(event)
    CastingBarFrame_OnEvent(TargetFrameSpellBar, event, "target")
    CastingBarFrame_OnEvent(FocusFrameSpellBar, event, "focus")
end
for _, event in ipairs({"UNIT_SPELLCAST_STOP", "UNIT_SPELLCAST_INTERRUPTED"}) do
    cast(false)
    TargetFrameSpellBar:Show()
    FocusFrameSpellBar:Show()
    both("UNIT_SPELLCAST_START")
    UNITS.arena1.cast = nil
    both(event)
    assert(not TargetFrameSpellBar._shown and not FocusFrameSpellBar._shown)
end
kick()
assert(TargetFrameSpellBar._shown and FocusFrameSpellBar._shown)
assert(TargetFrameSpellBarText._text == "Interrupted: Guerrero")
assert(FocusFrameSpellBarText._text == "Interrupted: Guerrero")
cast(false)
both("UNIT_SPELLCAST_START")
kick()
UNITS.arena1.cast = nil
both("UNIT_SPELLCAST_INTERRUPTED")
assert(TargetFrameSpellBar._shown and FocusFrameSpellBar._shown)
for _, m in ipairs(LOG) do assert(not m:lower():find("error"),m) end
""")
print("OK: perfil, migracion, marcos, casts y cambio de estilo en Lua 5.1")
