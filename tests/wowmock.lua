-- Cliente WoW 3.3.5 simulado (lo justo para cargar el addon entero y moverlo)
unpack = table.unpack; loadstring = load; table.getn = function(t) return #t end
NOW = 100
ZONE = "arena"
LOG = {}            -- mensajes del chat
UNKNOWN = {}        -- metodos que el addon pidio y el mock no tiene
ALL = {}            -- todos los frames creados
STATS = {}          -- contadores de llamadas por objeto
UNITS = {}          -- token -> datos de unidad

local Obj = {}
local function new(kind, parent, name)
	local o = setmetatable({ _kind = kind, _parent = parent, _name = name, _shown = true, _alpha = 1, _scale = 1,
		_w = 0, _h = 0, _level = parent and parent._level and parent._level + 1 or 0, _kids = {}, _regions = {},
		_scripts = {}, _hooks = {}, _events = {}, _n = {} }, Obj)
	if parent and kind ~= "Texture" and kind ~= "FontString" then table.insert(parent._kids, o) end
	if parent and (kind == "Texture" or kind == "FontString") then table.insert(parent._regions, o) end
	if name then _G[name] = o end
	if kind ~= "Texture" and kind ~= "FontString" then table.insert(ALL, o) end
	return o
end
NewObj = new
local function count(o, k) o._n[k] = (o._n[k] or 0) + 1 end

Obj.__index = function(o, k)
	local m = rawget(Obj, k)
	if m then return m end
	if type(k) == "string" and k:match("^%u") then
		UNKNOWN[k] = true
		return function() end
	end
end
function Obj:GetObjectType() return self._kind end
function Obj:GetName() return self._name end
function Obj:IsObjectType(t) return self._kind == t end
function Obj:CreateTexture(name, layer) return new("Texture", self, name) end
function Obj:CreateFontString(name, layer) local f = new("FontString", self, name); f._text = nil; return f end
function Obj:SetFrameLevel(l) self._level = l end
function Obj:GetFrameLevel() return self._level end
function Obj:SetPoint(...) count(self, "SetPoint"); self._pts = self._pts or {}; table.insert(self._pts, { ... }) end
function Obj:ClearAllPoints() self._pts = {} end
function Obj:SetAllPoints(t) self._pts = { { "ALL", t } } end
function Obj:GetPoint(i) local p = self._pts and self._pts[i or 1]; if p then return unpack(p) end end
function Obj:SetWidth(w) self._w = w end
function Obj:SetHeight(h) self._h = h end
function Obj:SetSize(w, h) self._w, self._h = w, h end
function Obj:GetWidth() return self._w end
function Obj:GetHeight() return self._h end
function Obj:Show()
	local was = self._shown
	self._shown = true
	if not was then
		if self._scripts.OnShow then self._scripts.OnShow(self) end
		for _, f in ipairs(self._hooks.OnShow or {}) do f(self) end
	end
end
function Obj:Hide()
	local was = self._shown
	self._shown = false
	if was then
		if self._scripts.OnHide then self._scripts.OnHide(self) end
		for _, f in ipairs(self._hooks.OnHide or {}) do f(self) end
	end
end
function Obj:IsShown() return self._shown end
function Obj:IsVisible()
	local o = self
	while o do if not o._shown then return false end o = o._parent end
	return true
