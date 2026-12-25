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

- **the Hover source code** in the [`app/`](app/) folder (version 0.9.1, dated December 22, 2026, MIT license, with the original copyright notice);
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

> We **read** the code for Hover and the other projects and ran the kit. We ran Hover only on a physical Windows 11 computer, in short tests of versions 0.8.10 and 0.9.1. We did not test Skydive.
> The speed and cost figures come from the project itself and were measured on a Mac during a test window.

## 📖 User guide

Full guide: **https://inematds.github.io/hover/guia/en/**

🎬 Vídeo: https://www.youtube.com/watch?v=Qx4TcutqazY

🎬 Vídeo: https://www.youtube.com/watch?v=CH-WsVM771E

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
Only then, with my approval, walk me through installing Hover (using the installer or the app/ folder) one step at a time, using a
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
| Signed installer | yes | yes on Mac (since 0.8.12). Windows has an unsigned installer. |
| Operating systems | Mac | Mac (experimental on Windows: in our test on a physical Windows 11 computer, Hover clicked and typed only after we applied our fix in app/. On Linux, only a Hyprland preview is available, and you have to turn it on.) |

## Hover compared with other open-source projects (reviewed December 20, 2026, with Hover reviewed December 22, 2026)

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

The kit's score measures how easy it is to **verify** the code (actual source code, license, tests, safeguards, and
where it sends data). It does not measure whether the program is safe. “Fluxos” means memory or saved workflows.
Facts and sources: [COMPARACAO.md](COMPARACAO.md).

**Only Hover offers:** web search through Firecrawl, images in Studio, Gmail and Calendar, incognito window blocking
enabled by default, and a browser extension that looks for hidden text giving instructions to the AI.
**Hover lacks:** on-device voice transcription, a signed Windows installer, and Linux desktop control outside Hyprland.

## What changed from 0.8.10 to 0.9.1

The `app/` folder was updated on December 22, 2026, with 61 changes from the original project. Here's what changes for you:

- **Ready-to-use installers** for Mac (signed, according to the project) and Windows (unsigned).
- **Safeguards:** the Stop button and two presses of Esc now cancel the request even while Hover is deciding. If something interrupts it after you approve, it waits and checks the target again.
- **Windows:** Hover only opens programs it recognizes and skips the screenshot if it can't read the whole window.
- **Linux:** Hover can click in Hyprland if you turn on the preview.
- **Voice:** a microphone test before the call and a button you hold down to talk (you need to turn on **Start calls muted**).
- **Phone:** request a click from your phone and approve it on your computer (preview).
- **What stayed the same in the code:** 45 seconds to approve, two presses of Esc within 480 ms, 12 steps per task, and the same cutoff scores for the 5 questions.

## What this repository adds to the original project

The `app/` folder contains the original project's code, with two Windows fixes from us and three small adjustments: a dummy test key generated on the fly, removal of README links to three documents we didn't copy, and omission of those documents. Here's what we contributed:

- **Two Windows fixes**, in `app/src-rust/src/platform/windows.rs`: wait for the window switch to finish before giving up (without this, Hover couldn't click or type in another app in our test) and recognize the text area in Windows 11 Notepad.
- **A test of the actual app on a physical Windows 11 computer**, covering a ChatGPT subscription, chat, clicks, typing, the approval card, and the safeguards. The project's test log still lists general Windows use as untested. It only records a test with sample windows.
- **A bug the project doesn't list:** the request in Portuguese didn't trigger an action ("abra o Bloco de Notas" only returned instructions). We found no rule for Portuguese in the 0.9.1 code.
- **The Python kit**, which works with any agent. It compares 7 projects and provides the 5 questions to ask before a click, a repository score from 0 to 10, and an answer key for the voice test.
- **A code analysis with file and line references**, including where the project's documentation and code disagree.
- **Step-by-step instructions for testing on a Windows computer over the network**, with all materials in Portuguese, English, and Spanish.

**Where the original project is ahead:** installers, Linux desktop control, phone support, voice, and automatic app testing with every change.

## How much it costs

The guide, the kit, and Hover’s code are free. To use Hover, you choose the AI: the ChatGPT or Claude subscription you already have, an API key, which may be billed by usage, or a model on your computer. Voice and search are optional and billed by usage: check the price on the official website.

- **🧠 AI:** Explaining the kit and guiding you through installation. In Hover, the AI plans and writes each request. With a subscription, all of this counts against your plan’s limit.
- **⚙️ Software, no AI:** The kit’s six tools and the tests run on your computer, with no AI and no internet. The Hover app is free too.
- **🔌 External service:** Optional, with your own key: Google (clicks, voice, and images), Fish Audio (voice), Firecrawl (search), and other AI APIs. They may be billed by usage.

## What’s in the kit

This kit helps you understand how Hover works, compare it with Skydive and five other open-source projects, and decide whether it fits your needs before installing it. Here’s what you get:

**The main pieces**

- **[Hover analysis in Portuguese](ANALISE.md)**: explains how Hover decides what to click, what safeguards it uses, what data leaves your computer, and what risks to consider, with references to the code.
- **[Compare tool](kit/comparar.py)**: shows which of the seven projects fit your operating system, your subscription, and what you want to do, and what each project is missing.
- **[Build tool](kit/montar.py)**: suggests what to use for the AI brain, clicking, voice, search, and images, and shows how each component is priced and what data leaves your computer.
- **[Five-question gate](kit/portao.py)**: checks the description of an agent action and returns one of three decisions: allow, ask, or block. It's an extra safeguard with no guarantees.
- **[Saved workflows](kit/fluxos.py)**: saves the steps of a task after two successful runs and rejects workflows that appear to contain a password, key, or credit card number.
- **[Voice test](kit/testevoz.py)**: provides five spoken test prompts and checks your agent's conversation log to see which tests passed and which failed.
- **[Repository X-ray](kit/raiox.py)**: scores the code of an agent you've already downloaded on a scale of 0 to 10 based on how easy it is to verify. The score doesn't measure safety.

**What’s included**

- **[Hover source code](app/)**: includes a copy of Hover’s open-source code under the MIT license, with two Windows fixes we made. The kit doesn't install Hover.
- **[Detailed comparison (in Portuguese)](COMPARACAO.md)**: shows what we found in the code for Hover and five other open-source projects, with a strength and a weakness for each.
- **[Playbook with a ready-to-use prompt (in Portuguese)](PLAYBOOK.md)**: walks you through building the kit from an empty folder in nine steps and includes a prompt you can paste into Claude Code or Codex.
- **[Ready-to-use examples](exemplos/)**: includes a purchase, a page with a hidden instruction for the AI, and a voice conversation log so you can see how the kit responds.
- **[Kit tests](tests/)**: uses 66 automated tests to check whether the kit’s tools follow the rules. Hover is outside the scope of these tests.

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
| 9 | Install and use (works best on Mac) | Use the installer from the original project or run `cd app && npm ci --ignore-scripts && npm run dev`, using a test account, Safety mode, and two presses of Esc | 🧠 |

---

## Install Hover on each platform

There are two ways to get started. **Ready-to-use installer** (Mac and Windows): download it from the [original project's releases page](https://github.com/promptadvisers/hover/releases/latest). **Build from source** in the `app/` directory: the first build takes 5 to 10 minutes and uses about 4 GB of disk space. On Linux, this is the only option. **On Windows, we recommend building from source** because the official 0.9.1 installer doesn't include our fix. The steps below come from the Hover 0.9.1 documentation and source code. **We ran Hover only on a physical Windows 11 computer, in short tests on December 20 and 22, 2026, building from source both times (results below). We didn't test it on Mac or Linux.** Use a test account on your computer and close any banking or email apps.

| 0.9.1 installer | Publisher signature | What we checked on December 22, 2026 |
|---|---|---|
| Mac (`Hover-macOS.dmg`) | the project says it's signed and notarized by Apple | the file matches the published SHA-256 checksum and the GitHub provenance attestation |
| Windows (`x64-setup.exe` and `arm64-setup.exe`) | unsigned. Windows may show an "unknown publisher" warning or block the installer | both files match their SHA-256 checksums and GitHub attestations |

We didn't open or install these files. To verify your download, follow the instructions in [app/docs/RELEASES.md](app/docs/RELEASES.md). If Windows blocks the installer, leave protection enabled and build from source.

| | Mac (macOS 14 or later) | Windows 10 and 11 | Linux |
|---|---|---|---|
| Clicks and types in other apps | Yes | In our test, Hover clicked and typed only with the fix in `app/`. The original version failed on all 6 attempts. | Only in Hyprland, with the preview enabled. The project tested it with sample windows. |
| Pauses when you move the mouse and stops when you press Esc twice | Yes | Yes in our test, with simulated mouse and keyboard input | Only in the Hyprland preview, with no testing on a physical keyboard and mouse |
| Chat, search, Studio, MCP bridge | Yes | Chat worked in our test. Search, Studio, and the MCP bridge were untested. | Expected to work, unverified |
| Where keys are stored | Keychain | Credential Manager | Environment variables or `~/.env` only |

**To build on any platform:** Node.js 24 or later and Rust 1.95 or later (install Rust with `rustup`).

### Mac

**Using the installer:** open `Hover-macOS.dmg`, drag Hover into Applications, and go to the permissions step (step 4). Grant the permission to Hover itself.

**Building from source:**

1. In Terminal, run `xcode-select --install` to install Apple's build tools.
2. Install Node.js 24+ (from the Node.js website or with `brew install node`) and Rust (`curl https://sh.rustup.rs -sSf | sh`).
3. Download and run:
   ```sh
   git clone https://github.com/inematds/hover && cd hover/app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
4. In **System Settings > Privacy & Security**, grant **Accessibility** and **Input Monitoring** (for clicking
   and typing), **Screen Recording** (for screenshots), and **Microphone** (for voice). When you run Hover
   from source, grant these permissions to the **Terminal** app you launched it from.
5. Want a standalone app that keeps its permissions across builds? Run `python3 scripts/macos-signing.py init`,
   then `scripts/build-macos-app.sh`.

### Windows (experimental)

**Using the installer:** Check your processor type under Settings > System > About. Use `x64` for Intel or AMD and `arm64` for Snapdragon. Run the installer and open Hover from the Start menu.

**From source:**

1. Install **Visual Studio Build Tools** with the “Desktop development with C++” workload, which includes MSVC
   and the Windows SDK. **WebView2** comes with Windows 11. On Windows 10, install it from Microsoft's website.
2. Install Node.js 24+ and Rust (`rustup-init.exe` from the Rust website).
3. In PowerShell:
   ```powershell
   git clone https://github.com/inematds/hover; cd hover\app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
   In PowerShell, if the script execution policy blocks npm, use npm.cmd instead of npm.
4. Unlike on Mac, there are no permissions to grant. Some features are disabled on Windows: batch tab operations, display controls, window commands, and system commands. Starting with 0.9.0, Hover only opens apps it recognizes on Windows. If Hover doesn't open an app, open it yourself and ask again.
5. To build a Windows installer, run the command below. The installer is unsigned, so SmartScreen displays a warning.
   `npm run bundle -- --bundles nsis,msi --target x86_64-pc-windows-msvc --ci`.

**Our test on a physical Windows 11 computer (December 22, 2026, version 0.9.1).** We used a test account, Safety mode, and Codex through the ChatGPT subscription, all on one computer. Our first test, on December 20, used version 0.8.10.

- The app built with Node 24, Rust 1.100, and Visual Studio Build Tools 2022. In PowerShell, the script execution policy blocked npm. Using npm.cmd fixed it. Ctrl + Alt + Space opened the bar with Codex and Safety mode already selected, and Hover answered questions.
- **In the original version, Hover couldn't act in another app:** all 6 attempts to click or type stopped with "Invalid window handle". When switching windows, Windows goes about 1 millisecond without an active window, and Hover was giving up at that point. Opening Notepad ("Open Notepad") worked.
- **With our fix, Hover could act:** it clicked the requested button, typed "hello" into a field and into Notepad, and completed a three-click task in order. Typing always required approval, and so did one of the clicks.
- **The safeguards worked:** pressing Esc twice stopped the task while Hover was thinking, while the approval card was open, and midway through the three clicks. Moving the mouse paused the task, and clicking Resume continued it. Moving the mouse while the approval card is open doesn't pause the task. A program simulated mouse and keyboard input.
- **What didn't work:** a request in Portuguese ("escreva ola no Bloco de Notas") returns only instructions. Hover also failed to type a list from 1 to 40 in Notepad. On one request, it gave us the text to copy. On the other, it rejected multiline text. Ask in English and start with a verb: "type hello in Notepad".
- With our fix applied, all 327 of the project's Rust tests passed, along with its Windows test using sample windows. The Hover bar appears in screenshots only when HOVER_ALLOW_CAPTURE=1 is set.

### Linux (preview, clicking only on Hyprland)

1. On Ubuntu or Debian:
   ```sh
   sudo apt-get install -y build-essential pkg-config file curl \
     libwebkit2gtk-4.1-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev libxdo-dev patchelf xdg-utils \
     grim at-spi2-core
   ```
   For Fedora and Arch, see [app/docs/LINUX.md](app/docs/LINUX.md).
2. Install Node.js 24+ and Rust, then run the same `git clone`, `npm ci`, and `npm run dev` commands.
3. Chatting with the model, memory, search, Studio, and the MCP bridge are expected to work on Linux but haven't been verified. The global shortcut works only on X11. Wayland doesn't support it.
4. **To let Hover click and type:** Use Hyprland 0.55 or later and start Hover with `HOVER_HYPRLAND_CONTROL=1 npm run dev`. The project has only tested this with test windows, so use a separate session. In other desktop environments, Hover can't read or control other windows.

**Check what Hover detects** without opening the app. From the `app/` directory, run
`cargo run --manifest-path src-rust/Cargo.toml --bin reflexdesk -- doctor`. It lists the models, keys,
and local servers it found.

## Use Hover

1. **Connect a model.** Open **Console > Connections > Execution** and choose an option:
   - **Codex CLI** (ChatGPT login) or **Claude Code** (Claude login) uses your subscription through the official
     CLI installed on your computer. Sign in to the CLI first. Hover disables the CLI's tools on every call.
   - Use an **API key** from OpenAI, Anthropic, Google, or OpenRouter, or use a local model (Ollama, LM Studio).
     Small local models struggle with planning.
   - **Device only** keeps model requests on your computer.
2. **Open the bar.** On Mac, press <kbd>Option</kbd> + <kbd>Space</kbd>. On Windows and Linux, press
   <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Space</kbd>. If another app already uses the shortcut, change it
   with `HOVER_SHORTCUT="Ctrl+Shift+H"` or click the menu bar icon (on Windows, the system tray).
3. **First request:** For your first request in Safety mode, say "Open Notes" and then "type hello" on Mac (ask in English, since the Portuguese request didn't trigger an action in our test). On Windows, start with a question, then ask "type hello in Notepad". On Linux, just type a question. Before Hover sends, purchases, deletes, or changes access to anything, a confirmation card gives you 45 seconds to approve or cancel.
4. **Pause and stop:** Moving the mouse or typing pauses Hover, and pressing Esc twice quickly stops the task. The project reports that these controls work on Mac. On Windows, we tested mouse movement and Esc with simulated input and our fix applied. On Linux, they're available only in the Hyprland preview. Starting with 0.9.0, the Stop button and two presses of Esc also work while Hover is still deciding what to do. If Hover pauses after you approve an action, choose Resume within 45 seconds. Hover checks the target again before acting. Incognito windows are blocked by default, and you can turn off that restriction. Password managers and password fields are always blocked.
5. **Run larger tasks in the Console.** Search the web (requires a Firecrawl key), export a table, or create
   an image in Studio (requires a Google AI Studio key).
6. **Use voice (optional).** Use Fish Audio with a Fish Audio key or Gemini Live with a Google key. Without
   a key, use text. Wear headphones when using voice. You can test your microphone before the call. To use
   **Hold to talk**, first turn on **Start calls muted** in **Connections > Voice** and save. Otherwise,
   the call starts with your microphone on.
7. **Save a workflow.** After a task succeeds twice, Hover offers to save it (“Save this workflow as Today's
   Headlines”). A saved workflow guides future runs. Each approval still requires your input, and we haven't
   measured any speed gains.
8. **Connect your agent to Hover (optional).** **Connections > Integrations > Local bridge > Start bridge**
   connects Claude Code, Codex, or VS Code to Hover's tools. Each on-screen action they request requires
   your approval.
   An option that's off by default skips the confirmation card for routine steps in YOLO mode. Leave it off.
9. **Phone (preview, optional):** Over Tailscale, you can use your phone to ask Hover to click a button, then approve the action on your computer. The
   phone can't see the screen or approve actions. The project hasn't tested this on a physical phone yet.

**The Google API key** (`GOOGLE_API_KEY`) enables Decision 2 (the check before each click), Gemini voice,
and image generation. Signing in to Google through Antigravity (`agy login`) only connects Antigravity's
agent to Hover's tools.

**Uninstall Hover.** Delete the project folder and its data. On Mac, delete
`~/Library/Application Support/ReflexDesk` and the `app.reflexdesk.desktop` items from Keychain. On Windows,
delete `%LOCALAPPDATA%\ReflexDesk` and the `app.reflexdesk.desktop/` credentials from Credential Manager.

---

## Test Hover on Windows over the network (SSH)

Use this setup to let your agent (Claude Code or Codex, running on another computer) install and test Hover on Windows. Windows desktop control is experimental, and our test covered only part of it. Use a separate machine and account.

**How SSH affects testing:** A program launched over SSH runs in a session without a display. Hover needs access to the desktop, so it can’t see the screen or click when launched directly over SSH. Use SSH to install dependencies, build Hover, and read logs. To run Hover, launch it in the interactive session where the test account is signed in. For example, use a scheduled task (`schtasks /create ... /it` and `schtasks /run`) and review screenshots to see what happened.

**Network.** Use a private network between the computers (Tailscale, ZeroTier, or your home network). Don’t expose port 22 to the internet.

1. **Test account.** Go to Settings > Accounts > Other users > Add account > “I don't have this person's sign-in information” > “Add a user without a Microsoft account”. Choose a username (`<usuario-teste>` in this example) and a password. Then, under Other users, select Change account type and choose **Administrator**. Installing Node, Rust, and Build Tools requires administrator privileges. Don’t access online banking or email from this account.
2. **Run PowerShell as administrator.** Right-click Start and select Terminal (Admin).
3. **Enable the SSH server.**
   ```powershell
   Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
   Start-Service sshd
   Set-Service sshd -StartupType Automatic
   New-ItemProperty -Path "HKLM:\SOFTWARE\OpenSSH" -Name DefaultShell -Value "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -PropertyType String -Force
   Get-NetFirewallRule -Name OpenSSH-Server-In-TCP | Select Enabled, Profile
   ```
   The output should show `Enabled: True`. If the rule doesn’t exist, run:
   `New-NetFirewallRule -Name OpenSSH-Server-In-TCP -DisplayName "OpenSSH" -Protocol TCP -LocalPort 22 -Action Allow`
4. **Get the public key** from the computer the agent will connect from. Run `cat ~/.ssh/id_ed25519.pub` and copy the line that starts with `ssh-ed25519`. If the file doesn’t exist, generate a key pair with `ssh-keygen -t ed25519`. Share only the `.pub` file and keep the private key on that computer.
5. **Register the key on Windows.** For administrator accounts, OpenSSH reads authorized keys from this file:
   ```powershell
   $k = 'PASTE-THE-ssh-ed25519-LINE-HERE'
   Add-Content -Path C:\ProgramData\ssh\administrators_authorized_keys -Value $k
   icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
   Restart-Service sshd
   ```
6. **Get the Windows machine ready.** Keep it plugged in, disable sleep on AC power (`powercfg /change standby-timeout-ac 0`), connect it to the private network, and **sign in to the test account at the Windows screen**. Hover runs on the desktop of that session.
7. **Connect and test.** From the other computer, run `ssh <usuario-teste>@<ip-da-maquina>`. Install the prerequisites listed under [Windows (experimental)](#windows-experimental), build Hover, and start Codex or Claude Code. Complete the sign-in yourself at the Windows screen. Start in Safety mode with a text question, then have the agent open an app and type. Test the stop controls by pressing Esc twice and by moving the mouse. Keep the mouse still during the rest of the test, since moving it pauses Hover.
8. **Disable SSH when you’re done.** Run this in an administrator PowerShell session:
   `Stop-Service sshd; Set-Service sshd -StartupType Disabled`. Delete the public key line from
   `C:\ProgramData\ssh\administrators_authorized_keys` and optionally remove the test account.


Tips from our test: hover can see the screen only when the test account's desktop is visible and unlocked. The lock screen produces a black screenshot. A focused Remote Desktop window captures all keystrokes, including the Hover shortcut, so move focus away from it first. To verify the behavior with a screenshot, launch Hover with HOVER_ALLOW_CAPTURE=1. Programs installed by another account, such as a global npm installation, may be missing from the test account's PATH.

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
├── app/              Hover 0.9.1 source code (MIT, original copyright notice in app/LICENSE)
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