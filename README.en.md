# Hover: the open-source Jarvis that does what Skydive does (free INEMA kit)

[![Hover: the open-source Jarvis that does what Skydive does](guia/assets/banner-en.jpg)](https://inematds.github.io/hover/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

**Hover** is a free, open-source assistant that floats above your apps. You speak or type, and it finds the button,
checks the action, and shows you what changed. It's the same kind of agent as **Skydive**, the ChatGPT mode that
controls your Mac and starts at $100 per month. With Hover, you choose the brain: your ChatGPT subscription
(through Codex), your Claude subscription (through Claude Code), an API key, or a model on your computer. It also
supports voice conversations and lets you interrupt. After it gets a task right twice, it saves the steps.

This repository includes:

- **the Hover source code** in the [`app/`](app/) folder (version 0.8.10, MIT license, with the original copyright notice);
- **the code analysis in Portuguese** ([ANALISE.md](ANALISE.md)): how it decides what to click, what safeguards it uses,
  what leaves your computer, and what the risks are, with a source file for each fact;
- **the comparison** with Skydive and 5 other open-source projects of the same kind ([COMPARACAO.md](COMPARACAO.md));
- **a Python kit** that uses only the standard library and runs independently of Hover:

| Command | What it does |
|---|---|
| `comparar` | Hover × Skydive × FreeFall × OpenSky × 3 open-skydive projects: which fits your needs (OS, subscription, local voice…) |
| `montar` | Hover's 5 components (brain, click decisions, voice, search, images): which to use and which require an API key |
| `portao` | the 5 questions to ask before a click, for **any** agent: ALLOW, ASK, or BLOCK |
| `fluxos` | saves the steps of a task that succeeded twice (without saving passwords) |
| `voz` | a voice test that runs without you: an agent plays the user and the kit checks the results against the answer key |
| `raiox` | scores any agent repository from 0 to 10 before installation (measures how easy it is to verify) |

> We **read** the code for Hover and the other projects and ran the kit. **We did not test** Hover or Skydive on a computer.
> The speed and cost figures come from the project itself and were measured on a Mac during a test window.

## 📖 User guide

Full guide: **https://inematds.github.io/hover/guia/en/**

Build from scratch: [PLAYBOOK.md](PLAYBOOK.md)

## Prompt to paste into your AI

```text
Read the repository at https://github.com/inematds/hover (the README, ANALISE.md, COMPARACAO.md, and the kit folder).
Explain in plain language what Hover does, how it decides what to click, what leaves my computer, how much it
costs, and what the risks are. Wait for my approval before installing anything. First ask me what kind of
computer I use (Mac, Windows, or Linux), whether I have a ChatGPT or Claude subscription, whether I'm willing
to pay for API usage, and whether I want everything on my screen to stay on my computer. Download the
repository into one of my folders, run the kit tests, and show me that they passed.
Run "python3 -m kit comparar" and "python3 -m kit montar" with my answers and explain the results.
Only then, with my approval, walk me through building Hover from the app/ folder one step at a time, using a
test account on my computer, in Safety mode, with two presses of Esc as the emergency stop.
```

## Skydive × Hover

| | Skydive (OpenAI) | Hover |
|---|---|---|
| Price | ChatGPT Pro plan, starting at $100/month | free app + your choice of AI |
| Brain | OpenAI model | your subscription (Codex or Claude Code), an API, or a local model |
| Conversation | voice or text | voice that listens while speaking (Fish Audio or Gemini, pay per use) |
| Remembers how it did it | no | workflows saved after 2 successful runs |
| How it finds the button | its own model | reads window labels, and Google's Decision 2 answers 5 questions per click |
| Signed installer | yes | no, you build it from source |
| Operating systems | Mac | Mac (Windows support is experimental and has never run on a real desktop, and clicking is unavailable on Linux) |

## Hover × other open-source projects (reviewed December 20, 2026)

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

The kit's score measures how easy it is to **verify** the code (actual source code, license, tests, safeguards, and
where it sends data). It does not measure whether the program is safe. “Fluxos” means memory or saved workflows.
Facts and sources: [COMPARACAO.md](COMPARACAO.md).