end
function Obj:SetAlpha(a) self._alpha = a end
function Obj:GetAlpha() return self._alpha end
function Obj:SetScale(s) self._scale = s end
function Obj:GetScale() return self._scale end
function Obj:GetEffectiveScale() return self._scale * (self._parent and self._parent.GetEffectiveScale and self._parent:GetEffectiveScale() or 1) end
function Obj:GetCenter() return self._cx or 500, self._cy or 400 end
function Obj:GetLeft() return (self._cx or 500) - self._w / 2 end
function Obj:GetRight() return (self._cx or 500) + self._w / 2 end
function Obj:GetBottom() return (self._cy or 400) - self._h / 2 end
function Obj:GetTop() return self._top or ((self._cy or 400) + self._h / 2) end
function Obj:GetChildren() return unpack(self._kids) end
function Obj:GetNumChildren() return #self._kids end
function Obj:GetRegions() return unpack(self._regions) end
function Obj:GetNumRegions() return #self._regions end
function Obj:SetParent(p) self._parent = p end
function Obj:GetParent() return self._parent end
function Obj:IsProtected() return false end
function Obj:SetScript(k, f) self._scripts[k] = f end
function Obj:GetScript(k) return self._scripts[k] end
function Obj:HookScript(k, f) self._hooks[k] = self._hooks[k] or {}; table.insert(self._hooks[k], f) end
function Obj:RegisterEvent(e) self._events[e] = true end
function Obj:UnregisterEvent(e) self._events[e] = nil end
function Obj:UnregisterAllEvents() self._events = {} end
function Obj:SetTexture(t, ...) count(self, "SetTexture"); self._tex = t end
function Obj:GetTexture() return self._tex end
function Obj:SetVertexColor(r, g, b, a) self._color = { r, g, b, a } end
function Obj:GetVertexColor() local c = self._color or { 1, 1, 1, 1 }; return unpack(c) end
function Obj:SetFont(f, s, fl) self._font = { f, s, fl }; return true end
function Obj:GetFont() if self._font then return unpack(self._font) end return "Fonts\\FRIZQT__.TTF", 12, "" end
function Obj:SetText(t) count(self, "SetText"); self._text = t end
function Obj:SetFormattedText(f, ...) self:SetText(string.format(f, ...)) end
function Obj:GetText() return self._text end
function Obj:GetStringWidth() return self._text and #tostring(self._text) * 6 or 0 end
function Obj:GetStringHeight() return 12 end
function Obj:SetTextColor(...) self._tcolor = { ... } end
function Obj:GetStatusBarColor() return unpack(self._barColor or { 1, 0, 0 }) end
function Obj:SetStatusBarColor(r, g, b) self._barColor = { r, g, b } end
function Obj:GetMinMaxValues() return self._min or 0, self._max or 100 end
function Obj:SetMinMaxValues(a, b) self._min, self._max = a, b end
function Obj:GetValue() return self._value or 100 end
function Obj:SetValue(v) self._value = v end
function Obj:GetStatusBarTexture() return self._sbt or new("Texture", self) end
function Obj:EnableMouse() end
function Obj:SetBackdrop() end
function Obj:GetText_() return self._text end

-- ============ API global ============
UIParent = new("Frame", nil, "UIParent")
UIParent._w, UIParent._h = 1024, 768
WorldFrame = new("Frame", nil, "WorldFrame")
WorldFrame._w, WorldFrame._h, WorldFrame._top = 1024, 768, 768
DEFAULT_CHAT_FRAME = { AddMessage = function(_, m) table.insert(LOG, tostring(m)) end }
function print(...) local t = {} for i = 1, select("#", ...) do t[i] = tostring(select(i, ...)) end table.insert(LOG, table.concat(t, " ")) end
function CreateFrame(kind, name, parent, template)
	local f = new(kind or "Frame", parent or UIParent, name)
	if kind == "StatusBar" or kind == "Slider" then f._value = 0 end
	if kind == "EditBox" or kind == "Button" or kind == "CheckButton" or kind == "ScrollFrame" or kind == "Slider" then
		-- piezas de las plantillas que el panel de opciones usa por nombre
		if name then
			for _, s in ipairs({ "Text", "Low", "High", "Left", "Right", "Middle", "ScrollBar", "ScrollBarScrollUpButton", "ScrollBarScrollDownButton", "ScrollBarThumbTexture" }) do
				_G[name .. s] = new(s == "Text" and "FontString" or "Frame", f, nil)
			end
		end
	end
	return f
