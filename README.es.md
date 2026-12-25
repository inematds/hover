# Hover: el Jarvis de código abierto que hace lo mismo que Skydive (kit gratis de INEMA)

[![Hover: el Jarvis de código abierto que hace lo mismo que Skydive](guia/assets/banner-es.jpg)](https://inematds.github.io/hover/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

**Hover** es un asistente de código abierto y gratuito que flota sobre tus aplicaciones. Hablas o escribes, y él encuentra el botón,
verifica la acción y te muestra qué cambió. Es el mismo tipo de agente que **Skydive**, el modo de ChatGPT que controla la Mac y que
cuesta desde 100 dólares al mes. La diferencia es que en Hover tú eliges el cerebro: tu suscripción a ChatGPT
(mediante Codex) o a Claude (mediante Claude Code), una clave de API o un modelo en tu computadora. También conversa por
voz y te permite interrumpirlo. Cuando completa bien una tarea dos veces, guarda los pasos.

Este repositorio incluye:

- **el código de Hover** en la carpeta [`app/`](app/) (versión 0.9.1, del 22/12/2026, licencia MIT, con el aviso de copyright original);
- **el análisis del código en portugués** ([ANALISE.md](ANALISE.md)): cómo decide cada clic, los mecanismos de seguridad, qué datos salen
  de la computadora y los riesgos, con el archivo de origen de cada dato;
- **la comparación** con Skydive y otros 5 proyectos de código abierto del mismo tipo ([COMPARACAO.md](COMPARACAO.md));
- **un kit en Python**, que usa solo la biblioteca estándar y no instala ni ejecuta Hover:

| Comando | Qué hace |
|---|---|
| `comparar` | Hover × Skydive × FreeFall × OpenSky × 3 open-skydive: cuál se ajusta a tus necesidades (sistema, suscripción, voz local…) |
| `montar` | los 5 componentes de Hover (cerebro, decisión de clic, voz, búsqueda, imagen): cuál usar y qué requiere una clave |
| `portao` | las 5 preguntas antes de un clic, para **cualquier** agente: PERMITIR, PREGUNTAR o BLOQUEAR |
| `fluxos` | guarda los pasos de una tarea que se completó bien 2 veces (sin guardar contraseñas) |
| `voz` | prueba de voz que se ejecuta sin tu intervención: un agente hace de usuario y el kit verifica las respuestas esperadas |
| `raiox` | puntuación de 0 a 10 para cualquier repositorio de un agente antes de instalarlo (mide qué tan verificable es) |

> **Leímos** el código de Hover y de los demás proyectos, y ejecutamos el kit. Solo probamos Hover en una computadora real con Windows 11, en pruebas breves con las versiones 0.8.10 y 0.9.1. No probamos Skydive.
> Las cifras de velocidad y costo citadas provienen del propio proyecto, que las midió en una Mac durante un período de prueba.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/hover/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=Qx4TcutqazY

🎬 Vídeo: https://www.youtube.com/watch?v=CH-WsVM771E

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/hover (el README, el ANALISE.md, el COMPARACAO.md y la carpeta kit).
Explícame en términos sencillos qué hace Hover, cómo decide cada clic, qué datos salen de mi computadora,
cuánto cuesta y qué riesgos tiene. No instales nada sin mi permiso. Primero pregúntame qué computadora uso (Mac,
Windows o Linux), si tengo una suscripción a ChatGPT o a Claude, si acepto pagar por una API y si quiero que nada
de lo que aparece en mi pantalla salga de la computadora. Descarga el repositorio en una carpeta mía, ejecuta las pruebas del kit y muéstrame que pasaron.
Ejecuta "python3 -m kit comparar" y "python3 -m kit montar" con mis respuestas y explícame el resultado.
Solo después, si te doy permiso, guíame para instalar Hover (con el instalador o desde la carpeta app/), un paso a la vez, en una cuenta de
prueba de la computadora, en modo Seguridad y con la opción de detenerlo presionando Esc dos veces.
```

## Skydive × Hover

| | Skydive (OpenAI) | Hover |
|---|---|---|
| Precio | plan ChatGPT Pro, desde 100 dólares al mes | aplicación gratuita + la IA que elijas |
| Cerebro | modelo de OpenAI | tu suscripción (Codex o Claude Code), una API o un modelo local |
| Conversación | voz o texto | voz que escucha mientras habla (Fish Audio o Gemini, con pago por uso) |
| Recuerda cómo lo hizo | no | flujos guardados después de 2 ejecuciones correctas |
| Cómo encuentra el botón | modelo propio | lee las etiquetas de la ventana; Decision 2 de Google responde 5 preguntas por clic |
| Instalador firmado | sí | en Mac, sí (desde la versión 0.8.12); en Windows hay instalador, sin firma |
| Sistemas | Mac | Mac (Windows experimental: en nuestra prueba en una computadora real con Windows 11, solo hizo clic y escribió después de aplicar nuestra corrección, que está en app/; en Linux solo hay una vista previa en Hyprland que tienes que activar) |

## Hover × los demás proyectos de código abierto (revisados el 20/12/2026; Hover, el 22/12/2026)

`python3 -m kit comparar --tabela`

```text
Projeto                       Mac  Windows  Linux    Assinatura    Voz duplex  Voz local  Fluxos  MCP  Nota
Skydive (OpenAI, oficial)     sim  não      não      chatgpt-pro   não         não        não     não  -
Hover                         sim  parcial  parcial  codex+claude  sim         não        sim     sim  8/10
FreeFall                      sim  parcial  parcial  codex         sim         sim        sim     sim  8/10
OpenSky                       sim  sim      sim      codex         não         sim        sim     não  9/10
open-skydive (Anil-matcha)    sim  parcial  parcial  codex+claude  não         sim        sim     sim  9/10
open-skydive (Valen-Team)     sim  parcial  sim      codex         não         sim        não     sim  7/10
open-skydive (Steelman-Labs)  sim  não      não      não           não         sim        não     não  9/10
```

La puntuación sale de la radiografía del kit: mide si puedes **verificar** el código (código real, licencia, pruebas, mecanismos de seguridad y destino de
los datos), no si el programa es seguro. «Fluxos» = memoria o flujos guardados. Datos y fuentes: [COMPARACAO.md](COMPARACAO.md).

**Solo Hover tiene:** búsqueda web mediante Firecrawl, imágenes en Studio, Gmail y Google Calendar, bloqueo de ventanas de incógnito
activado de forma predeterminada y una extensión de navegador que busca texto oculto con instrucciones para la IA.
**Hover no tiene:** transcripción de voz en la propia computadora, un instalador firmado en Windows ni control en Linux fuera de Hyprland.

## Qué cambió de la 0.8.10 a la 0.9.1

La carpeta `app/` se actualizó el 22/12/2026 con 61 cambios del proyecto original. Esto es lo que cambia para ti:

- **Instalador listo para usar** en Mac (firmado, según el proyecto) y Windows (sin firma).
- **Controles de detención:** usar la opción de detener o presionar Esc dos veces también cancela la solicitud mientras Hover está tomando una decisión. Si algo lo interrumpe después de que das tu aprobación, espera y vuelve a comprobar el objetivo.
- **Windows:** solo abre los programas que reconoce y no toma capturas de pantalla cuando no puede leer toda la ventana.
- **Linux:** hace clic en Hyprland mediante una función preliminar que tienes que activar.
- **Voz:** prueba de micrófono antes de la llamada y botón que mantienes presionado para hablar (tienes que activar **Start calls muted**).
- **Celular:** puedes pedir un clic desde el teléfono y aprobarlo en la computadora (función preliminar).
- **Lo que sigue igual en el código:** 45 segundos para aprobar, Esc dos veces en un máximo de 480 ms, 12 pasos por tarea y los mismos puntajes mínimos para las 5 preguntas.

## Qué tiene este repositorio que no tiene el proyecto original

La carpeta `app/` contiene el código del proyecto original, con dos correcciones nuestras para Windows y tres ajustes pequeños: una clave de prueba ficticia que se genera en el momento, el README sin los enlaces a tres documentos que no copiamos y la exclusión de esos documentos. Estos son nuestros aportes:

- **Dos correcciones para Windows**, en `app/src-rust/src/platform/windows.rs`: esperar a que termine el cambio de ventana en vez de abandonar la acción (sin este cambio, en nuestra prueba no hizo clic ni escribió en otro programa) y reconocer el área de texto del Bloc de notas de Windows 11.
- **Una prueba de la app en una computadora real con Windows 11**, con suscripción a ChatGPT, conversación, clics, escritura, tarjeta de aprobación y controles de pausa y detención. El registro de pruebas del proyecto todavía indica que el uso general en Windows está pendiente de prueba. Solo documenta una prueba con ventanas de prueba.
- **Un problema que el proyecto no registra:** la solicitud en portugués no se convirtió en una acción ("abra o Bloco de Notas" solo devolvió instrucciones). En el código de la 0.9.1 no encontramos ninguna regla en portugués.
- **El kit en Python**, que sirve para cualquier agente: la comparación de 7 proyectos, las 5 preguntas antes de hacer clic, la puntuación de 0 a 10 del repositorio y las respuestas esperadas de la prueba de voz.
- **El análisis del código con archivo y línea**, incluso donde la documentación del proyecto y el código no coinciden.
- **Los pasos para probarlo en una computadora con Windows por la red**, y todo en portugués, inglés y español.

**En qué va adelante el proyecto original:** instaladores, control en Linux, uso desde el celular, voz y pruebas automáticas de la app con cada cambio.

## Cuánto cuesta

La guía, el kit y el código de Hover son gratis. Para usar Hover, eliges la IA: la suscripción a ChatGPT o Claude que ya tienes, una clave de API, que puede tener cobro por uso, o un modelo en tu computadora. La voz y la búsqueda son opcionales y se pagan por uso: revisa el precio en el sitio oficial.

- **🧠 IA:** Explicar el kit y guiar la instalación. En Hover, la IA planifica y escribe cada pedido. Con la suscripción, todo eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Las seis herramientas del kit y las pruebas se ejecutan en tu computadora, sin IA y sin internet. El programa de Hover también es gratis.
- **🔌 Servicio externo:** Opcionales, con tu propia clave: Google (clics, voz e imagen), Fish Audio (voz), Firecrawl (búsqueda) y otras API de IA. Pueden tener cobro por uso.

## Qué incluye el kit

Este kit te ayuda a entender cómo funciona Hover por dentro, compararlo con Skydive y otros 5 proyectos abiertos y decidir, antes de instalarlo, si te sirve para lo que necesitas. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Análisis de Hover en portugués](ANALISE.md)**: explica cómo decide dónde hacer clic, qué frenos tiene, qué información sale de tu computadora y qué riesgos hay. Indica de qué archivo del código sale cada dato.
- **[Comparador de proyectos](kit/comparar.py)**: muestra cuáles de los 7 proyectos son compatibles con tu sistema y tu suscripción, cuáles hacen lo que necesitas y qué le falta a cada uno.
- **[Armador de componentes](kit/montar.py)**: indica qué usar para el cerebro, el clic, la voz, la búsqueda y la imagen, cómo se cobra cada componente y qué información sale de tu computadora.
- **[Filtro de las 5 preguntas](kit/portao.py)**: revisa la descripción de una acción del agente y responde con una de tres opciones: permitir, preguntar o bloquear. Sirve como freno adicional, con alcance limitado.
- **[Flujos guardados](kit/fluxos.py)**: guarda los pasos de una tarea tras 2 ejecuciones correctas y rechaza los que parecen contener una contraseña, una clave o un número de tarjeta.
- **[Prueba de voz](kit/testevoz.py)**: incluye 5 frases de prueba y revisa el registro de la conversación de tu agente para comprobar qué funcionó y qué falló.
- **[Rayos X del repositorio](kit/raiox.py)**: puntúa del 0 al 10 el código de un agente que ya descargaste. La puntuación mide qué tan fácil es verificar el código y se limita a ese criterio.

**Qué más incluye**

- **[Código de Hover](app/)**: incluye una copia del código abierto de Hover con licencia MIT y dos correcciones que hicimos para Windows. El kit no instala Hover.
- **[Comparación detallada (en portugués)](COMPARACAO.md)**: muestra, proyecto por proyecto, lo que encontramos en el código de Hover y de otros 5 proyectos abiertos, con un punto fuerte y un punto débil de cada uno.
- **[Playbook con una instrucción lista para usar (en portugués)](PLAYBOOK.md)**: te enseña a armar el kit en 9 pasos desde una carpeta vacía e incluye un texto para pegar en Claude Code o Codex.
- **[Ejemplos listos para usar](exemplos/)**: incluye una compra, una página con una orden oculta para la IA y un registro de voz para que veas cómo responde el kit.
- **[Pruebas del kit](tests/)**: comprueba con 66 pruebas automatizadas si las herramientas del kit siguen las reglas. Las pruebas cubren solo las herramientas del kit.

## El proceso, de principio a fin (9 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = tu IA trabajando por ti

| # | Paso | Comando / qué sucede | Quién |
|---|---|---|---|
| 1 | Descargar | `git clone https://github.com/inematds/hover && cd hover` | 🤖 |
| 2 | Probar el kit | `python3 -m unittest discover -s tests -t .` → `Ran 66 tests … OK` | ⚙️ |
| 3 | Leer el análisis | [ANALISE.md](ANALISE.md): clics, mecanismos de seguridad, qué datos salen y riesgos | 🧠 |
| 4 | Comparar | `python3 -m kit comparar --sistema mac --assinatura claude` (o `--sistema linux`, `--quero voz_local,mcp`) | ⚙️ |
| 5 | Combinar los componentes | `python3 -m kit montar --assinatura claude` (o `--google --fish --firecrawl`, `--local --privado`) | ⚙️ |
| 6 | Radiografía | `python3 -m kit raiox app` → puntuación de 0 a 10 y los puntos que conviene revisar | ⚙️ |
| 7 | Control de acciones en cualquier agente | `python3 -m kit portao exemplos/acao-pagar.json` → `PERGUNTAR` (código de salida 1; 3 = bloquear) | ⚙️ |
| 8 | Prueba de voz | `python3 -m kit voz roteiro` (diálogos) → tu agente ejecuta la prueba → `python3 -m kit voz conferir registro.json` | 🤖 + ⚙️ |
| 9 | Instalar y usar (mejor en Mac) | instalador del proyecto original o `cd app && npm ci --ignore-scripts && npm run dev`, en una cuenta de prueba, en modo Seguridad, con Esc dos veces para detenerlo | 🧠 |

---

## Instalar Hover en cada sistema

Hay dos opciones. **Instalador listo para usar** (Mac y Windows): descárgalo en la [página de versiones del proyecto original](https://github.com/promptadvisers/hover/releases/latest). **Compilar el código** de la carpeta `app/`: la primera compilación tarda de 5 a 10 minutos y ocupa unos 4 GB. En Linux es la única opción y **en Windows es la que recomendamos**, porque el instalador oficial de la versión 0.9.1 no incluye nuestra corrección. Los pasos de abajo se basan en la documentación y el código de Hover 0.9.1. **Solo probamos Hover en una computadora real con Windows 11, en pruebas breves los días 20 y 22 de diciembre de 2026, siempre compilando el código (resultado abajo). No lo probamos en Mac ni en Linux.** Usa una cuenta de prueba en tu equipo y mantén cerrados el correo y cualquier sesión de banca en línea.

| Instalador de la versión 0.9.1 | Firma del fabricante | Qué verificamos el 22/12/2026 |
|---|---|---|
| Mac (`Hover-macOS.dmg`) | el proyecto indica que está firmado y aprobado por Apple | el archivo coincide con el código de verificación publicado (SHA-256) y con la certificación de procedencia de GitHub |
| Windows (`x64-setup.exe` y `arm64-setup.exe`) | no tiene firma: Windows puede mostrar un aviso de "editor desconocido" o bloquearlo | ambos coinciden con sus códigos SHA-256 y con la certificación de GitHub |

No abrimos ni instalamos esos archivos. Para verificar tu descarga, sigue las instrucciones de [app/docs/RELEASES.md](app/docs/RELEASES.md). Si Windows bloquea el instalador, deja la protección activada y compila desde el código fuente.

| | Mac (14 o posterior) | Windows 10 y 11 | Linux |
|---|---|---|---|
| Hace clic y escribe en otras apps | sí | En nuestra prueba, solo funcionó con la corrección que está en `app/`. La versión original falló en los 6 intentos. | solo en Hyprland, mediante una función preliminar que tienes que activar. El proyecto la probó con ventanas de prueba |
| Se pausa al mover el mouse y se detiene al presionar Esc dos veces | sí | sí en nuestra prueba, con mouse y teclado simulados | solo en la versión preliminar para Hyprland, sin verificar con un teclado y un mouse reales |
| Chat, búsqueda, Studio, puente MCP | sí | El chat funcionó en nuestra prueba. Nadie verificó la búsqueda, Studio ni el puente MCP | se espera que funcione, sin verificar |
| Dónde guarda las claves | Keychain | Administrador de credenciales | solo en una variable de entorno o en `~/.env` |

**Para compilar en cualquier sistema** necesitas Node.js 24 o posterior y Rust 1.95 o posterior (instala Rust con `rustup`).

### Mac

**Con el instalador:** abre `Hover-macOS.dmg`, arrastra Hover a Aplicaciones y continúa con los permisos (paso 4). El permiso se concede a Hover.

**Desde el código fuente:**

1. En Terminal, ejecuta `xcode-select --install` para instalar las herramientas de compilación de Apple.
2. Instala Node.js 24+ (desde el sitio de Node o con `brew install node`) y Rust (`curl https://sh.rustup.rs -sSf | sh`).
3. Descarga y ejecuta el código:
   ```sh
   git clone https://github.com/inematds/hover && cd hover/app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
4. En **Configuración del Sistema > Privacidad y seguridad**, concede los permisos de **Accesibilidad** y **Monitoreo de entrada** (para hacer clic y escribir), **Grabación de pantalla** (para tomar capturas) y **Micrófono** (para usar la voz). Cuando ejecutas Hover desde el código, estos permisos se asignan a la app **Terminal** desde la que lo abriste.
5. ¿Quieres una app instalada que conserve los permisos entre compilaciones? Ejecuta `python3 scripts/macos-signing.py init` y luego `scripts/build-macos-app.sh`.

### Windows (experimental)

**Con el instalador:** consulta el tipo de procesador en Configuración > Sistema > Acerca de. Si tienes Intel o AMD, usa `x64`. Si tienes Snapdragon, usa `arm64`. Ejecuta el instalador y abre Hover desde el menú Inicio.

**Desde el código:**

1. Instala **Visual Studio Build Tools** con «Desarrollo para el escritorio con C++» (incluye MSVC y Windows SDK). Windows 11 ya incluye **WebView2**. En Windows 10, instálalo desde el sitio de Microsoft.
2. Instala Node.js 24+ y Rust (`rustup-init.exe` del sitio de Rust).
3. Ejecuta estos comandos en PowerShell:
   ```powershell
   git clone https://github.com/inematds/hover; cd hover\app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
   En PowerShell, si la política de ejecución de scripts bloquea npm, usa npm.cmd en lugar de npm.
4. A diferencia de Mac, no hay que otorgar permisos. Algunas funciones están desactivadas en Windows: operaciones por lotes en pestañas, control de monitores, comandos de ventana y comandos del sistema. Desde la versión 0.9.0, Hover solo abre en Windows los programas que reconoce. Si no abre un programa, ábrelo tú y vuelve a hacer la solicitud.
5. Para generar un instalador sin firma (SmartScreen mostrará un aviso), ejecuta `npm run bundle -- --bundles nsis,msi --target x86_64-pc-windows-msvc --ci`.

**Nuestra prueba en una computadora real con Windows 11 (22/12/2026, versión 0.9.1).** Usamos una cuenta de prueba, el modo Seguridad y Codex como motor mediante la suscripción a ChatGPT, todo en una sola computadora. Hicimos una primera prueba el 20/12 con la versión 0.8.10.

- Compiló con Node 24, Rust 1.100 y Visual Studio Build Tools 2022. En PowerShell, la política de ejecución de scripts bloqueó npm. Usar npm.cmd resolvió el problema. Ctrl + Alt + Espacio abrió la barra con Codex y el modo Seguridad (Safety) ya activado, y Hover respondió preguntas.
- **En la versión original, Hover no pudo actuar en otro programa:** en los 6 intentos de hacer clic o escribir, se detuvo con el mensaje "El identificador de la ventana no es válido". Al cambiar de ventana, Windows se queda cerca de un milisegundo sin una ventana activa, y Hover abandonaba la acción en ese instante. Abrir el Bloc de notas ("Open Notepad") funcionó.
- **Con nuestra corrección, Hover sí pudo actuar:** hizo clic en el botón solicitado, escribió "hello" en un campo y en el Bloc de notas, y completó una tarea de 3 clics en el orden indicado. Siempre pidió aprobación para escribir y también la pidió para uno de los clics.
- **Los controles de pausa y detención funcionaron:** presionar Esc dos veces detuvo la tarea mientras Hover decidía qué hacer, con la tarjeta abierta y en medio de los 3 clics. Mover el mouse puso la tarea en pausa y el botón Resume la reanudó. Con la tarjeta abierta, mover el mouse no pone la tarea en pausa. Un programa simuló el uso del mouse y el teclado.
- **Lo que no funcionó:** la solicitud en portugués ("escreva ola no Bloco de Notas") solo devuelve instrucciones. Tampoco logró escribir la lista del 1 al 40 en el Bloc de notas. En un intento, devolvió el texto para que lo copiaras. En el otro, rechazó el texto de varias líneas. Haz la solicitud en inglés y empieza por el verbo: "type hello in Notepad".
- Con nuestra corrección aplicada, pasaron las 327 pruebas en Rust del proyecto y su prueba con ventanas en Windows. La barra de Hover no aparece en las capturas de pantalla, salvo si se usa HOVER_ALLOW_CAPTURE=1.

### Linux (versión preliminar con clics solo en Hyprland)

1. En Ubuntu o Debian, ejecuta:
   ```sh
   sudo apt-get install -y build-essential pkg-config file curl \
     libwebkit2gtk-4.1-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev libxdo-dev patchelf xdg-utils \
     grim at-spi2-core
   ```
   Para Fedora y Arch, consulta la lista en [app/docs/LINUX.md](app/docs/LINUX.md).
2. Instala Node.js 24+ y Rust. Luego ejecuta los mismos comandos `git clone`, `npm ci` y `npm run dev`.
3. En Linux deberían funcionar la conversación con el modelo, la memoria, la búsqueda, Studio y el puente MCP, aunque todavía no se ha comprobado. El atajo global solo funciona en X11 (no en Wayland).
4. **Para que Hover haga clic y escriba:** usa Hyprland 0.55 o una versión posterior e inicia Hover con `HOVER_HYPRLAND_CONTROL=1 npm run dev`. El proyecto solo hizo pruebas con ventanas de prueba, así que usa una sesión separada. En los demás entornos, Hover no puede leer ni controlar otras ventanas.

**Para verificar qué detecta Hover** sin abrir la app, ejecuta `cargo run --manifest-path src-rust/Cargo.toml --bin reflexdesk -- doctor` en la carpeta `app/`. El comando lista los modelos, las claves y los servidores locales que encontró.

## Usar Hover

1. **Conecta un modelo.** Abre **Console > Connections > Execution** y elige una opción:
   - **Codex CLI** (cuenta de ChatGPT) o **Claude Code** (cuenta de Claude). Hover usa tu suscripción a través del programa oficial instalado en tu equipo, con la sesión iniciada. Hover desactiva las herramientas de estos programas en cada llamada.
   - **Clave de API** de OpenAI, Anthropic, Google u OpenRouter, o un modelo local (Ollama, LM Studio). Los modelos locales pequeños tienen dificultades para planificar.
   - **Device only** mantiene las solicitudes al modelo en tu equipo.
2. **Abre la barra.** En Mac, presiona <kbd>Option</kbd> + <kbd>Espacio</kbd>. En Windows y Linux, presiona <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Espacio</kbd>. Si otro programa ya usa el atajo, cámbialo con `HOVER_SHORTCUT="Ctrl+Shift+H"` o haz clic en el ícono de la barra de menús (en Windows, la bandeja del sistema).
3. **Primera solicitud:** Para tu primera solicitud, usa el modo Seguridad (Safety en la app). En Mac, pide "Open Notes" y luego "type hello" (haz la solicitud en inglés: en nuestra prueba, la solicitud en portugués no se convirtió en una acción). En Windows, empieza con una pregunta y luego pide "type hello in Notepad". En Linux, haz solo una pregunta por escrito. Antes de enviar, comprar, eliminar o cambiar el acceso, aparece una tarjeta y tienes 45 segundos para aprobar o cancelar la acción.
4. **Controles de pausa y detención (en Mac, según el proyecto; en Windows, probamos el mouse y la tecla Esc con entradas simuladas y con nuestra corrección; en Linux, solo en la versión preliminar de Hyprland):** mover el mouse o escribir pone en pausa a Hover. Presionar Esc dos veces seguidas rápidamente detiene la tarea. Desde la versión 0.9.0, el botón de detener y la opción de presionar Esc dos veces también funcionan mientras Hover decide qué hacer. Si Hover se pone en pausa después de que apruebes la acción, elige Resume dentro de los 45 segundos. Hover vuelve a verificar el objetivo antes de actuar. Las ventanas de incógnito están bloqueadas de forma predeterminada, pero puedes desactivar ese bloqueo. El administrador de contraseñas y el campo de contraseña están siempre bloqueados.
5. **Haz tareas más complejas en Console.** Puedes buscar en la web (requiere una clave de Firecrawl), exportar una tabla o generar una imagen en Studio (requiere una clave de Google AI Studio).
6. **Usa la voz si quieres.** Puedes usar Fish Audio (con una clave de Fish) o Gemini Live (con una clave de Google). Sin clave, puedes seguir usando Hover por texto.
   Usa audífonos. Antes de la llamada, puedes probar el micrófono. Para usar el botón que mantienes presionado
   para hablar (**Hold to talk**), activa primero **Start calls muted** en **Connections > Voice** y guarda el cambio. Si no lo haces,
   la llamada empieza con el micrófono activado.
7. **Guarda un flujo.** Después de completar con éxito una tarea dos veces, Hover te ofrece guardarla («Guarda este flujo como Titulares del día»). Hover te guía en los pasos siguientes y requiere tu aprobación para cada acción que la necesite. Aún no se ha medido si esto ahorra tiempo.
8. **Conecta tu agente a Hover (opcional).** **Connections > Integrations > Local bridge > Start bridge** conecta Claude Code, Codex o VS Code con las herramientas de Hover. Cada acción en pantalla que soliciten requiere tu aprobación.
   Hay una opción que viene desactivada y permite omitir la tarjeta en los pasos de rutina del modo YOLO. Déjala desactivada.
9. **Celular (versión preliminar, opcional):** a través de Tailscale, puedes pedir desde el celular que Hover haga clic en un botón y aprobar la acción en la computadora. El
   celular no puede ver la pantalla ni aprobar acciones. El proyecto todavía no lo ha probado con un dispositivo real.

**La clave de Google** (`GOOGLE_API_KEY`) activa la Decisión 2 (la verificación de cada clic), la voz de Gemini y las imágenes. Iniciar sesión con Google desde Antigravity (`agy login`) solo conecta el agente de Antigravity con las herramientas de Hover.

**Para desinstalar**, borra la carpeta y los datos. En Mac, borra `~/Library/Application Support/ReflexDesk` y los elementos `app.reflexdesk.desktop` de Keychain. En Windows, borra `%LOCALAPPDATA%\ReflexDesk` y las credenciales `app.reflexdesk.desktop/` del Administrador de credenciales.

---

## Probar Hover en Windows a través de la red (SSH)

Para quienes quieren que su agente (Claude Code o Codex, ejecutándose en otra computadora) instale y pruebe Hover
en Windows. El control de Windows es experimental y nuestra prueba solo verificó una parte. Usa una máquina y una cuenta
separadas.

**Un detalle que cambia cómo hacer la prueba:** un programa iniciado por SSH se ejecuta en una sesión sin pantalla.
Hover necesita ver el escritorio, así que, si lo inicias directamente por SSH, no puede verlo ni hacer clic. Usa SSH
para instalar, compilar y leer los registros. Para ejecutar Hover, ábrelo en la sesión iniciada desde la pantalla,
por ejemplo, con una tarea programada (`schtasks /create ... /it` y `schtasks /run`), y revisa qué pasó con capturas
de pantalla.

**Red:** usa una red privada entre las máquinas (Tailscale, ZeroTier o la red de tu casa). No expongas el puerto 22
a Internet.

1. **Cuenta de prueba.** Configuración > Cuentas > Otros usuarios > Agregar cuenta > «No tengo la información de
   inicio de sesión de esta persona» > «Agregar un usuario sin cuenta Microsoft». Elige un nombre (aquí,
   `<usuario-teste>`) y una contraseña. Luego, en Otros usuarios, cambia el tipo de cuenta a **Administrador**
   (la instalación de Node, Rust y Build Tools lo requiere). No accedas a tu banco ni a tu correo electrónico
   desde esa cuenta.
2. **PowerShell como administrador.** Haz clic derecho en el menú Inicio > Terminal (Administrador).
3. **Activar el servidor SSH:**
   ```powershell
   Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
   Start-Service sshd
   Set-Service sshd -StartupType Automatic
   New-ItemProperty -Path "HKLM:\SOFTWARE\OpenSSH" -Name DefaultShell -Value "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -PropertyType String -Force
   Get-NetFirewallRule -Name OpenSSH-Server-In-TCP | Select Enabled, Profile
   ```
   Debería aparecer `Enabled: True`. Si la regla no existe:
   `New-NetFirewallRule -Name OpenSSH-Server-In-TCP -DisplayName "OpenSSH" -Protocol TCP -LocalPort 22 -Action Allow`
4. **Obtener la clave pública** en la computadora desde la que se conectará el agente: `cat ~/.ssh/id_ed25519.pub`
   (una línea que empieza con `ssh-ed25519`). Si no existe, créala con `ssh-keygen -t ed25519`. Comparte solo el
   archivo `.pub` y mantén la clave privada en esa computadora.
5. **Registrar la clave en Windows** (para una cuenta de administrador, SSH lee las claves de este archivo en lugar
   de buscarlas en la carpeta del usuario):
   ```powershell
   $k = 'PEGA-LA-LINEA-ssh-ed25519-AQUI'
   Add-Content -Path C:\ProgramData\ssh\administrators_authorized_keys -Value $k
   icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
   Restart-Service sshd
   ```
6. **Preparar la máquina.** Déjala conectada a la corriente, con la suspensión desactivada
   (`powercfg /change standby-timeout-ac 0`), la red privada activa y **la sesión de la cuenta de prueba iniciada
   desde la pantalla**. Hover se ejecuta en el escritorio de esa sesión.
7. **Conectarse y probar.** Desde la otra computadora: `ssh <usuario-teste>@<ip-da-maquina>`. Instala lo que se
   indica en [Windows (experimental)](#windows-experimental), compila, inicia Codex o Claude Code (tú debes iniciar
   sesión desde la pantalla) y empieza en el modo Seguridad: haz una pregunta por escrito y luego abre una aplicación
   y escribe en ella. Prueba los controles de detención: presiona Esc dos veces y mueve el mouse. Fuera de esa
   comprobación, evita usar el mouse de esa máquina durante la prueba, porque moverlo pone en pausa Hover.
8. **Desactivar el servidor al terminar.** En PowerShell como administrador:
   `Stop-Service sshd; Set-Service sshd -StartupType Disabled`. Borra la línea de la clave en
   `C:\ProgramData\ssh\administrators_authorized_keys` y, si quieres, elimina la cuenta de prueba.


Consejos de nuestra prueba. Hover solo puede ver la pantalla si la sesión de la cuenta de prueba está visible y desbloqueada (la pantalla de bloqueo produce una captura negra). Cuando una ventana de Escritorio remoto tiene el foco, recibe todas las pulsaciones, incluido el atajo de Hover. Cambia el foco a otra ventana antes de usarlo. Para verificar con una captura de pantalla, abre Hover con HOVER_ALLOW_CAPTURE=1. Los programas instalados por otra cuenta (como el npm global) pueden no estar en el PATH de la cuenta de prueba.

---

## Instalación técnica

Solo necesitas **Python 3.10+**. El kit no tiene dependencias ni descarga nada.

```bash
git clone https://github.com/inematds/hover && cd hover
python3 -m unittest discover -s tests -t .
python3 -m kit comparar --tabela
python3 -m kit montar --assinatura codex
python3 -m kit portao exemplos/acao-injecao.json      # BLOQUEAR: texto oculto con instrucciones
python3 -m kit fluxos /tmp/fluxos.json registrar "abrir as manchetes do dia" "abrir o site" "!fechar o cookie" "abrir 5 manchetes"
python3 -m kit voz conferir exemplos/registro-voz.json
python3 -m kit raiox app
```

Para el **control de acciones**, la acción se describe en un JSON con `pedido`, `alvo` (etiqueta del botón), `candidatos` (etiquetas que coinciden),
`texto_pagina`, `janela`, `anterior_ok`, `modo` (`seguranca` o `yolo`) y `origem` (`voce` o `externo`). Las reglas
simples no detectan todos los casos: este control es una medida de seguridad adicional, no una garantía.

Para **compilar Hover** (carpeta `app/`): Node.js 24+, Rust 1.95+ y, en Mac, las herramientas de línea de comandos de
Xcode. La primera vez tarda entre 5 y 10 minutos y ocupa unos 4 GB. Instrucciones completas en [app/README.md](app/README.md).

## Estructura

```text
hover/
├── app/              código de Hover 0.9.1 (MIT, copyright original en app/LICENSE)
├── kit/              comparar, montar, portao, fluxos, testevoz, raiox (Python puro)
├── tests/            66 pruebas
├── exemplos/         acciones y registro de voz de ejemplo
├── ANALISE.md        explicación del código de Hover, con fuentes
├── COMPARACAO.md     Hover × 5 proyectos de código abierto, punto por punto
├── PLAYBOOK.md       de una carpeta vacía a un kit en funcionamiento
└── guia/             página de presentación + guía PT/EN/ES (GitHub Pages)
```

## Licencia

Kit, análisis y guía: MIT (INEMA). La carpeta `app/` se rige por su propia licencia MIT, con el aviso de copyright original
en [app/LICENSE](app/LICENSE).