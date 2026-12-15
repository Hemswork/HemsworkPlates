--------------------------------------------------------------------
-- HemsworkPlates - extras
-- Cosas opcionales que van encima de la placa: casts importantes, a quien
-- apunta cada rival, marcas de target y focus, buffs para purgar, aviso de
-- ejecucion, fuera de combate y placas atenuadas por distancia o por lista.
-- Todo viene apagado; cada uno enciende lo que quiera en /hms.
-- Las ideas salen de BetterBlizzPlates, el codigo es nuestro.
--------------------------------------------------------------------
local addonName, SP = ...
local function T(s) return SP.T and SP.T(s) or s end

local ARROW = "Interface\\AddOns\\" .. addonName .. "\\Media\\arrow.tga"
local FLAT = "Interface\\Buttons\\WHITE8X8"

------------------------- CASTS IMPORTANTES -------------------------
-- la lista por defecto va por ID para que salga en el idioma del cliente:
-- CC, curas gordas y los casts que mas duelen
local EMPH_IDS = {
	118, 5782, 33786, 6358, 5484, 605, 339, 2637, 710, 1513, 10326, 9484, -- CC
	635, 19750, 2060, 2061, 331, 8004, 1064, 8936, 5185, 50464, 47540,     -- curas
	50796, 11366, 8129,                                                    -- Chaos Bolt, Pyroblast, Mana Burn
}