end
function GetTime() return NOW end
function debugprofilestop() return NOW * 1000 end
function GetLocale() return "esES" end
local cvars = { ShowClassColorInNameplate = "1" }
function GetCVar(k) return cvars[k] end
function SetCVar(k, v) cvars[k] = tostring(v) end
function GetCVarBool(k) return cvars[k] == "1" end
function IsInInstance() return true, ZONE end
function GetNumPartyMembers() return 1 end
function GetNumRaidMembers() return 0 end
function IsInGuild() return false end
function IsPartyLeader() return true end
function GetRealZoneText() return "Arena" end
function GetAddOnMetadata(a, k) return k == "Version" and "1.2.2" or nil end
function SendAddonMessage() end
function RegisterAddonMessagePrefix() end
function InCombatLockdown() return false end
function GetScreenWidth() return 1024 end
function GetScreenHeight() return 768 end
function GetQuestDifficultyColor(l) return { r = 1, g = 1, b = 0 } end
function hooksecurefunc(a, b, c)
	if type(a) == "table" then local old = a[b]; a[b] = function(...) local r = { old(...) }; c(...); return unpack(r) end
	else local old = _G[a]; _G[a] = function(...) local r = { old and old(...) }; b(...); return unpack(r) end end
end
function CastingBarFrame_OnEvent() end
TargetFrameSpellBar = CreateFrame("StatusBar", "TargetFrameSpellBar", UIParent)
FocusFrameSpellBar = CreateFrame("StatusBar", "FocusFrameSpellBar", UIParent)
TargetFrameSpellBarText = new("FontString", TargetFrameSpellBar)
FocusFrameSpellBarText = new("FontString", FocusFrameSpellBar)
INTERRUPTED = "Interrupted"
SlashCmdList = {}
UISpecialFrames = {}
GameTooltip = new("Frame", UIParent, "GameTooltip")
GameFontNormal = {}
StaticPopupDialogs = {}
function StaticPopup_Show() end
function PlaySound() end
function wipe(t) for k in pairs(t) do t[k] = nil end return t end
strlower, strupper, strfind, strsub, strmatch, strlen = string.lower, string.upper, string.find, string.sub, string.match, string.len
strtrim = function(s) return (s:gsub("^%s+", ""):gsub("%s+$", "")) end
format, tinsert, tremove, sort = string.format, table.insert, table.remove, table.sort
floor, ceil, abs, min, _max = math.floor, math.ceil, math.abs, math._min, math._max
function FauxScrollFrame_Update() end
function FauxScrollFrame_GetOffset() return 0 end
function FauxScrollFrame_OnVerticalScroll() end
RAID_CLASS_COLORS = {
	ROGUE = { r = 1, g = 0.96, b = 0.41 }, PRIEST = { r = 1, g = 1, b = 1 }, MAGE = { r = 0.41, g = 0.8, b = 0.94 },
	WARRIOR = { r = 0.78, g = 0.61, b = 0.43 }, PALADIN = { r = 0.96, g = 0.55, b = 0.73 }, DRUID = { r = 1, g = 0.49, b = 0.04 },
	HUNTER = { r = 0.67, g = 0.83, b = 0.45 }, SHAMAN = { r = 0, g = 0.44, b = 0.87 }, WARLOCK = { r = 0.58, g = 0.51, b = 0.79 },
	DEATHKNIGHT = { r = 0.77, g = 0.12, b = 0.23 },
}
CLASS_ICON_TCOORDS = {}
for c in pairs(RAID_CLASS_COLORS) do CLASS_ICON_TCOORDS[c] = { 0, 0.25, 0, 0.25 } end
local SPELLS = { [33891] = "Tree of Life", [18562] = "Swiftmend", [8177] = "Grounding Totem", [118] = "Polymorph", [20473] = "Holy Shock", [47540] = "Penance", [118] = "Polymorph", [1766] = "Kick", [2139] = "Counterspell" }
function GetSpellInfo(id)
	if type(id) == "string" then return id, nil, "Interface\\Icons\\" .. id end
	return SPELLS[id] or ("Spell" .. tostring(id)), nil, "Interface\\Icons\\Spell" .. tostring(id)
