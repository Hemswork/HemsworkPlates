-- El idioma lo pone el cliente. Los perfiles se pueden pasar entre idiomas.
local addonName, SP = ...

local EN = {
	-- Pestanas y botones
	["General"] = "General",
	["Texto"] = "Text",
	["Colores"] = "Colors",
	["Extras"] = "Extras",
	["Tótems"] = "Totems",
	["Perjuicios"] = "Debuffs",
	["Restablecer todo"] = "Reset all",
	["Perfiles"] = "Profiles",
	["Cambios en vivo"] = "Changes apply live",

	-- General
	["Ancho"] = "Width",
	["Alto de barra"] = "Bar height",
	["Alto de la barra"] = "Castbar height",
	["Ancho de la barra"] = "Castbar width",
	["Mover barra arriba o abajo"] = "Move castbar up/down",
	["Escala"] = "Scale",
	["Opacidad sin seleccionar"] = "Non-target opacity",
	["Ajustar opacidad sin seleccionar"] = "Override non-target opacity",
	["Sustituye la opacidad del juego en las placas que no son tu objetivo (solo cuando tienes un objetivo). Desactivado: se usa la del juego."] =
		"Replaces the game's opacity on plates that are not your target (only while you have a target). Off: the game's own opacity is used.",
	["De 0% (invisibles) a 99% (casi sin transparencia). Puedes escribir el valor exacto."] =
		"From 0% (invisible) to 99% (almost no transparency). You can type the exact value.",
	["Ancho del nombre"] = "Name width",
	["Hechizos"] = "Spells",
	["Hechizos de los perjuicios"] = "Debuff spells",
	["Marca los que quieres ver, cambia su categoría o prioridad, o añade los tuyos por ID. La categoría manda; dentro de ella gana la prioridad más alta."] = "Tick the ones you want to see, change their category or priority, or add your own by ID. Category comes first; within it the highest priority wins.",
	["Categoría"] = "Category",
	["Todas"] = "All",
	["Buscar"] = "Search",
	["Añadir ID"] = "Add ID",
	["Añadir"] = "Add",
	["añadido en"] = "added to",
	["ID de hechizo no válido"] = "Invalid spell ID",
	["Hechizo"] = "Spell",
	["Ver"] = "Show",
	["Prioridad"] = "Priority",
	["Quitar de la lista"] = "Remove from list",
	["Volver al valor original"] = "Back to the original value",
	["Pulsa para filtrar la lista por categoría."] = "Click to filter the list by category.",
	["Busca por nombre o por ID de hechizo."] = "Search by spell name or ID.",
	["Vuelve la lista de hechizos a la original: quita tus hechizos y deshace los cambios."] = "Returns the spell list to the original: removes your spells and undoes your changes.",
	["ID del hechizo (por ejemplo el de Wowhead). Se añade en la categoría elegida a la derecha."] = "Spell ID (for example from Wowhead). It is added to the category chosen on the right.",
	["Categoría en la que se añadirá el hechizo (pulsa para cambiar)."] = "Category the spell will be added to (click to change).",
	["Tamaño de la calavera"] = "Skull size",
	["Calavera de Blizzard que sustituye al nivel ?? en jefes y élites sin nivel."] = "Blizzard skull that replaces the ?? level on bosses and level-less elites.",
	["Borde de los iconos"] = "Icon border",
	["Estilo del borde de iconos"] = "Icon border style",
	["Blizzard (como BigDebuffs)"] = "Blizzard (like BigDebuffs)",
	["Plano (negro)"] = "Flat (black)",
	["Borde de los iconos de perjuicios, GCD, interrupciones y lanzamiento. Blizzard = el mismo marco de BigDebuffs; Plano = solo una línea negra."] =
		"Border of the debuff, GCD, interrupt and cast icons. Blizzard = the same frame BigDebuffs uses; Flat = just a black line.",
	["Tinte del borde de iconos"] = "Icon border tint",
	["Es un tinte: blanco = marco original de Blizzard; gris oscuro o negro lo oscurece."] = "This is a tint: white = original Blizzard frame; dark grey or black darkens it.",
	["Oscuridad del fondo de barra"] = "Bar background darkness",
	["Opacidad del interior de las barras (la parte vacía). 100% = fondo totalmente oscuro; baja el valor para verlo más transparente."] =
		"Opacity of the bar interior (the empty part). 100% = fully dark background; lower it to make it more transparent.",
	["Tamaño del nivel"] = "Level text size",
	["Tamaño de letra del nivel (el número junto a la barra, por ejemplo 80)."] = "Font size of the level (the number next to the bar, e.g. 80).",
	["Mover icono tótem X"] = "Move totem icon X",
	["Mover icono tótem Y"] = "Move totem icon Y",
	["Mueve el icono del tótem en horizontal."] = "Moves the totem icon horizontally.",
	["Mueve el icono del tótem en vertical."] = "Moves the totem icon vertically.",
	["Ancho máximo del nombre: si no cabe se recorta con ... para que vaya siempre en una sola fila."] =
		"Maximum name width: if it does not fit it is cut with ... so it always stays on a single row.",
	["Tinte de borde"] = "Border tint",
	["Es un tinte, no un color normal: blanco deja el borde original; gris oscuro o negro lo oscurece."] =
		"This is a tint, not a regular color: white keeps the original border; dark grey or black darkens it.",
	["Tinte del borde de lanzamiento"] = "Castbar border tint",
	["Tinte de borde (no interrumpible)"] = "Border tint (uninterruptible)",
	["Escala de la placa del tótem"] = "Totem plate scale",
	["Agranda o achica solo las placas de los tótems (modos Placa e Icono + Placa). No afecta a las demás placas."] =
		"Enlarges or shrinks only totem plates (Plate and Icon + Plate modes). Other plates are not affected.",
	["Icono + Placa"] = "Icon + Plate",
	["Ajustar bordes a los píxeles"] = "Pixel perfect (crisp borders)",
	["Moderno WotLK Style"] = "Modern WotLK Style",
	["WotLK Classic (borde Refined)"] = "WotLK Classic (Refined border)",
	["WotLK Classic fino"] = "WotLK Classic thin",
	["Estilo de lanzamiento"] = "Castbar style",
	["Esquinas de Moderno"] = "Modern corners",
	["Escala de enemigos"] = "Enemy scale",
	["Brillo en enemigos"] = "Brighten enemy bars",
	["Intensidad del brillo"] = "Brightness",
	["Color del brillo"] = "Highlight color",
	["Mover nivel X"] = "Move level X",
	["Mover nivel Y"] = "Move level Y",
	["Fondo de la barra de lanzamiento"] = "Castbar background",
	["Oscuridad del fondo de lanzamiento"] = "Castbar background opacity",
	["Mover barra a los lados"] = "Move castbar left/right",
	["Textura de lanzamiento"] = "Castbar texture",
	["Mover icono del hechizo X"] = "Move cast icon X",
	["Escala del icono del hechizo"] = "Cast icon scale",
	["Marco del icono del hechizo"] = "Cast icon frame",
	["Según el borde de iconos"] = "Use icon border settings",
	["Teñir el icono del hechizo"] = "Tint cast icon frame",
	["Tinte del icono del hechizo"] = "Cast icon tint",
	["Chispa en WotLK Classic"] = "WotLK Classic spark",
	["Tinte de Moderno"] = "Modern border tint",
	["Tinte del borde Refined"] = "Refined border tint",
	["Tamaño del temporizador"] = "Timer size",
	["Oscuridad del círculo"] = "Cooldown swipe opacity",
	["Borde de color en tótems"] = "Colored totem borders",
	["WotLK Classic fino con nivel separado y barra de lanzamiento con borde Refined."] = "Thin WotLK Classic frame with a separate level box and a Refined castbar border.",
	["Resaltar canalizados"] = "Highlight channels",
	["Color del canalizado"] = "Channel color",
	["Forma de las barras"] = "Bar style",
	["Textura de la barra"] = "Bar texture",
	["Apilar placas (evitar solapamiento)"] = "Stack plates (avoid overlap)",
	["Separación"] = "Spacing",
	["Velocidad de apilado"] = "Stacking speed",
	["Mostrar barra de lanzamiento"] = "Show castbar",
	["Icono del hechizo"] = "Spell icon",
	["Tiempo restante"] = "Cast time remaining",
	["Nombre del hechizo"] = "Spell name on castbar",
	["Mover horizontal (X)"] = "Move horizontally (X)",
	["Mover vertical (Y)"] = "Move vertically (Y)",
	["Plana"] = "Flat",
	["Clásico WotLK"] = "WotLK Classic",

	-- Texto
	["Fuente"] = "Font",
	["Contorno"] = "Outline",
	["Contorno grueso"] = "Thick outline",
	["Ninguno"] = "None",
	["Ruta de fuente personalizada (Intro)"] = "Custom font path (Enter)",
	["Tamaño de texto"] = "Text size",
	["Tamaño del texto del hechizo"] = "Castbar text size",
	["Mostrar nombre"] = "Show name",
	["Mostrar nivel"] = "Show level",
	["Mostrar texto de vida"] = "Show health text",
	["Color del texto"] = "Text color",
	["Mover nombre X"] = "Move name X",
	["Mover nombre Y"] = "Move name Y",

	-- Colores
	["Color de clase en jugadores"] = "Class colors on players",
	["Hostil"] = "Hostile",
	["Neutral"] = "Neutral",
	["Amistoso"] = "Friendly",
	["Marcado por otro jugador"] = "Tapped by others",
	["Fondo de barra"] = "Bar background",
	["Color de la barra de lanzamiento"] = "Castbar color",
	["Hechizo no interrumpible"] = "Uninterruptible cast",
	["Hechizo interrumpido"] = "Interrupted cast",

	-- Extras
	["Formato del texto de vida"] = "Health text format",
	["Ocultar texto con vida al máximo"] = "Hide text at full health",
	["Escala del objetivo"] = "Target scale",
	["Escala de aliados"] = "Friendly scale",
	["Mantener objetivo en pantalla"] = "Keep target on screen",
	["Margen superior"] = "Top margin",
	["Fallido"] = "Failed",
	["Interrumpido"] = "Interrupted",
	["Duración del aviso (s)"] = "Alert duration (s)",
	["Mostrar quién interrumpió el hechizo"] = "Show who interrupted",
	["Aplicar al objetivo y al foco"] = "Castbar style on target and focus",
	["Porcentaje (85%)"] = "Percent (85%)",
	["Porcentaje 1 dec. (85.3%)"] = "Percent 1 dec. (85.3%)",
	["Actual (12.5k)"] = "Current (12.5k)",
	["Actual / Max"] = "Current / Max",
	["Actual (Porc.)"] = "Current (Percent)",
	["Déficit (-2.1k)"] = "Deficit (-2.1k)",

	-- PvP
	["Números de arena (enemigos)"] = "Arena numbers (enemies)",
	["Números de grupo (aliados)"] = "Party numbers (allies)",
	["Posición del número de arena"] = "Arena number position",
	["A la izquierda de la barra"] = "Left of the bar",
	["En lugar del nombre"] = "Instead of the name",
	["Aliados con color de clase"] = "Allies with class colors",
	["Color de jugadores aliados"] = "Friendly player color",
	["Tamaño de aliados"] = "Friendly size",
	["Aliados solo con nombre"] = "Friendly name-only plates",
	["Mundo abierto"] = "Open world",
	["Mazmorras y bandas"] = "Dungeons and raids",
	["Campos de batalla"] = "Battlegrounds",
	["Arenas"] = "Arenas",
	["Barras normales en tu objetivo"] = "Normal bars on your target",
	["Desactivado"] = "Disabled",
	["Solo PNJs"] = "NPCs only",
	["Solo jugadores"] = "Players only",
	["Jugadores y PNJs"] = "Players and NPCs",

	-- Totems
	["Tótems como icono"] = "Totems as icons",
	["Ocultar tótems aliados"] = "Hide friendly totems",
	["Tamaño icono tótem"] = "Totem icon size",
	["Icono"] = "Icon",
	["Oculto"] = "Hidden",
	["Placa"] = "Plate",
	["Tótem                                              Modo                      Icono propio (ruta o ID de hechizo + Intro)"] =
		"Totem                                              Mode                      Custom icon (path or spell ID + Enter)",

	-- Debuffs
	["Mostrar perjuicios importantes"] = "Show important debuffs",
	["Solo en enemigos"] = "Enemies only",
	["Solo en arena"] = "Arena only",
	["Tiempo restante en el icono"] = "Time remaining on icon",
	["Tamaño del icono"] = "Icon size",
	["Ancho del icono"] = "Icon width",
	["Alto del icono"] = "Icon height",
	["Mover icono X"] = "Move icon X",
	["Mover icono Y"] = "Move icon Y",
	["Positivo a la derecha, negativo a la izquierda."] = "Positive moves right, negative moves left.",
	["Positivo sube, negativo baja."] = "Positive moves up, negative moves down.",
	["Posición"] = "Position",
	["A la derecha"] = "Right",
	["A la izquierda"] = "Left",
	["Categorías (por prioridad)"] = "Categories (by priority)",
	["Bloqueos por interrupción"] = "Interrupt lockouts (Pummel, Kick...)",
	["Inmunidades"] = "Immunities",
	["Control (CC)"] = "Crowd control (CC)",
	["Silencios"] = "Silences",
	["Raíces"] = "Roots",
	["Desarmes"] = "Disarms",
	["Defensivos"] = "Defensives",
	["Ofensivos"] = "Offensives",
	["Otros"] = "Others",

	-- GCD
	["Mostrar GCD de enemigos de arena"] = "Show arena enemy GCDs",
	["Invertir el barrido"] = "Reverse sweep",
	["Ocultar el barrido"] = "Hide sweep",
	["Opacidad del barrido"] = "Sweep opacity",
	["Probar en mi objetivo (15 s)"] = "Test on my target (15 s)",
	["Muestra el último hechizo de cada rival de arena y el tiempo de reutilización global (GCD)."] =
		"Shows each arena opponent's last spell with a sweep that lasts its GCD (class, haste and instant-cast procs). Based on NameplateArenaGCDs.",

	-- Perfiles
	["Perfiles: importar / exportar"] = "Profiles: import / export",
	["Exportar: copia el texto con Ctrl+C.  Importar: pégalo con Ctrl+V y pulsa Importar."] =
		"Export: copy the text with Ctrl+C.  Import: paste it with Ctrl+V and press Import.",
	["Exportar"] = "Export",
	["Importar"] = "Import",
	["Cerrar"] = "Close",
	["Texto seleccionado: pulsa Ctrl+C para copiarlo"] = "Text selected: press Ctrl+C to copy it",
	["Perfil importado y aplicado"] = "Profile imported and applied",
	["No se pudo importar: "] = "Could not import: ",
	["el texto no es un perfil de HemsworkPlates"] = "the text is not a HemsworkPlates profile",
	["el perfil está incompleto o dañado (cópialo entero)"] = "the profile is incomplete or damaged (copy all of it)",

	-- panel: secciones, bloques, notas y tooltips
	["Aspecto"] = "Look",
	["Lanzamiento"] = "Castbar",
	["Objetivo"] = "Target",
	["Arena"] = "Arena",
	["GCD"] = "GCD",
	["Estilo"] = "Style",
	["Tamaño"] = "Size",
	["Apilado"] = "Stacking",
	["Interrupciones"] = "Interrupts",
	["Colores de lanzamiento"] = "Castbar colors",
	["Nombre y nivel"] = "Name and level",
	["Texto de vida"] = "Health text",
	["Color de clase"] = "Class colors",
	["Reacción"] = "Reaction",
	["Barra"] = "Bar",
	["Tu objetivo"] = "Your target",
	["Números de arena"] = "Arena numbers",
	["Aliados"] = "Allies",
	["Perjuicios importantes"] = "Important debuffs",
	["GCD de arena"] = "Arena GCDs",
	["Restablecer"] = "Reset",
	["Importar / exportar perfil"] = "Import / export profile",
	["Exporta tu configuración como un texto para copiarla a otro personaje o cuenta, o importa la de otra persona."] =
		"Export your settings as text to copy them to another character or account, or import someone else's.",
	["Vuelve todas las opciones a sus valores por defecto."] = "Sets every option back to its default value.",
	["Las placas amistosas muestran solo el nombre, sin barra, en las zonas que elijas."] =
		"Friendly plates show only the name, without a bar, in the zones you choose.",
	["Ajusta tamaños y posiciones a píxeles exactos de tu pantalla para que los bordes se vean nítidos."] =
		"Snaps sizes and positions to exact screen pixels so borders look crisp.",
	["Opacidad de las placas que no son tu objetivo (solo cuando tienes un objetivo)."] =
		"Opacity of plates that are not your target (only while you have a target).",
	["Separa las placas que se solapan. El juego ya las separa por su cuenta; actívalo solo si lo prefieres."] =
		"Pushes overlapping plates apart. The game already spreads them; enable it only if you prefer it.",
	["Tiempo en rojo al cancelar un lanzamiento o recibir un corte."] = "How long to show a canceled or interrupted cast in red.",
	["Aplica los colores de interrupción y de hechizos no interrumpibles a las barras del objetivo y del foco."] =
		"Applies the red 'Interrupted' and uninterruptible colors to the target and focus frame castbars.",
	["Ruta de un archivo .ttf, por ejemplo Interface\\AddOns\\MiFuente\\fuente.ttf"] =
		"Path to a .ttf file, for example Interface\\AddOns\\MyFont\\font.ttf",
	["Ancho adicional de la barra de lanzamiento hacia la derecha. Con 0 conserva el ancho original."] = "Extra castbar width (added to the right). At 0 the original width is kept.",
	["Un valor positivo sube la barra de lanzamiento y uno negativo la baja. Con 0 vuelve a su posición original."] = "Positive moves the castbar up, negative moves it down. At 0 it stays in its original position.",
	["Con 0 el nombre queda en el centro exacto de la barra."] = "At 0 the name sits exactly centered over the bar.",
	["Si la placa de tu objetivo se sale por arriba de la pantalla, se queda pegada al borde superior."] =
		"If your target's plate goes above the screen, it sticks to the top edge.",
	["Muestra 1-5 en cada rival de arena (en rojo)."] = "Shows 1-5 on each arena opponent (in red).",
	["Muestra el número de cada companero de arena (en verde)."] = "Shows each arena teammate's number (in green).",
	["Desmarcado: tus aliados salen en un color fijo (azul) para no confundirlos con los enemigos."] =
		"Unchecked: your allies use a fixed color (blue) so they are never mixed up with enemies.",
	["Muestra en cada placa enemiga el aura más importante según su categoría y prioridad."] =
		"Shows the most important aura on each enemy plate, by category and priority.",
	["Zurrar, Azote de escudo y Patada no dejan aura. Se detectan en el registro de combate y se muestran como silencio."] =
		"Pummel, Shield Bash, Kick, etc. leave no aura: they are detected from the combat log and shown as silences.",

	-- Efectos
	["Efectos"] = "Effects",
	["Sombra suave"] = "Soft shadow",
	["Halo oscuro difuminado alrededor de la barra para separarla del fondo."] =
		"Soft dark halo around the bar so it stands out from the background.",
	["Rastro de daño"] = "Damage trail",
	["Al perder vida queda un momento un trozo claro que se encoge hasta el valor nuevo: se ve cuanto daño acaba de recibir."] =
		"When health drops, a light segment stays for a moment and shrinks to the new value, showing how much damage was just taken.",
	["Tamaño de la sombra"] = "Shadow size",
	["Intensidad de la sombra"] = "Shadow strength",
	["Chispa durante el lanzamiento"] = "Castbar spark",
	["Centrar sobre la cabeza"] = "Center over the head",
	["La mitad de la barra queda justo encima de la cabeza del personaje. Desactívalo para moverla en horizontal a mano."] =
		"The middle of the bar sits right above the character's head. Turn it off to move it horizontally yourself.",
	["Icono de clase"] = "Class icon",
	["Muestra el icono de la clase de los jugadores a la izquierda de la barra."] = "Shows the player's class icon on the left of the bar.",
	["Tamaño del icono de clase"] = "Class icon size",
	["Separación del icono de clase"] = "Class icon spacing",
	["Sanadores"] = "Healers",
	["Cruz verde junto al nombre de los sanadores. Se detectan por sus hechizos y, si usás Gladius, por su especialización."] =
		"Green cross next to healers' names. They are detected by their spells (Holy Shock, Penance, Riptide, Swiftmend...) and, if you use Gladius, by its spec detection too.",
	["Sanadores rivales"] = "Enemy healers",
	["Sanadores de tu grupo"] = "Party healers",
	["Tamaño (rivales)"] = "Size (enemies)",
	["Tamaño (grupo)"] = "Size (party)",
	["Mover X (rivales)"] = "Move X (enemies)",
	["Mover X (grupo)"] = "Move X (party)",
	["Mover Y (rivales)"] = "Move Y (enemies)",
	["Mover Y (grupo)"] = "Move Y (party)",
	["0 = pegado a la placa. Positivo lo aparta, negativo lo mete sobre el borde."] =
		"0 = touching the plate. Positive moves it away, negative moves it over the border.",
	["Línea brillante en el borde del relleno, como en la barra de Blizzard."] = "Bright line at the edge of the fill, like Blizzard's castbar.",

	-- Inicio, perfiles ya hechos, buscador, vista previa y asistente
	["Inicio"] = "Home",
	["Bienvenido"] = "Welcome",
	["Elige un perfil para empezar y ajusta lo básico aquí. El resto de opciones está en las secciones de la izquierda, y el buscador de arriba encuentra cualquiera."] =
		"Pick a profile to start and adjust the basics here. Everything else is in the sections on the left, and the search box above finds any option.",
	["Perfiles rápidos"] = "Quick profiles",
	["Lo básico"] = "The basics",
	["Ayuda"] = "Help",
	["Minimalista"] = "Minimalist",
	["Campos de batalla"] = "Battlegrounds",
	["Para muchas placas: aliados solo con nombre, placas más pequeñas y menos efectos."] =
		"For lots of plates: name-only friends, smaller plates and fewer effects.",
	["¿Aplicar el perfil \"%s\"? Tus ajustes actuales se reemplazan (puedes exportarlos antes en Perfiles)."] =
		"Apply the \"%s\" profile? Your current settings will be replaced (you can export them first in Profiles).",
	["Aplicar"] = "Apply",
	["Rival"] = "Enemy",
	["Tu equipo"] = "Your team",
	["Enemigo"] = "Enemy",
	["Aliado"] = "Ally",
	["Cada perfil muestra cómo se ve un rival y alguien de tu equipo en arena."] =
		"Each profile shows how an enemy and someone on your team look in arena.",
	["Arena: aliados con marca"] = "Arena: marked allies",
	["Rivales con placa completa. Tu equipo sin barra: nombre grande con su color y el icono de su clase encima."] =
		"Enemies with full plates. Your team without bars: a big class-colored name with their class icon above it.",
	["Arena: placas en ambos"] = "Arena: plates on both",
	["Rivales y tu equipo con placa. Los aliados salen en azul y algo más pequeños."] =
		"Enemies and your team with plates. Allies are blue and a bit smaller.",
	["Barras finas para los rivales y solo el nombre para tu equipo."] = "Thin bars for enemies and just the name for your team.",
	["Perfil de Hemswork"] = "Hemswork's profile",
	["La configuración que usa Hemswork, el autor del addon."] = "The setup used by Hemswork, the addon's author.",
	["Marca sobre tu grupo"] = "Mark your group",
	["Tus compañeros de grupo que salen sin barra llevan el icono de su clase encima y el nombre más grande, con su color."] =
		"Group members shown without a bar get their class icon above them and a bigger, class-colored name.",
	["Tamaño del icono de la marca"] = "Marker icon size",
	["Tamaño del nombre"] = "Name size",
	["Asistente de configuración"] = "Setup wizard",
	["Elegí un perfil y el tamaño de las placas. Podés repetirlo con /hms setup."] =
		"Choose a profile and nameplate size. Run the wizard again with /hms setup.",
	["Probar en mi objetivo"] = "Test on my target",
	["Muestra durante 8 s un lanzamiento, un perjuicio, el GCD y la cruz de sanador en la placa de tu objetivo, para ver dónde queda todo."] =
		"Shows a cast, a debuff, the GCD and the healer cross on your target's plate for 8 s, so you can see where everything goes.",
	["Comandos: /hms abre las opciones, /hms setup el asistente y /hms test prueba los iconos en tu objetivo."] =
		"Commands: /hms opens the options, /hms setup the wizard and /hms test tries the icons on your target.",
	["Vista previa"] = "Preview",
	["Buscar opción..."] = "Search option...",
	["%d resultados"] = "%d results",
	["No hay opciones con ese nombre"] = "No options with that name",
	["Configuración rápida"] = "Quick setup",
	["Paso %d de %d"] = "Step %d of %d",
	["Elige un perfil para empezar"] = "Choose a profile to start with",
	["Elige el tamaño de las placas"] = "Choose the plate size",
	["Pequeño"] = "Small",
	["Mediano"] = "Medium",
	["Grande"] = "Large",
	["Atrás"] = "Back",
	["Saltar"] = "Skip",
	["Siguiente"] = "Next",
	["Terminar"] = "Finish",
	["|cff66ccffHemsworkPlates:|r listo. Escribe /hms para cambiar lo que quieras o /hms setup para repetir el asistente."] =
		"|cff66ccffHemsworkPlates:|r done. Type /hms to change anything or /hms setup to run the wizard again.",
	["Las opciones de HemsworkPlates están en su propia ventana."] = "HemsworkPlates options are in their own window.",
	["Abrir opciones"] = "Open options",
	["|cff66ccffHemsworkPlates:|r selecciona a alguien con la placa visible y vuelve a probar."] =
		"|cff66ccffHemsworkPlates:|r target someone whose plate is visible and try again.",
	["|cff66ccffHemsworkPlates:|r prueba de 8 s en tu objetivo: lanzamiento, perjuicio, GCD y cruz de sanador."] =
		"|cff66ccffHemsworkPlates:|r 8 s test on your target: cast, debuff, GCD and healer cross.",

	-- panel nuevo (secciones, filas y tarjetas)
	["Arena y grupo"] = "Arena and group",
	["Iconos"] = "Icons",
	["Avanzado"] = "Advanced",
	["Estilo y tamaño"] = "Style and size",
	["Barra y texto"] = "Bar and text",
	["Comandos"] = "Commands",
	["Tu configuración"] = "Your settings",
	["Más opciones (%d)"] = "More options (%d)",
	["Menos opciones"] = "Fewer options",
	["En uso"] = "In use",
	["Clic para aplicar"] = "Click to apply",
	["Pulsa un perfil para aplicarlo. Pasa el raton por encima para ver de que va."] =
		"Click a profile to apply it. Hover over it to see what it does.",
	["Copia tu configuración como texto para pasarla a otro personaje o cuenta, o pega la de otra persona."] =
		"Copy your settings as text to move them to another character or account, or paste someone else's.",
	["Categoría %d: %s"] = "Category %d: %s",
	["Solo nombre en arenas"] = "Name only in arenas",
	["Solo nombre en campos de batalla"] = "Name only in battlegrounds",
	["Solo nombre en mundo abierto"] = "Name only in the open world",
	["Solo nombre en mazmorras y bandas"] = "Name only in dungeons and raids",
	["Las placas amistosas muestran solo el nombre, sin barra."] = "Friendly plates show only the name, without a bar.",

	-- extras
	["Ocultar el nivel máximo"] = "Hide max level",
	["No muestra el nivel cuando es el máximo (80). Los demás niveles salen igual."] = "Hides the level when it's the maximum (80). Other levels still show.",
	["Aviso de ejecución"] = "Execute alert",
	["La barra del rival cambia de color cuando su vida baja del porcentaje que elijas."] = "The enemy's bar changes color when their health drops below the percentage you choose.",
	["Ejecución por debajo de (%)"] = "Execute below (%)",
	["Color de ejecución"] = "Execute color",
	["PNJs a ocultar o atenuar"] = "NPCs to hide or fade",
	["Ocultar o atenuar PNJs de una lista"] = "Hide or fade NPCs from a list",
	["Para bichos que estorban: serpientes de trampa, espíritus, necrófagos... Se escriben por su nombre."] =
		"For mobs that get in the way: trap snakes, spirit wolves, ghouls... Write them by name.",
	["Qué hacer con ellos"] = "What to do with them",
	["Atenuar"] = "Fade",
	["Ocultar"] = "Hide",
	["Nombres (separados por comas)"] = "Names (comma separated)",
	["Nombres exactos de los PNJs, separados por comas, tal y como salen en tu cliente. Pulsá Intro para guardar."] =
		"Exact NPC names, comma separated, as they show in your client. Press Enter to save.",
	["Opacidad de los atenuados"] = "Faded opacity",
	["Hechizos importantes"] = "Important casts",
	["Resaltar hechizos importantes"] = "Highlight important casts",
	["Los hechizos de la lista (CC, curas grandes, Descarga de caos...) salen con otro color, un brillo y el icono más grande."] =
		"Spells on the list (CC, big heals, Chaos Bolt...) get another color, a glow and a bigger icon.",
	["Color de hechizos importantes"] = "Important cast color",
	["Icono más grande"] = "Bigger icon",
	["Hechizos (nombres o IDs, con comas)"] = "Spells (names or IDs, comma separated)",
	["En blanco se usa la lista predeterminada de hechizos, como Polimorfia, Miedo y Ciclón. Pulsá Intro para guardar."] =
		"Empty = the default list: Polymorph, Fear, Cyclone, Seduction, Mind Control, Holy Light, Greater Heal, Chain Heal, Chaos Bolt... Press Enter to save.",
	["Borde según la categoría"] = "Border by category",
	["Colores de perjuicio de WoW"] = "WoW debuff colors",
	["Usa el color del juego según el tipo de perjuicio."] = "Use the game's color for each debuff type.",
	["El borde del icono toma el color de su categoría: CC morado, silencio azul, raíz marrón, inmunidad dorado, defensivo verde, ofensivo rojo."] =
		"The icon border takes its category color: CC purple, silence blue, root brown, immunity gold, defensive green, offensive red.",
	["Beneficios para purgar"] = "Buffs to purge",
	["Mostrar beneficios para purgar"] = "Show buffs to purge",
	["Los beneficios mágicos que podés disipar aparecen con borde azul sobre la placa del rival."] =
		"The enemy's magic buffs (the ones you can purge or dispel) show as blue-bordered icons above their plate.",
	["Tamaño de los iconos"] = "Icon size",
	["Cantidad máxima"] = "Maximum shown",
	["Fuera de combate"] = "Out of combat",
	["Icono si el rival no está en combate"] = "Icon when the enemy is out of combat",
	["Aparece el icono de Porrazo sobre los rivales que están fuera de combate."] =
		"A Sap icon shows above enemy players who are out of combat.",
	["Especialización junto al número"] = "Spec next to the number",
	["Muestra la especialización junto al número de arena (por ejemplo, 1 Sagrado). Requiere Gladius."] =
		"Shows the spec next to the arena number (\"1 Holy\"). Needs Gladius, which is what detects it.",
	["Marca de objetivo y foco"] = "Target and focus marker",
	["Flecha sobre tu objetivo"] = "Arrow over your target",
	["Flecha sobre tu foco"] = "Arrow over your focus",
	["Tamaño de la flecha"] = "Arrow size",
	["Color de la flecha del objetivo"] = "Target arrow color",
	["Color de la flecha del foco"] = "Focus arrow color",
	["A quién apunta"] = "Who they target",
	["Nombre de su objetivo bajo la placa"] = "Their target's name under the plate",
	["Debajo de cada rival sale a quién tiene de objetivo, con su color de clase (o \"A ti\" en rojo). En Warmane solo en arena, objetivo y foco."] =
		"Under each enemy you see who they're targeting, in class color (or \"You\" in red). Without Awesome only in arena, target and focus.",
	["A ti"] = "You",
	["Tamaño del texto"] = "Text size",
	["Distancia"] = "Range",
	["Atenuar a los que están lejos"] = "Fade plates that are far away",
	["Las placas de quien está a más de unos 28 metros se ven más transparentes. En Warmane solo en arena, objetivo y foco."] =
		"Plates of units more than about 28 yards away look more transparent. Without Awesome only in arena, target and focus.",
	["Opacidad de los lejanos"] = "Far away opacity",
	["Atenuar las imágenes del mago"] = "Fade the mage's Mirror Images",
	["Las copias de Imagen exacta salen sin número ni cruz y más transparentes, para ver de un vistazo cual es el mago de verdad."] =
		"Mirror Image copies show no number or cross and are more transparent, so you can spot the real mage at a glance.",
	["Opacidad de las imágenes"] = "Mirror Image opacity",
	["|cff66ccffHemsworkPlates:|r configuración actualizada de la %s a la %s. Si algo no se ve como antes, /hms restaurar vuelve a la copia."] =
		"|cff66ccffHemsworkPlates:|r settings updated from %s to %s. If something looks different, /hms restore goes back to the backup.",
	["HemsworkPlates: no hay ninguna copia de seguridad."] = "HemsworkPlates: there is no backup.",
	["HemsworkPlates: copia de la versión %s (%s) restaurada. Recargando..."] =
		"HemsworkPlates: backup from version %s (%s) restored. Reloading...",
	["Tótems importantes más grandes"] = "Bigger important totems",
	["Los tótems de derribo, tremor, nexo terrestre, marea de maná y limpieza se ven más grandes y con borde dorado."] =
		"Grounding, Tremor, Earthbind, Mana Tide and Cleansing are bigger and get a golden border.",
	["Tamaño de los importantes"] = "Important totem size",


	["|cffff5555Error de HemsworkPlates:|r "] = "|cffff5555HemsworkPlates error:|r ",
	["hijo:"] = "child:",
	["PLACA"] = "PLATE",
	["OCULTADOR"] = "HIDER",
	["NUESTRA"] = "CUSTOM",
	["|cff66ccffHemsworkPlates diagnóstico:|r "] = "|cff66ccffHemsworkPlates debug:|r ",
	["|cff66ccffHemsworkPlates lanzamiento:|r "] = "|cff66ccffHemsworkPlates cast:|r ",
	["  API objetivo: "] = "  Target API: ",
	["  API placa: "] = "  Nameplate API: ",
	["  vida nativa: "] = "  Native health: ",
	["  lanzamiento nativo: "] = "  Native cast: ",
	[" padre="] = " parent=",
	[" visible="] = " visible=",
	["  hijo "] = "  child ",
	["  BARRA VISIBLE: "] = "  VISIBLE BAR: ",
	[" abuelo="] = " grandparent=",
	[" ancla="] = " anchor=",
	["vida"] = "health",
	["lanzamiento"] = "cast",
	["Serpiente venenosa, Víbora, Lobo espiritual, Necrófago de Ejército de muertos, Antárbol"] = "Venomous Snake, Viper, Spirit Wolf, Army of the Dead Ghoul, Treant",

	-- Mensajes del chat
	["|cff66ccffHemsworkPlates|r cargado: versión %s (Warmane, sin Awesome WotLK)"] =
		"|cff66ccffHemsworkPlates|r loaded: version %s (Warmane, no Awesome WotLK)",
	["|cff66ccffHemsworkPlates:|r hay una versión nueva (|cffffffff%s|r, tienes la %s). Descárgala en |cffffffff%s|r"] =
		"|cff66ccffHemsworkPlates:|r a new version is available (|cffffffff%s|r, you have %s). Download it at |cffffffff%s|r",
	["|cff66ccffHemsworkPlates|r cargado: versión 1.0.1 Warmane (sin Awesome WotLK)"] =
		"|cff66ccffHemsworkPlates|r loaded: version 1.0.1 Warmane (no Awesome WotLK)",
	["|cff66ccffHemsworkPlates|r cargado: versión 1.0.1 (bloqueos de interrupción)"] =
		"|cff66ccffHemsworkPlates|r loaded: version 1.0.1",
	["|cffff5555HemsworkPlates:|r no se encontró C_NamePlate. Requiere Awesome WotLK."] =
		"|cffff5555HemsworkPlates:|r C_NamePlate not found. Awesome WotLK is required.",
	["|cffffaa00HemsworkPlates:|r pico de %.0f ms (%s). Usa /hms perf"] = "|cffffaa00HemsworkPlates:|r %.0f ms spike (%s). Use /hms perf",
	["|cffffaa00HemsworkPlates:|r pico de %.0f ms en %s. Usa /hms perf"] = "|cffffaa00HemsworkPlates:|r %.0f ms spike in %s. Use /hms perf",
	["%d actualizaciones, %d cambios de estilo, %d placas creadas"] = "%d updates, %d restyles, %d plates built",
	[" placas creadas)"] = " plates built)",
	["HemsworkPlates: no hay placas activas, apunta a un enemigo cercano."] = "HemsworkPlates: no active plates, face a nearby mob.",
	["HemsworkPlates: seleccioná a alguien que esté lanzando un hechizo."] = "HemsworkPlates: target someone who is casting.",
	["  no hay barras visibles cerca de la placa"] = "  no visible bars near the plate",
	["|cff66ccffHemsworkPlates rendimiento|r ("] = "|cff66ccffHemsworkPlates performance|r (",
	[" s medidos)"] = " s measured)",
	["  Por fotograma: media %.2f ms, peor %.1f ms"] = "  Per frame: average %.2f ms, worst %.1f ms",
	["  En el peor fotograma: "] = "  In the worst frame: ",
	["  Peor evento: %.1f ms %s"] = "  Worst event: %.1f ms %s",
	["  Por segundo: %.1f actualizaciones, %.1f lanzamientos, %.2f cambios de estilo"] = "  Per second: %.1f updates, %.1f casts, %.2f restyles",
	["  Placas creadas: %d   Memoria del addon: %.0f KB"] = "  Plates built: %d   Addon memory: %.0f KB",
	["HemsworkPlates: medidor reiniciado."] = "HemsworkPlates: profiler reset.",
	["|cff66ccffHemsworkPlates geometría nativa:|r"] = "|cff66ccffHemsworkPlates native geometry:|r",
	[": sin medir (usando respaldo)"] = ": not measured (using fallback)",
	["HemsworkPlates: geometría borrada, se volvera a medir tras /reload."] = "HemsworkPlates: geometry cleared, it will be measured again after /reload.",
	["HemsworkPlates: configuración restablecida."] = "HemsworkPlates: settings reset.",
	["|cffffaa00HemsworkPlates:|r el addon |cffffffffNamePlateArenaGCDs|r sigue activo. "] =
		"|cffffaa00HemsworkPlates:|r the |cffffffffNamePlateArenaGCDs|r addon is still enabled. ",
	["HemsworkPlates ya incluye el GCD de arena: desactívalo en la lista de AddOns para no ver los iconos dos veces."] =
		"HemsworkPlates already includes arena GCDs: disable it in the AddOns list to avoid duplicate icons.",
	["|cff66ccffHemsworkPlates:|r seleccioná a alguien con placa visible."] =
		"|cff66ccffHemsworkPlates:|r target someone with a visible nameplate.",
}

local locale = GetLocale()
SP.spanish = locale == "esES" or locale == "esMX"

function SP.T(s)
	if SP.spanish then return s end
	return EN[s] or s
end

-- Solo cambiamos la lista de fábrica. Si la editaste, se respeta tal cual.
local npcs = "Serpiente venenosa, Víbora, Lobo espiritual, Necrófago de Ejército de muertos, Antárbol"
SP.npcNames = SP.T(npcs)
SP.otherNpcNames = SP.spanish and EN[npcs] or npcs
