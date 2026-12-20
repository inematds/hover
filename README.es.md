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

- **el código de Hover** en la carpeta [`app/`](app/) (versión 0.8.10, licencia MIT, con el aviso de copyright original);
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

> **Leímos** el código de Hover y de los demás proyectos, y ejecutamos el kit. **No probamos** Hover ni Skydive en una computadora.
> Las cifras de velocidad y costo citadas provienen del propio proyecto, que las midió en una Mac durante un período de prueba.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/hover/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=Qx4TcutqazY

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/hover (el README, el ANALISE.md, el COMPARACAO.md y la carpeta kit).
Explícame en términos sencillos qué hace Hover, cómo decide cada clic, qué datos salen de mi computadora,
cuánto cuesta y qué riesgos tiene. No instales nada sin mi permiso. Primero pregúntame qué computadora uso (Mac,
Windows o Linux), si tengo una suscripción a ChatGPT o a Claude, si acepto pagar por una API y si quiero que nada
de lo que aparece en mi pantalla salga de la computadora. Descarga el repositorio en una carpeta mía, ejecuta las pruebas del kit y muéstrame que pasaron.
Ejecuta "python3 -m kit comparar" y "python3 -m kit montar" con mis respuestas y explícame el resultado.
Solo después, si te doy permiso, guíame para compilar Hover desde la carpeta app/, un paso a la vez, en una cuenta de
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
| Instalador firmado | sí | no: tú compilas el código |
| Sistemas | Mac | Mac (Windows experimental: en nuestra prueba en una computadora con Windows 11, conversó, abrió el Bloc de notas y pidió aprobación para hacer clic; en Linux no hace clic) |

## Hover × los demás proyectos de código abierto (revisados el 20/12/2026)

`python3 -m kit comparar --tabela`

```text
Projeto                       Mac  Windows  Linux    Assinatura    Voz duplex  Voz local  Fluxos  MCP  Nota
Skydive (OpenAI, oficial)     sim  não      não      chatgpt-pro   não         não        não     não  -
Hover                         sim  parcial  não      codex+claude  sim         não        sim     sim  8/10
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
**Hover no tiene:** transcripción de voz en la propia computadora, un instalador listo para usar ni control en Linux.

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
| 9 | Compilar y usar (solo en Mac) | `cd app && npm ci --ignore-scripts && npm run dev`, en una cuenta de prueba, en modo Seguridad, con Esc dos veces para detenerlo | 🧠 |

---

## Instalar Hover en cada sistema

Hover no tiene un instalador listo para usar. Debes compilar el código de la carpeta `app/`. La primera compilación tarda de 5 a 10 minutos y ocupa unos 4 GB. Los pasos de abajo se basan en la documentación y el código de Hover 0.8.10. **Solo probamos Hover en una computadora con Windows 11, en una prueba breve el 20/12/2026 (resultado abajo). No lo probamos en Mac ni en Linux.** Usa una cuenta de prueba en tu equipo y mantén cerrados el correo y cualquier sesión de banca en línea.

| | Mac (14 o posterior) | Windows 10 y 11 | Linux |
|---|---|---|---|
| Hace clic y escribe en otras apps | sí | En nuestra prueba, abrió el Bloc de notas y pidió aprobación para hacer clic. Una tarea más larga no se ejecutó. | no |
| Se pausa al mover el mouse y se detiene al presionar Esc dos veces | sí | El código está listo. En nuestra prueba no pudimos medir su funcionamiento. | no |
| Chat, búsqueda, Studio, puente MCP | sí | El chat funcionó en nuestra prueba. Nadie verificó la búsqueda, Studio ni el puente MCP | se espera que funcione, sin verificar |
| Dónde guarda las claves | Keychain | Administrador de credenciales | solo en una variable de entorno o en `~/.env` |

**En todos los sistemas** necesitas Node.js 24 o posterior y Rust 1.95 o posterior (instala Rust con `rustup`).

### Mac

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

1. Instala **Visual Studio Build Tools** con «Desarrollo para el escritorio con C++» (incluye MSVC y Windows SDK). Windows 11 ya incluye **WebView2**. En Windows 10, instálalo desde el sitio de Microsoft.
2. Instala Node.js 24+ y Rust (`rustup-init.exe` del sitio de Rust).
3. Ejecuta estos comandos en PowerShell:
   ```powershell
   git clone https://github.com/inematds/hover; cd hover\app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
   En PowerShell, si la política de ejecución de scripts bloquea npm, usa npm.cmd en lugar de npm.
4. A diferencia de Mac, no hay que otorgar permisos. Algunas funciones están desactivadas en Windows: operaciones por lotes en pestañas, control de monitores, comandos de ventana y comandos del sistema.
5. Para generar un instalador sin firma (SmartScreen mostrará un aviso), ejecuta `npm run bundle -- --bundles nsis,msi --target x86_64-pc-windows-msvc --ci`.

**Nuestra prueba en una computadora con Windows 11 (20/12/2026).** Usamos una cuenta de prueba, el modo Seguridad y Codex como motor mediante la suscripción a ChatGPT. Esto es lo que mostraron las capturas de pantalla:

- Compiló con Node 24, Rust 1.100 y Visual Studio Build Tools 2022. En PowerShell, la política de ejecución de scripts bloqueó npm. Usar npm.cmd resolvió el problema.
- Ctrl + Alt + Espacio abrió la barra con Codex y el modo Seguridad (Safety) ya activado. Respondió preguntas: "what is 2 + 2?" → "2 + 2 = 4."
- "Open Notepad" abrió el Bloc de notas. Al hacer la misma solicitud en portugués ("abra o Bloco de Notas"), solo devolvió instrucciones para hacerlo.
- "type hello in Notepad" mostró la tarjeta de aprobación (objetivo: el botón de nueva pestaña del Bloc de notas, riesgo del 20 %). No dimos la aprobación y la solicitud expiró sin que Hover actuara.
- Una tarea más larga (los números del 1 al 40) solo devolvió texto. Por eso no pudimos medir la pausa al mover el mouse ni la respuesta al presionar Esc dos veces.
- La barra de Hover no aparece en las capturas de pantalla, salvo si se usa HOVER_ALLOW_CAPTURE=1.

### Linux (versión preliminar sin clics)

1. En Ubuntu o Debian, ejecuta:
   ```sh
   sudo apt-get install -y build-essential pkg-config file curl \
     libwebkit2gtk-4.1-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev libxdo-dev patchelf xdg-utils
   ```
   Para Fedora y Arch, consulta la lista en [app/docs/LINUX.md](app/docs/LINUX.md).
2. Instala Node.js 24+ y Rust. Luego ejecuta los mismos comandos `git clone`, `npm ci` y `npm run dev`.
3. En Linux deberían funcionar la conversación con el modelo, la memoria, la búsqueda, Studio y el puente MCP, aunque todavía no se ha comprobado. Hover no puede leer ni controlar otras ventanas, y el atajo global solo funciona en X11 (no en Wayland).

**Para verificar qué detecta Hover** sin abrir la app, ejecuta `cargo run --manifest-path src-rust/Cargo.toml --bin reflexdesk -- doctor` en la carpeta `app/`. El comando lista los modelos, las claves y los servidores locales que encontró.

## Usar Hover

1. **Conecta un modelo.** Abre **Console > Connections > Execution** y elige una opción:
   - **Codex CLI** (cuenta de ChatGPT) o **Claude Code** (cuenta de Claude). Hover usa tu suscripción a través del programa oficial instalado en tu equipo, con la sesión iniciada. Hover desactiva las herramientas de estos programas en cada llamada.
   - **Clave de API** de OpenAI, Anthropic, Google u OpenRouter, o un modelo local (Ollama, LM Studio). Los modelos locales pequeños tienen dificultades para planificar.
   - **Device only** mantiene las solicitudes al modelo en tu equipo.
2. **Abre la barra.** En Mac, presiona <kbd>Option</kbd> + <kbd>Espacio</kbd>. En Windows y Linux, presiona <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Espacio</kbd>. Si otro programa ya usa el atajo, cámbialo con `HOVER_SHORTCUT="Ctrl+Shift+H"` o haz clic en el ícono de la barra de menús (en Windows, la bandeja del sistema).
3. **Primera solicitud:** Para tu primera solicitud, usa el modo Seguridad (Safety en la app). En Mac, pide "Open Notes" y luego "escribe hola". En Windows y Linux, empieza con una pregunta por escrito. Antes de enviar, comprar, eliminar o cambiar el acceso, aparece una tarjeta y tienes 45 segundos para aprobar o cancelar la acción.
4. **Controles de pausa y detención (disponibles en Mac, con código sin verificar en Windows y ausentes en Linux):** mover el mouse o escribir pone en pausa a Hover. Presionar Esc dos veces seguidas rápidamente detiene la tarea. Las ventanas de incógnito están bloqueadas de forma predeterminada, pero puedes desactivar ese bloqueo. El administrador de contraseñas y el campo de contraseña están siempre bloqueados.
5. **Haz tareas más complejas en Console.** Puedes buscar en la web (requiere una clave de Firecrawl), exportar una tabla o generar una imagen en Studio (requiere una clave de Google AI Studio).
6. **Usa la voz si quieres.** Puedes usar Fish Audio (con una clave de Fish) o Gemini Live (con una clave de Google). Sin clave, puedes seguir usando Hover por texto. Usa audífonos.
7. **Guarda un flujo.** Después de completar con éxito una tarea dos veces, Hover te ofrece guardarla («Guarda este flujo como Titulares del día»). Hover te guía en los pasos siguientes y requiere tu aprobación para cada acción que la necesite. Aún no se ha medido si esto ahorra tiempo.
8. **Conecta tu agente a Hover (opcional).** **Connections > Integrations > Local bridge > Start bridge** conecta Claude Code, Codex o VS Code con las herramientas de Hover. Cada acción en pantalla que soliciten requiere tu aprobación.

**La clave de Google** (`GOOGLE_API_KEY`) activa la Decisión 2 (la verificación de cada clic), la voz de Gemini y las imágenes. Iniciar sesión con Google desde Antigravity (`agy login`) solo conecta el agente de Antigravity con las herramientas de Hover.

**Para desinstalar**, borra la carpeta y los datos. En Mac, borra `~/Library/Application Support/ReflexDesk` y los elementos `app.reflexdesk.desktop` de Keychain. En Windows, borra `%LOCALAPPDATA%\ReflexDesk` y las credenciales `app.reflexdesk.desktop/` del Administrador de credenciales.

---

## Probar Hover en Windows a través de la red (SSH)

Para quienes quieren que su agente (Claude Code o Codex, ejecutándose en otra computadora) instale y pruebe Hover
en Windows. El control de Windows **nunca se ha verificado en una computadora real**: es una prueba en una máquina y
una cuenta separadas.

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
├── app/              código de Hover 0.8.10 (MIT, copyright original en app/LICENSE)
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