end

-- unidades
local function U(t) return UNITS[t] end
function UnitExists(t) return U(t) ~= nil end
function UnitName(t) local u = U(t); return u and u.name end
function UnitGUID(t) local u = U(t); return u and u.guid end
function UnitIsPlayer(t) local u = U(t); return u and u.player end
function UnitIsFriend(_, t) local u = U(t); return u and u.friend end
function UnitIsEnemy(_, t) local u = U(t); return u and not u.friend end
function UnitInParty(t) return type(t) == "string" and t:match("^party%d") ~= nil end
function UnitInRaid() end
function UnitIsUnit(a, b) return U(a) ~= nil and U(a) == U(b) end
function UnitClass(t) local u = U(t); if u then return u.class, u.class end end
function UnitHealth(t) local u = U(t); return u and u.hp or 0 end
function UnitHealthMax(t) local u = U(t); return u and 100 or 0 end
function UnitLevel(t) local u = U(t); return u and u.level or 80 end
function UnitReaction(_, t) local u = U(t); return u and (u.friend and 5 or 2) end
function UnitIsTapped() return false end
function UnitIsTappedByPlayer() return false end
function UnitCastingInfo(t) local u = U(t); if u and u.cast then local c = u.cast; return c.name, nil, nil, c.icon, c.st, c.et, nil, nil, c.ni end end
function UnitChannelInfo() end
function UnitBuff(t, i)
  local u = U(t); local b = u and u.buffs and u.buffs[i]
  if b then return b.name, nil, b.icon, 0, b.type, 10, NOW + 10 end
end
function UnitDebuff() end
function UnitAura() end
function GetRaidTargetIndex() end
function UnitAffectingCombat(t) local u = U(t); return u and u.combat or false end
function UnitIsDeadOrGhost() return false end
function UnitPowerType() return 0 end

-- placas nativas
function MakePlate(name, r, g, b)
	local p = new("Frame", WorldFrame, nil)
	p._w, p._h = 156, 39
	local flash = p:CreateTexture(); flash._tex = "Interface\\TargetingFrame\\UI-TargetingFrame-Flash"
	local border = p:CreateTexture(); border._tex = "Interface\\Tooltips\\Nameplate-Border"
	local hl = p:CreateTexture(); hl._tex = "Interface\\Tooltips\\Nameplate-Glow"
	local nm = p:CreateFontString(); nm._text = name
	local lv = p:CreateFontString(); lv._text = "80"
	local boss = p:CreateTexture(); boss._tex = "Interface\\TargetingFrame\\UI-TargetingFrame-Skull"; boss._shown = false
	local raid = p:CreateTexture(); raid._tex = "Interface\\TargetingFrame\\UI-RaidTargetingIcons"; raid._shown = false
	local hb = new("StatusBar", p); hb._barColor = { r, g, b }; hb._value = 100; hb._min, hb._max = 0, 100
	local cbar = new("StatusBar", p); cbar._shown = false
	p._alpha = 0.7
	return p, hb
end

-- eventos y frames
function Fire(event, ...)
	for _, f in ipairs(ALL) do
		if f._events[event] and f._scripts.OnEvent then f._scripts.OnEvent(f, event, ...) end
	end
end
function Frame(dt)
	NOW = NOW + dt
	for _, f in ipairs(ALL) do
		local s = f._scripts.OnUpdate
		if s and f:IsVisible() then s(f, dt) end
	end
end

MAX_PLAYER_LEVEL = 80
function CheckInteractDistance(t, i) local u = U(t); return u and not u.far end
