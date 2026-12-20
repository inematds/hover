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
| Sistemas | Mac | Mac (Windows experimental, nunca se ejecutó en un escritorio real; en Linux no hace clic) |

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