**Only Hover offers:** web search through Firecrawl, images in Studio, Gmail and Calendar, incognito window blocking
enabled by default, and a browser extension that looks for hidden text giving instructions to the AI.
**Hover lacks:** on-device voice transcription, a ready-to-use installer, and Linux desktop control.

## The process from start to finish (9 steps)

🧠 = you · ⚙️ = kit script (no AI or internet) · 🤖 = your AI working for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download | `git clone https://github.com/inematds/hover && cd hover` | 🤖 |
| 2 | Test the kit | `python3 -m unittest discover -s tests -t .` → `Ran 66 tests … OK` | ⚙️ |
| 3 | Read the analysis | [ANALISE.md](ANALISE.md): clicks, safeguards, what leaves your computer, and risks | 🧠 |
| 4 | Compare | `python3 -m kit comparar --sistema mac --assinatura claude` (or `--sistema linux`, `--quero voz_local,mcp`) | ⚙️ |
| 5 | Choose the components | `python3 -m kit montar --assinatura claude` (or `--google --fish --firecrawl`, `--local --privado`) | ⚙️ |
| 6 | Review the repository | `python3 -m kit raiox app` → score from 0 to 10 and what to review | ⚙️ |
| 7 | Check an action for any agent | `python3 -m kit portao exemplos/acao-pagar.json` → `PERGUNTAR` (exit code 1, with 3 meaning block) | ⚙️ |
| 8 | Test voice | `python3 -m kit voz roteiro` (dialogue) → your agent runs it → `python3 -m kit voz conferir registro.json` | 🤖 + ⚙️ |
| 9 | Build and use (Mac only) | `cd app && npm ci --ignore-scripts && npm run dev`, using a test account, Safety mode, and two presses of Esc | 🧠 |

---

## Technical setup

You only need **Python 3.10+**. The kit has no dependencies and downloads nothing.

```bash
git clone https://github.com/inematds/hover && cd hover
python3 -m unittest discover -s tests -t .
python3 -m kit comparar --tabela
python3 -m kit montar --assinatura codex
python3 -m kit portao exemplos/acao-injecao.json      # BLOCK: hidden text giving instructions
python3 -m kit fluxos /tmp/fluxos.json registrar "abrir as manchetes do dia" "abrir o site" "!fechar o cookie" "abrir 5 manchetes"
python3 -m kit voz conferir exemplos/registro-voz.json
python3 -m kit raiox app
```

For the **action gate**, an action is a JSON object with `pedido`, `alvo` (button label), `candidatos` (matching labels),
`texto_pagina`, `janela`, `anterior_ok`, `modo` (`seguranca` or `yolo`), and `origem` (`voce` or `externo`). Simple
rules can miss things, so the gate adds a layer of protection without guaranteeing safety.

To **build Hover** (the `app/` folder), you need Node.js 24+, Rust 1.95+, and the Xcode command-line tools on a Mac.
The first build takes 5 to 10 minutes and about 4 GB of disk space. Full instructions are in [app/README.md](app/README.md).

## Repository structure

```text
hover/
├── app/              Hover 0.8.10 source code (MIT, original copyright notice in app/LICENSE)
├── kit/              comparar, montar, portao, fluxos, testevoz, raiox (pure Python)
├── tests/            66 tests
├── exemplos/         sample actions and voice log
├── ANALISE.md        explanation of Hover's code, with sources
├── COMPARACAO.md     Hover × 5 open-source projects, fact by fact
├── PLAYBOOK.md       from an empty folder to a working kit
└── guia/             landing page and guide in Portuguese, English, and Spanish (GitHub Pages)
```

## License

Kit, analysis, and guide: MIT (INEMA). The `app/` folder is covered by its own MIT license, with the original
copyright notice in [app/LICENSE](app/LICENSE).