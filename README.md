# HemsworkPlates

[English](#english) · [Español](#español) · [Download / Descargar](https://github.com/Hemswork/HemsworkPlates/releases/latest)

## English

HemsworkPlates adds configurable nameplates to **World of Warcraft 3.3.5a (Wrath of the Lich King)**. It was built for arena play on **Warmane** and runs on the original client without Awesome WotLK or client patches.

### Install or update

1. Close WoW and open the [latest release](https://github.com/Hemswork/HemsworkPlates/releases/latest). Under **Assets**, download `HemsworkPlates-1.5.1.zip`.
2. If you're updating, move the old addon folder outside `AddOns`. Extract the ZIP into `World of Warcraft/Interface/AddOns/`. The folder is already named `HemsworkPlates`.
3. Check that the file is at `World of Warcraft/Interface/AddOns/HemsworkPlates/HemsworkPlates.toc`. If the path contains two nested HemsworkPlates folders, move the inner one up a level.
4. Enable **HemsworkPlates** on the character selection screen. If you use **NamePlateArenaGCDs**, disable it to avoid duplicate icons.

The first time you log in, choose a profile and a size. Open **`/hms`** to adjust individual settings. Spanish clients (`esES`, `esMX`) use Spanish. All other clients use English. Importing a profile keeps your client's language.

### Debuff colors

Under **Icons**, turn on **WoW debuff colors** to use the client's border colors. Magic is blue, curses are purple, diseases are brown, poisons are green and other debuffs are red. If your profile uses **Border by category**, turn that off first. The spell icon keeps its original colors either way.

### Get the Modern WotLK look

| What you want | Where to go in `/hms` |
|---|---|
| Apply the complete preset | **Profiles → Modern WotLK Style** |
| Keep your current sizes and colors | **Plate → Bar style → Modern WotLK Style** |
| Change the castbar independently | **Plate → Castbar style → WotLK Classic (Refined border)** |

**WotLK Classic** has a straight black outline. **Modern WotLK Style** uses the **WotLK Classic thin** frame with a separate level box. Selecting the modern shape also selects the Refined castbar. You can switch the castbar back to **WotLK Classic** afterward.

The full modern preset uses a **121 × 12** health bar at **0.85** scale and a castbar height of **13**. It hides the spell name, remaining time, enemy healer cross and arena GCD by default. To see the GCD, enable **Icons → Show arena enemy GCDs**.

### What happens when a cast ends?

- **Completed** — The bar disappears immediately without a green flash.
- **Canceled by the caster** — The bar briefly shows **Failed** in red. When the client only reports a stop, the addon checks how much cast time was left.
- **Interrupted by another spell** — A confirmed interrupt in the combat log freezes the bar in red. Under **Castbar**, choose whether to show who interrupted and how long the alert stays visible. You can apply the same behavior to target and focus frames.
- **Channeling** — The modern preset can show green while the spell is still channeling. Turn off **Castbar → More options → Highlight channels** if you prefer the regular cast color.

### Profiles

Use **Profiles** to preview an opponent and a teammate before applying a preset. Export your current setup with `/hms export` first if you want to switch back later.

| Preset | What it shows |
|---|---|
| Arena: marked allies | Full enemy plates and large class-colored names with class icons for teammates |
| Arena: plates on both | Health bars for both teams, with smaller blue bars for allies |
| Minimalist | Thin enemy bars and names only for teammates |
| Battlegrounds | Smaller plates, fewer effects and names only for allies in battlegrounds |
| Hemswork's profile | WotLK Classic at 128 × 12 and 0.80 scale |
| Modern WotLK Style | Thin frame, separate level box and Refined castbar |

Saved profiles that used a retired shape fall back to **WotLK Classic**. The original thin-frame preset keeps its modern shape.

### Arena tools

- **Plate and Colors** — Adjust position, scale, shadows, damage trails, class colors and health text. Choose from six health formats and set the opacity of units you aren't targeting.
- **Castbar** — Highlight important casts with a custom color, glow and larger icon. Uninterruptible spells have a separate color and a desaturated icon.
- **Icons and Spells** — Show the highest-priority aura, adjust the timer and edit spells by ID. The default order is immunities, crowd control, silences, roots, disarms, defensives, offensives and other effects. Interrupt lockouts can appear as silences.
- **Arena and group** — Add arena numbers, healer crosses and class markers. Show friendly names without bars by zone and fade mage images. Gladius can supply specializations.
- **Totems** — Set each totem to icon only, hidden, plate only or icon plus plate. You can enlarge important totems.
- **Optional indicators** — Show target and focus arrows, enemy targets, dispellable buffs, execute range and out-of-combat status. You can also fade distant plates and hide or fade selected NPCs.

### Commands

| Command | Action |
|---|---|
| `/hms`, `/plates`, `/hemsworkplates` | Open settings. Use the search box to jump to an option. |
| `/hms setup` | Choose a profile and size again. |
| `/hms export`, `/hms import` | Open the profile window to copy or paste an `HMS1:` string. |
| `/hms test` | Target a visible nameplate to preview enabled cast, debuff and healer indicators for 8 seconds. This also starts the GCD test. |
| `/hms gcd` | Preview the GCD icon for 15 seconds with arena GCDs enabled. |
| `/hms restore` | Restore the settings saved before the last addon version change and reload the UI. |
| `/hms reset` | Reset settings to defaults immediately. Export first to keep a copy. |
| `/hms perf`, `/hms perf reset` | Show or clear performance statistics. |

### Settings and updates

The addon stores settings in `HemsworkPlatesDB`. A change in the addon version number triggers a backup in `HemsworkPlatesBackup`. Two builds from `main` can share a version number, so export your profile before updating. The chat notice compares versions with other players in your party, raid, battleground or guild.

### Client limits

The addon matches visible plates to units by name. Casts and auras are available for arena opponents, party members, target, focus, mouseover and pets the client can identify. Units with identical names can be mixed up. Other plates still show basic information such as health, name and level.

Arena GCD tracking uses an English spell list, so some spells may go unrecognized on Spanish clients. The addon enables `ShowClassColorInNameplate` and supports WeakAuras that use `WeakAuras.GetUnitNameplate`.

---

## Español

HemsworkPlates te permite personalizar las placas de **World of Warcraft 3.3.5a (Wrath of the Lich King)**. Está pensado para jugar arenas en **Warmane** y funciona con el cliente original, sin Awesome WotLK ni parches adicionales.

### Instalación y actualización

1. Cerrá WoW y abrí la [última versión publicada](https://github.com/Hemswork/HemsworkPlates/releases/latest). En **Assets**, descargá `HemsworkPlates-1.5.1.zip`.
2. Si vas a actualizar, mové la carpeta anterior fuera de `AddOns`. Descomprimí el ZIP en `World of Warcraft/Interface/AddOns/`. La carpeta ya viene con el nombre `HemsworkPlates`.
3. Revisá que el archivo quede en `World of Warcraft/Interface/AddOns/HemsworkPlates/HemsworkPlates.toc`. Si te quedaron dos carpetas HemsworkPlates una dentro de otra, subí la de adentro un nivel.
4. Activá **HemsworkPlates** en la pantalla de selección de personaje. Si usás **NamePlateArenaGCDs**, desactivalo para que los iconos no salgan dos veces.

La primera vez que entrés, elegí un perfil y el tamaño de las placas. Después podés ajustar cada opción desde **`/hms`**. El panel se abre en español con los clientes `esES` y `esMX`, y en inglés con los demás. Si importás un perfil, se mantiene el idioma del cliente.

### Colores de los perjuicios

En **Iconos**, activá **Colores de perjuicio de WoW** para usar los bordes del juego. La magia se ve en azul, las maldiciones en morado, las enfermedades en marrón, los venenos en verde y los demás perjuicios en rojo. Si tenés **Borde según la categoría** marcado, desmarcalo primero. El icono del hechizo conserva sus colores originales en ambos casos.

### Cómo usar Moderno WotLK Style

| Si querés… | Abrí `/hms` y entrá en… |
|---|---|
| Aplicar el perfil completo | **Perfiles → Moderno WotLK Style** |
| Conservar tus medidas y colores | **Placa → Forma de las barras → Moderno WotLK Style** |
| Cambiar la barra de lanzamiento por separado | **Placa → Estilo de lanzamiento → WotLK Classic (borde Refined)** |

**Clásico WotLK** tiene un contorno negro recto. **Moderno WotLK Style** usa el marco **WotLK Classic fino** y deja el nivel en su propio recuadro. Al escoger la forma moderna también se activa el borde Refined. Si preferís la barra de lanzamiento clásica, podés volver a elegir **Clásico WotLK** en **Estilo de lanzamiento**.

El perfil moderno trae la barra de vida en **121 × 12**, la escala en **0,85** y el alto de la barra de lanzamiento en **13**. De entrada, oculta el nombre del hechizo, el tiempo restante, la cruz del sanador rival y el GCD de arena. Para ver el GCD, activá **Iconos → Mostrar GCD de enemigos de arena**.

### ¿Qué pasa cuando termina un lanzamiento?

- **Si el hechizo sale**, la barra desaparece de una, sin destello verde.
- **Si quien castea lo cancela**, la barra muestra **Fallido** en rojo por un momento. Cuando el cliente solo avisa que el lanzamiento paró, el addon revisa cuánto tiempo faltaba.
- **Si otro hechizo lo corta**, la barra se queda en rojo cuando el registro de combate confirma la interrupción. En **Lanzamiento** podés elegir si se muestra quién lo cortó y cuánto dura el aviso. También podés aplicarlo a los marcos del objetivo y del foco.
- **Si el hechizo es canalizado**, el perfil moderno puede mostrar la barra verde mientras sigue activo. Si preferís el color normal, desactivá **Lanzamiento → Más opciones → Resaltar canalizados**.

### Perfiles

En **Perfiles** podés ver cómo quedarían un rival y un compañero antes de aplicar los cambios. Si querés volver a tu configuración actual más adelante, guardá una copia con `/hms export`.

| Perfil | Qué vas a ver |
|---|---|
| Arena: aliados con marca | Placas completas para rivales y nombres grandes con el color y el icono de clase para tu equipo |
| Arena: placas en ambos | Barras de vida para ambos equipos, con las de aliados en azul y un poco más pequeñas |
| Minimalista | Barras finas para rivales y solo el nombre para tu equipo |
| Campos de batalla | Placas más pequeñas, menos efectos y aliados solo con nombre en campos de batalla |
| Perfil de Hemswork | Clásico WotLK en 128 × 12 con escala de 0,80 |
| Moderno WotLK Style | Marco fino, nivel separado y barra de lanzamiento con borde Refined |

Si tu perfil usaba una forma que se eliminó, pasa a **Clásico WotLK**. Si ya usabas el marco fino original, se conserva la forma moderna.

### Herramientas para arenas

- **Placa y Colores** — Ajustá la posición, la escala, la sombra, el rastro de daño y los colores de clase. Podés elegir entre seis formatos de vida y cambiar la opacidad de las placas que no tenés seleccionadas.
- **Lanzamiento** — Resaltá los hechizos importantes con color, brillo y un icono más grande. Los que no se pueden interrumpir tienen su propio color y el icono en gris.
- **Iconos y Hechizos** — Mostrá el aura de mayor prioridad, ajustá el temporizador y editá hechizos por ID. El orden inicial es inmunidades, control, silencios, raíces, desarmes, defensivos, ofensivos y otros efectos. Los bloqueos de escuela pueden aparecer como silencios.
- **Arena y grupo** — Activá números de arena, cruces de sanador y marcas de clase. Podés dejar a tus aliados solo con nombre según la zona y atenuar las imágenes del mago. Si usás Gladius, también podés mostrar la especialización.
- **Tótems** — Elegí para cada tótem si querés ver el icono, la placa, ambos o ninguno. También podés agrandar los más importantes.
- **Indicadores opcionales** — Activá flechas para el objetivo y el foco, mirá a quién apunta cada rival y destacá beneficios disipables, enemigos con poca vida o fuera de combate. Podés atenuar placas lejanas y ocultar o atenuar ciertos PNJ.

### Comandos

| Comando | Para qué sirve |
|---|---|
| `/hms`, `/plates`, `/hemsworkplates` | Abrí el panel y usá el buscador para ir directo a una opción. |
| `/hms setup`, `/hms asistente` | Volvé a elegir el perfil y el tamaño. |
| `/hms perfil`, `/hms export`, `/hms import` | Abrí la ventana para copiar o pegar un perfil en formato `HMS1:`. |
| `/hms test`, `/hms prueba` | Seleccioná una placa visible para probar los indicadores activos de lanzamiento, perjuicio y sanador durante 8 segundos. También inicia la prueba del GCD. |
| `/hms gcd` | Probá el icono durante 15 segundos con el GCD de arena activado. |
| `/hms restaurar`, `/hms restore` | Recuperá la copia guardada al cambiar la versión del addon. La interfaz se recarga. |
| `/hms reset` | Restablecé los valores de fábrica de inmediato. Exportá primero si querés guardar una copia. |
| `/hms perf`, `/hms perf reset` | Consultá o reiniciá las estadísticas de rendimiento. |

### Ajustes y actualizaciones

El addon guarda tus ajustes en `HemsworkPlatesDB`. Cuando cambia el número de versión, crea una copia en `HemsworkPlatesBackup`. Dos descargas de `main` pueden tener el mismo número de versión, así que conviene exportar el perfil antes de actualizar. El aviso del chat compara tu versión con la de otros jugadores del grupo, banda, campo de batalla o hermandad.

### Límites del cliente

El addon asocia cada placa con una unidad por nombre. Podés ver lanzamientos y auras de rivales de arena, compañeros de grupo, objetivo, foco, unidades bajo el cursor y mascotas que el cliente identifique. Dos unidades con el mismo nombre pueden confundirse. Las demás placas siguen mostrando datos básicos como vida, nombre y nivel.

El seguimiento del GCD de arena usa una lista de hechizos en inglés. Por eso, en un cliente en español puede que algunos hechizos no se reconozcan. El addon activa `ShowClassColorInNameplate` y es compatible con auras que usan `WeakAuras.GetUnitNameplate`.