function SP.DefaultEmphList()
	local out = {}
	for _, id in ipairs(EMPH_IDS) do
		local n = GetSpellInfo(id)
		if n then out[#out + 1] = n end
	end
	return table.concat(out, ", ")
end

-- la lista se vuelve a montar solo si el texto cambia
local emphSet, emphSrc
local function EmphSet(cfg)
	local src = cfg.castEmphList or ""
	if emphSet and emphSrc == src then return emphSet end
	emphSrc, emphSet = src, {}
	if strtrim(src) == "" then src = SP.DefaultEmphList() end
	for raw in string.gmatch(src, "[^,]+") do
		local part = strtrim(raw)
		local id = tonumber(part)
		local n = id and GetSpellInfo(id) or part
		if n and n ~= "" then emphSet[n] = true end
	end
	return emphSet
end

-------------------------- PNJs DE LA LISTA --------------------------
local npcSet, npcSrc
function SP.NpcListed(name)
	local src = SP.cfg.npcFilterList or ""
	if npcSrc ~= src then
		npcSrc, npcSet = src, {}
		-- Algunos reinos dejan los nombres en inglés aunque el cliente esté en español.
		if src == SP.npcNames then src = src .. ", " .. SP.otherNpcNames end
		for raw in string.gmatch(src, "[^,]+") do
			local part = strtrim(raw)
			if part ~= "" then npcSet[strlower(part)] = true end
		end
	end
	return name and npcSet[strlower(name)]
end

------------------------------ PIEZAS ------------------------------
function SP.ExtrasBuild(sp)
	local x = {}
	sp.x = x
	x.mark = sp.top:CreateTexture(nil, "OVERLAY")
	x.mark:SetTexture(ARROW)
	x.mark:Hide()
	x.tt = sp.top:CreateFontString(nil, "OVERLAY")
	x.tt:SetFont("Fonts\\FRIZQT__.TTF", 9, "OUTLINE")
	x.tt:Hide()
	x.cmb = sp.top:CreateTexture(nil, "OVERLAY")
	x.cmb:SetTexture("Interface\\Icons\\Ability_Sap")
	x.cmb:SetTexCoord(0.08, 0.92, 0.08, 0.92)
	x.cmb:Hide()
	-- brillo detras del castbar cuando el hechizo es de los importantes
	x.glow = sp.cast:CreateTexture(nil, "BACKGROUND")
	x.glow:SetTexture(FLAT)
	x.glow:Hide()
	x.purge = {}
end

-- iconos de buffs para purgar (se crean segun hagan falta)
local function PurgeIcon(sp, i)
	local x = sp.x
	local p = x.purge[i]
	if p then return p end
	p = {}
	p.edge = sp.top:CreateTexture(nil, "ARTWORK")
	p.edge:SetTexture(0.3, 0.65, 1, 1)
	p.icon = sp.top:CreateTexture(nil, "OVERLAY")
	p.icon:SetTexCoord(0.08, 0.92, 0.08, 0.92)
	x.purge[i] = p
	SP.LayoutPurge(sp, i)
	return p
end

function SP.LayoutPurge(sp, i)
	local p = sp.x.purge[i]
	local cfg = SP.cfg
	local s = cfg.purgeSize or 16
	p.icon:SetWidth(s)
	p.icon:SetHeight(s)
	p.icon:ClearAllPoints()
	-- encima de la barra, desde la izquierda (la flecha del target va en el centro)
	p.icon:SetPoint("BOTTOMLEFT", sp, "TOPLEFT", (i - 1) * (s + 3) + 1, cfg.fontSize + 6)
	p.edge:ClearAllPoints()
	p.edge:SetPoint("TOPLEFT", p.icon, "TOPLEFT", -1, 1)
	p.edge:SetPoint("BOTTOMRIGHT", p.icon, "BOTTOMRIGHT", 1, -1)
	p.icon:Hide()
	p.edge:Hide()
end

function SP.ExtrasLayout(sp, px, fs)
	local x, cfg = sp.x, SP.cfg
	if not x then return end
	local s = cfg.markSize or 18
	x.mark:SetWidth(s)
	x.mark:SetHeight(s)
	x.mark:ClearAllPoints()
	x.mark:SetPoint("BOTTOM", sp.name, "TOP", 0, 1)
	x.mark:Hide()
	x.markKind = nil

	x.tt:SetFont(cfg.font, cfg.targetTextSize or 9, "OUTLINE")
	x.tt:ClearAllPoints()
	x.tt:SetPoint("TOP", sp.cast, "BOTTOM", 0, -3)
	x.tt:Hide()
	x.ttText = nil

	x.cmb:SetWidth(fs + 2)
	x.cmb:SetHeight(fs + 2)
	x.cmb:ClearAllPoints()
	x.cmb:SetPoint("BOTTOMRIGHT", sp, "TOPRIGHT", 0, 2)
	x.cmb:Hide()

	x.glow:ClearAllPoints()
	x.glow:SetPoint("TOPLEFT", sp.cast, "TOPLEFT", -3, 3)
	x.glow:SetPoint("BOTTOMRIGHT", sp.cast, "BOTTOMRIGHT", 3, -3)
	x.glow:Hide()
	local cb = sp.cast
	cb.emph = nil
	cb.iconBase = cb.icon:GetWidth()

	for i in ipairs(x.purge) do SP.LayoutPurge(sp, i) end
end

function SP.ExtrasHide(sp)
	local x = sp.x
	if not x then return end
	x.mark:Hide()
	x.tt:Hide()
	x.cmb:Hide()
	for _, p in ipairs(x.purge) do p.icon:Hide(); p.edge:Hide() end
	sp.xUnit = nil
end

----------------------------- POR PLACA -----------------------------
-- el target de cada unidad, sin montar el texto en cada vuelta
local targetOf = setmetatable({}, { __index = function(t, u) local v = u .. "target"; t[u] = v; return v end })

local function TargetText(sp)
	local x, cfg, unit = sp.x, SP.cfg, sp.xUnit
	local text
	if cfg.targetText and unit and sp.xIsPlayer and not sp.xFriendly then
		local tu = targetOf[unit]
		if UnitExists(tu) then
			if UnitIsUnit(tu, "player") then
				text = "|cffff4040" .. T("A ti") .. "|r"
			else
				local _, class = UnitClass(tu)
				local c = UnitIsPlayer(tu) and class and RAID_CLASS_COLORS and RAID_CLASS_COLORS[class]
				local hex = c and string.format("|cff%02x%02x%02x", math.floor(c.r * 255), math.floor(c.g * 255), math.floor(c.b * 255)) or "|cffcccccc"
				text = hex .. (UnitName(tu) or "?") .. "|r"
			end
		end
	end
	if text ~= x.ttText then
		x.ttText = text
		if text then x.tt:SetText(text); x.tt:Show() else x.tt:Hide() end
	end
end

-- lo que cambia sin avisar (a quien apunta, combate, distancia): lo repasa el reloj
local function Watch(sp)
	local x, cfg, unit = sp.x, SP.cfg, sp.xUnit
	TargetText(sp)
	if cfg.combatIcon and unit and sp.xIsPlayer and not sp.xFriendly and not UnitAffectingCombat(unit) then
		x.cmb:Show()
	else
		x.cmb:Hide()
	end
	local a = 1
	if sp.xFaded then a = cfg.npcFadeAlpha or 0.3 end
	if sp.cloneFaded then a = math.min(a, tonumber(cfg.cloneAlpha) or 0.4) end
	-- ~28 m: es la distancia mas larga que 3.3.5 deja mirar para cualquier unidad
	if cfg.rangeFade and unit and not sp.isTarget and not CheckInteractDistance(unit, 4) then
		a = math.min(a, cfg.rangeAlpha or 0.4)
	end
	sp:SetAlpha(a)
end

local function UpdatePurge(sp, unit, friendly)
	local x, cfg = sp.x, SP.cfg
	local n = 0
	if cfg.purgeBuffs and unit and not friendly then
		local max = cfg.purgeMax or 3
		for i = 1, 40 do
			local name, _, icon, _, dtype = UnitBuff(unit, i)
			if not name then break end
			if dtype == "Magic" then
				n = n + 1
				local p = PurgeIcon(sp, n)
				p.icon:SetTexture(icon)
				p.icon:Show()
				p.edge:Show()
				if n >= max then break end
			end
		end
	end
	for i = n + 1, #x.purge do
		x.purge[i].icon:Hide()
		x.purge[i].edge:Hide()
	end
end

function SP.ExtrasUpdate(sp, unit, name, isTarget, isPlayer, friendly)
	local x, cfg = sp.x, SP.cfg
	if not x then return end
	sp.xUnit, sp.xIsPlayer, sp.xFriendly = unit, isPlayer, friendly
	sp.xFaded = cfg.npcFilter and cfg.npcFilterMode == "fade" and not isPlayer and SP.NpcListed(name) or nil

	-- flecha sobre tu target / tu focus
	local kind
	if isTarget and cfg.targetMark then
		kind = "t"
	elseif cfg.focusMark and UnitExists("focus")
		and ((unit and UnitIsUnit(unit, "focus")) or (not unit and UnitName("focus") == name)) then
		kind = "f"
	end
	if kind ~= x.markKind then
		x.markKind = kind
		if kind then
			local c = kind == "t" and cfg.targetMarkColor or cfg.focusMarkColor
			x.mark:SetVertexColor(c[1], c[2], c[3], 1)
			x.mark:Show()
		else
			x.mark:Hide()
		end
	end

	-- ejecucion: la barra cambia de color por debajo del %
	local pct = sp.hpPct
	if cfg.execute and not friendly and pct and pct > 0 and pct * 100 <= (cfg.executePct or 20) then
		local c = cfg.executeColor
		SP.ColorPill(sp.fillp, c[1], c[2], c[3], 1)
		sp.cr = nil -- que el nucleo vuelva a poner su color cuando salga
	end

	UpdatePurge(sp, unit, friendly)
	Watch(sp)
end

-- el cast: se llama cada frame mientras castea, solo cambia algo al empezar o acabar
function SP.ExtrasCast(sp, cb, spell)
	local x, cfg = sp.x, SP.cfg
	if not x then return end
	local emph = spell and cfg.castEmph and EmphSet(cfg)[spell] and spell
	if emph == cb.emph then return end
	cb.emph = emph
	if emph then
		local c = cfg.castEmphColor
		SP.ColorPill(cb.fillp, c[1], c[2], c[3], 1)
		x.glow:SetVertexColor(c[1], c[2], c[3], 0.7)
		x.glow:Show()
		if cfg.castEmphIcon and cb.iconBase then
			cb.icon:SetWidth(cb.iconBase * 1.5)
			cb.icon:SetHeight(cb.iconBase * 1.5)
		end
	else
		x.glow:Hide()
		if cb.iconBase then
			cb.icon:SetWidth(cb.iconBase)
			cb.icon:SetHeight(cb.iconBase)
		end
		sp.castNI = nil -- el siguiente cast vuelve a su color normal
	end
end

------------------------------ RELOJ ------------------------------
local clock = CreateFrame("Frame")
local acc = 0
clock:SetScript("OnUpdate", function(_, dt)
	acc = acc + dt
	if acc < 0.25 then return end
	acc = 0
	local cfg, active = SP.cfg, SP.active
	if not (cfg and active) or not (cfg.targetText or cfg.combatIcon or cfg.rangeFade) then return end
	for _, sp in pairs(active) do
		if sp.x and sp.mode == "normal" and sp.xUnit then Watch(sp) end
	end
end)
