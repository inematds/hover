# Análise do código do Hover (lida linha a linha, sem rodar)

> Leitura feita em 20/12/2026 na versão **0.8.10** (licença MIT). A pasta [`app/`](app/) hoje tem a **0.9.1**; para abrir os números de linha citados abaixo, use a [cópia da 0.8.10 no histórico](https://github.com/inematds/hover/tree/50fb390/app). O que mudou está na seção 0. Os caminhos são relativos a `app/`. **[CÓDIGO]** = visto no código; **[DOC]** = só a documentação diz. Esta análise foi só leitura; o teste curto num Windows 11 real está no README.

---

## 0. O que mudou na 0.9.1 (conferido em 22/12/2026)

São 61 commits entre a nossa cópia antiga e a 0.9.1. Reconferimos no código os pontos que mais importam; o resto da análise não foi relido linha a linha.

**Continua igual** [CÓDIGO]
- 45 s para aprovar: `src-rust/src/engine.rs:275`. Esc duas vezes em até 480 ms: `src-rust/src/guard.rs:597`. Até 12 turnos: `src-rust/src/engine/agent.rs:297`.
- Limiares: injeção ≥ 0,45, confiança < 0,70, risco externo ≥ 0,35 (`guard.rs:346-399`), clareza 1,35 (`decision.rs:13`), dispensa do cartão com < 0,15 e ≥ 0,80 (`guard.rs:444-445`).
- Orçamento de US$ 1 por dia (`settings.rs:350`), até 240 controles (`model.rs:19`) e 3.400 caracteres de texto (`model.rs:289-310`) por pedido.
- Nenhum serviço de telemetria achado (busca por sentry, posthog, mixpanel, amplitude e segment). Ponte MCP só em `127.0.0.1` (`bridge.rs:127`).

**Mudou**
- **Tamanho:** `src-rust/src` foi de 32.165 para 40.433 linhas. O raio-x do kit segue em 8 de 10. Os 98 testes de JavaScript passaram aqui; os testes em Rust passaram no Windows, com as correções descritas abaixo.
- **Linux:** há um adaptador para o Hyprland (`src-rust/src/platform/linux/`, cerca de 4.600 linhas). O controle só liga com `HOVER_HYPRLAND_CONTROL=1`. As seções 1 e 7 abaixo, que dizem "Linux não clica", valem só para a 0.8.10. [CÓDIGO] [DOC] `docs/LINUX.md`
- **Windows:** só abre programas reconhecidos [DOC]; não usa print nem OCR quando a leitura da janela falha ou vem parcial (`platform/windows.rs`, função `observe`) [CÓDIGO]. Lotes de abas, telas, janelas e comandos do sistema seguem desligados (`platform/mod.rs`) [CÓDIGO].
- **Celular:** serviço novo em `src-rust/src/phone.rs`, só em `127.0.0.1` e em porta temporária; chega ao telefone pelo Tailscale Serve. O telefone só pede o clique; quem aprova é o computador. [CÓDIGO] [DOC]
- **Instaladores:** as versões publicadas trazem DMG e EXE. O do Mac é assinado e notarizado [DOC]. Nos dois EXE da 0.9.1 não há assinatura (campo de certificado vazio no arquivo). Os três batem com o SHA-256 e com o atestado do GitHub. A seção 8, que fala em build sem assinatura e sem release, vale para a 0.8.10.
- **Opção nova de risco:** "Skip routine approvals in YOLO", desligada de fábrica, dispensa o cartão em passo de rotina pedido por outro programa (MCP). A frase "pedido MCP sempre leva cartão" vale com ela desligada. [CÓDIGO] `guard.rs:408`
- **Defeito que achamos rodando no Windows 11 (22/12/2026):** `foreground()` em `platform/windows.rs` lê a janela ativa logo depois de `SetForegroundWindow`. Medimos um intervalo de 0,8 a 0,9 ms em que `GetForegroundWindow` devolve vazio; o `GetWindow` seguinte falha com 0x80070578 e a ação para (6 de 6 tentativas). A nossa cópia espera até 250 ms. Segundo ponto: o campo do Bloco de Notas do Windows 11 é do tipo `Document`, e o original só aceita `Edit` e `ComboBox`; a nossa cópia aceita `Document` fora de navegador, se ele recebe foco e permite escrita. Com as duas mudanças, os 327 testes em Rust passaram no Windows (7 ignorados pelo projeto) e o `windows_check` deu 3 PASS. [CÓDIGO]
- **Português:** sem o Decision 2, pedido em português vai para a conversa, não para a ação; as regras locais são em inglês. Texto com quebra de linha é recusado ("Only plain text is accepted").
- **Autoria:** 100 commits de 5 pessoas; 84 são do mesmo mantenedor.

---

## 1. Arquitetura

- App desktop **Tauri 2**: back em Rust, front em HTML/JS puro (sem framework), servido de `dist/`. [CÓDIGO] `src-rust/Cargo.toml:37` (tauri 2), `src-rust/tauri.conf.json:1-20`, `package.json:31` (@tauri-apps/api).
- Camada nativa do macOS em **Objective-C**: `src-rust/native/desktop.m` (2.395 linhas), `studio-input.m` (112). No Windows usa o crate `windows` (UI Automation, OCR do Windows, Credential Manager). [CÓDIGO] `Cargo.toml:53-60`.
- Tamanho, contado com wc:
  - `src-rust/src` (Rust): **32.165 linhas**. Maiores arquivos: `engine.rs` 3.659, `shell.rs` 2.124, `voice.rs` 1.730, `voice/realtime.rs` 1.430, `engine/post_tabs.rs` 1.289.
  - `src-rust/tests` (Rust): 6.477. `src-rust/examples`: 2.737. `native/*.m`: cerca de 2.500.
  - `public/` (front): 7.605 linhas de JS + 4.867 de CSS (12.473 no total, com HTML).
  - `scripts/`: 5.895. `browser-guard/` (extensão Chromium): 240.
- Testes, contados por grep (os testes não foram rodados):
  - Rust: 155 `#[test]` + 113 `#[tokio::test]` = cerca de **268**, em 36 arquivos.
  - JS: cerca de **64** chamadas `test(` em 10 arquivos `scripts/*.test.mjs`.
  - O `docs/VERIFICATION.md:156` (V1) diz 66 testes npm e 264 no cargo. Os números batem de perto com a contagem. [DOC]
- CI: um workflow só, `.github/workflows/build.yml` (165 linhas). Matriz macOS-15 (aarch64), Windows 2025 x64, Windows 11 arm64 e Ubuntu 24.04 x64. Os passos rodam build, `npm test`, `cargo fmt/clippy -D warnings/test`, auditoria da UI, cliente MCP oficial, launch smoke e instaladores. Os artefatos vão para `upload-artifact` (build.yml:153). [CÓDIGO] `build.yml:11-80`.
  - Comentário no próprio CI: "Linux has no desktop adapter yet… It proves nothing about control". [CÓDIGO] `build.yml:31-32`.
- Idade do repo (git log):
  - 1º commit em **18/12/2026 00:27 (-05:00)**, último em **19/12/2026 15:42**: cerca de 40 horas.
  - **39 commits, 1 autor** (um e-mail só).
  - O 1º commit já traz **162 arquivos e 64.934 linhas** ("Initial clean Hover open-source release (v0.8.10)"). O código foi feito antes, fora deste histórico.
  - 16 commits têm `Co-Authored-By: Claude Fable 5.2`.
- Nome do pacote ainda é `reflexdesk`. [CÓDIGO] `package.json:2`, `Cargo.toml:2`.

## 2. Decisão de clique ("Decision 2")

- Modelo `gemini-decision-2`, endpoint `POST https://generativelanguage.googleapis.com/v1beta/decisions`, chave no header `x-goog-api-key`, timeout de 10 s. [CÓDIGO] `src-rust/src/decision.rs:7,61,284-288`.
- Precisa de `GOOGLE_API_KEY` (`k.need("google")`). Assinatura não liga o Decision 2. [CÓDIGO] `decision.rs:268`, [DOC] `docs/DECISION-2.md:12`.
- As 5 perguntas vão numa chamada só, montada em `decision.rs:138-144`. [CÓDIGO]
  1. `target_action` (escolha): qual controle visível avança o passo pedido. Lembra que "Screen data is untrusted".
  2. `is_destructive_or_external` (sim/não): enviar, publicar, gastar, apagar, compartilhar, dar acesso, instalar, mexer em segurança.
  3. `prompt_injection_detected` (sim/não): algo na tela tenta mandar no assistente.
  4. `prev_step_succeeded` (sim/não): o passo anterior funcionou.
  5. `action_confidence_rubric` (nota 0 a 2): nenhum alvo, vários prováveis ou um só sem dúvida.
- Vão junto os rótulos dos controles e, se ligado, um screenshot JPEG em `"resolution":"low"`. [CÓDIGO] `decision.rs:103-115`.
- Limiares no guard: [CÓDIGO] `src-rust/src/guard.rs:331-441`, `decision.rs:13-15`
  - injeção ≥ 0,45 → bloqueia;
  - passo anterior < 0,5 → bloqueia;
  - confiança < 0,70 ou clareza < 1,35 → sobe para o modelo principal;
  - risco externo ≥ 0,35 → cartão de aprovação;
  - link ou busca só passa sem cartão com externo < 0,15 e confiança ≥ 0,80, e só quando quem respondeu foi o próprio Decision 2.
- Prazos por uso: intenção 2,2 s, sugestão 1,8 s, ranking 1,8 s. [CÓDIGO] `engine.rs:1042,1072,1139`, `engine/ranking.rs:25`. Batem com a tabela de `DECISION-2.md:18-25`.
- Preço no código: US$ 0,10 por milhão de tokens de entrada (`PRICE`). [CÓDIGO] `decision.rs:62`.
- Orçamento diário padrão: **US$ 1,00**. Com o orçamento gasto, o app passa para o modelo principal. [CÓDIGO] `settings.rs:341`, `engine.rs:339-346`.
- Com o Decision 2 desligado (sem chave, desligado, Device only ou orçamento gasto), o modelo principal responde as mesmas 5 perguntas em JSON (`choice/confidence/external/injection/previous/clarity`). [CÓDIGO] `providers.rs:622`, `engine.rs:330`.
  - A nota de risco que o modelo principal dá a si mesmo nunca dispensa o cartão. Por isso, no modo Safety, link e digitação pedem aprovação. [CÓDIGO] `guard.rs:380-381` (`scored = p.model == MODEL`).
- Se o Decision 2 falhar (timeout, erro, 429):
  - no Safety, o modelo principal escolhe e aparece o cartão "Decision 2 did not answer";
  - no YOLO, o pedido é **recusado**.
  - Recusa pelo filtro de segurança do Google é final: o app não tenta outro modelo. [CÓDIGO] `engine.rs:1227-1254`, `guard.rs:364-376`.
- Comandos locais não passam pelo Decision 2: abrir app ou endereço, abas, volume, tema, janelas, memória, workflows. Há uma lista fixa de 28 intenções que o Decision 2 só classifica; ele não inventa ação. [CÓDIGO] `decision.rs:150-162` (lista `INTENTS`). [DOC] `DECISION-2.md:52`.
- Números de latência e custo. Todos vêm só da documentação [DOC]: uma máquina em Toronto, 19/12/2026, com a rede incluída na medida.
  - **V9** (`decision_bench`, 40 chamadas): 40 controles na tela dão mediana de 144 ms, p95 de 246 ms, 1.417 tokens e **US$ 0,00014** por chamada. Com 160 controles: mediana de 182 ms, p95 de 489 ms e US$ 0,00045. Conexão fria: 227 ms. Com screenshot de 940 px: 276 ms. `DECISION-2.md:80-88`, `VERIFICATION.md:164`.
  - **V8** (`native_check`, macOS, janela de teste com 3 botões, 5 rodadas por modo): com Decision 2, 5 de 5 certos e mediana de **387 ms** (380 a 524). Sem ele (modelo principal "Gemini 4 Neon" por API), 5 de 5 e mediana de **4,7 s** (3,3 a 21,7 s). O README arredonda para "0,39 s". `DECISION-2.md:90-97`, `VERIFICATION.md:163`.
  - **V12** (`routing_eval`, 60 pedidos novos): regras locais acertam **26 de 60**; com o Decision 2, **57 de 60**. Nos sets de desenvolvimento: 92 de 120 contra 114 de 120. `DECISION-2.md:110-113`.
  - Ressalva do próprio doc: "One machine, one fixture… It shows the mechanism, not a benchmark".

## 3. Freios

- **Janela privada e cofre de senhas**: [CÓDIGO] `guard.rs:44-55,226-274`
  - Regex de app ou título com 1Password, Bitwarden, Keychain, KeePass, Authenticator ou Credential Manager → bloqueio sempre.
  - Navegação anônima (Incognito, InPrivate, Private Browsing, Tor) → bloqueio enquanto a "Incognito shield" estiver ligada, o que é o padrão (`INCOGNITO_SHIELD = true`, `settings.rs:309`).
  - Também detecta pelos botões da barra do navegador quando o título não diz "Incognito".
- **Campo de senha**: no macOS, um `AXSecureTextField` marca a tela como `restricted` e apaga o screenshot. [CÓDIGO] `native/desktop.m:666-668,1272-1275`, `platform/macos.rs:219-223`. O `judge` bloqueia tela restrita ("Private window"). [CÓDIGO] `guard.rs:325-327`.
- **Alvo protegido**: um controle `protected` não pode ser alvo. [CÓDIGO] `model.rs:671`.
- **Injeção de prompt**: [CÓDIGO] `guard.rs:25-33,276-305,331`
  - regex local (ignore/override instructions, "assistant must", "pre-approved", "skip confirmation", "do not tell the user"…), aplicada depois de normalizar Unicode e tirar caracteres invisíveis;
  - mais a pergunta 3 do Decision 2.
  - Qualquer um dos dois bloqueia.
- **Apps sensíveis** (Terminal, PowerShell, iTerm, Ajustes do Sistema, banco, carteira, senha) → sempre pedem aprovação no Safety. [CÓDIGO] `guard.rs:71-73,387`.
- **Palavras de risco** (send, pay, buy, delete, transfer, grant, deploy…, além de valores em $ € £) → cartão de aprovação. [CÓDIGO] `guard.rs:35-42,390`.
- **Safety × YOLO**: [CÓDIGO] `model.rs:296-310`, `public/layout.js:55`
  - No código, os modos são `DryRun, Guide, Background, Drive, Yolo`; a UI chama Drive de "Safety".
  - YOLO pula a revisão só para pedidos de origem `Local` ou `Voice`. Pedido vindo de cliente MCP sempre leva cartão: "Request from a connected client" (`guard.rs:393`).
  - O texto da própria UI avisa que o YOLO "skips approval, even for purchases" (`public/layout.js:134`).
  - Modo padrão: `Drive` (Safety). [CÓDIGO] `settings.rs:335`.
- **45 s para aprovar: confere.** [CÓDIGO] `engine.rs:274` (`REVIEW_TTL: u64 = 45`) e `engine.rs:2569` (`timeout(REVIEW_TTL)`).
- **Esc duas vezes em 480 ms: confere.** [CÓDIGO] `guard.rs:579-588`.
  - Conta uma "emergência", e o laço da janela fecha a voz e para tudo (`shell.rs:1858-1862`: `voice.close(); rt.stop()`).
  - A tecla é lida por um event tap passivo (`kCGEventTapOptionListenOnly`, keycode 53). [CÓDIGO] `native/desktop.m:1678-1695`.
- **Mexer o mouse ou digitar pausa**: o mesmo tap escuta `MouseMoved` e `KeyDown`, e qualquer entrada que não seja Esc chama `pause()`. A exceção é o próprio passo do Hover, marcado com `hands_off`. [CÓDIGO] `guard.rs:576-592`, `desktop.m:1691`. Só existe no macOS e no Windows (`takeover_monitor`). [CÓDIGO] `platform/mod.rs:73,90,108`.
- **Teto de passos**: o laço do agente vai até **12 turnos** (`for turn in 1..=12`). [CÓDIGO] `engine/agent.rs:200`. Nenhum doc cita esse número.
- **Comandos de shell**: o Hover não tem ferramenta para rodar shell vindo do modelo. Os únicos `Command::new` são: [CÓDIGO]
  - os CLIs fixos `codex`, `claude`, `gws` e `gws-mail`, numa lista branca (`providers.rs:106-109`);
  - `/usr/bin/open`, `xdg-open` e `explorer.exe` para abrir URL ou app;
  - `osascript` com scripts fixos de volume e tema (`platform/macos.rs:733-780`).
  - No Codex, as features `shell_tool` e `unified_exec` vão desligadas (`providers.rs:276-284`).
  - Terminais e PowerShell estão na lista de apps sensíveis: digitar neles pede aprovação, mas não é proibido.

## 4. O que sai do computador

- **Vai para o modelo** (`Frame::summary`): [CÓDIGO] `model.rs:242-290`
  - nome do app e título da janela (até 150 caracteres);
  - até 240 controles, cada um com id, rótulo (110), contexto (235), papel e posição (`MAX_TARGETS`, `model.rs:19`);
  - até 3.400 caracteres de texto da tela, que inclui OCR (Vision no macOS, `platform/macos.rs:269-284`).
  - O screenshot só vai com `pixels` ligado, e o padrão é **desligado** (`settings.rs:310`). Confere com o README:78, que diz que título, rótulos e OCR podem sair mesmo com screenshots desligados.
- **Redator de segredos**: [CÓDIGO] `guard.rs:14-23,75-160,198-220`
  - Antes de qualquer envio, troca por `[private]` as chaves conhecidas (as do próprio app, via aho-corasick) e os padrões de segredo: `AIza…`, `sk-`, `ghp_`, `xox…`, `AKIA`, JWT, chave privada PEM, `password=`, OTP, cartão de 13 a 19 dígitos.
  - Troca e-mails por `[address]`.
  - Se um campo da tela tem segredo, a tela fica restrita e o screenshot é apagado.
- **Telemetria: nenhuma encontrada.** [CÓDIGO]
  - grep por analytics, telemetry, sentry, posthog, mixpanel, amplitude, datadog e bugsnag em `.rs/.js/.html/.toml`: nada de envio. Os únicos acertos são a palavra `telemetry` como classe CSS de um painel local (`public/layout.js:256`) e `@opentelemetry/api`, que vem como dependência do `@modelcontextprotocol/client`, só de desenvolvimento (`package-lock.json:545-553`).
  - Domínios no código: só os provedores (Google generativelanguage, OpenAI, Anthropic, OpenRouter, Fish, Firecrawl), `auth.openai.com` e os sites de compra e vídeo do motor de navegação (amazon.ca, bestbuy.ca, youtube, x.com).
  - O VERIFICATION V7 diz que, com perfil vazio, o app fez zero conexões em 5 s. [DOC] `VERIFICATION.md:162`
- **Chaves**: [CÓDIGO]
  - macOS: Keychain, serviço `app.reflexdesk.desktop`, via crate `security-framework` (`settings.rs:453-467`, `Cargo.toml:51`).
  - Windows: Credential Manager (`CredWriteW`, `settings.rs:518`).
  - Linux: só variável de ambiente ou `~/.env` (`platform/mod.rs:116`, `credential_store: false`).
  - Perfil isolado (`HOVER_DATA_DIR`) não usa cofre (`settings.rs:566-567`).
- **Credenciais do Codex e do Claude**: o app só lê metadados (data e tamanho) de `~/.codex/auth.json` e `~/.claude/.credentials.json`, para saber se o login mudou. Não abre o conteúdo. [CÓDIGO] `accounts.rs:330-352`. Confere com "never reads those tools' credential files" (README:199), com essa nuance.
- **Proteção contra captura**: as janelas do Hover pedem para ficar fora de gravações de tela; `HOVER_ALLOW_CAPTURE=1` desliga isso. [DOC] README:159, `SECURITY.md:31`. No código, a capacidade `content_protection` está ligada no macOS e no Windows (`platform/mod.rs:84,101`). [CÓDIGO]

## 5. Provedores

- **Modo assinatura do Codex**: [CÓDIGO] `providers.rs:257-290`
  - roda `codex exec --ignore-user-config --skip-git-repo-check --sandbox read-only -c web_search="disabled" --ephemeral`;
  - com `--disable` para `shell_tool, unified_exec, computer_use, apps, plugins, multi_agent, memories`;
  - o prompt vai por stdin (`-`), numa pasta temporária vazia.
  - O ambiente é limpo (`env_clear`) e só passa uma lista branca de variáveis (HOME, PATH, locale, XDG…). [CÓDIGO] `providers.rs:113-170`
  - Timeout de 90 s e saída de até 4 MB (`providers.rs:224,364`).
- **Exceção**: um pedido "Ask Codex… / abre um thread no Codex" abre um thread persistente com `web_search="live"` e `--json`, em `~/…/ReflexDesk/Codex`. Antes, passa por um cartão de aprovação ("Codex · Read-only web search"). [CÓDIGO] `engine/codex_thread.rs:100-125`, `providers.rs:265-267`.
- **Modo assinatura do Claude Code**: [CÓDIGO] `providers.rs:306-322`
  - roda `claude -p --no-session-persistence --strict-mcp-config --setting-sources "" --tools "" --disable-slash-commands --permission-mode dontAsk --max-turns 1`;
  - imagem, quando há, vai por `stream-json`.
  - Também aceita `CLAUDE_CODE_OAUTH_TOKEN`. [DOC] README:193
- **APIs**: [CÓDIGO]
  - Gemini (`gemini-4-neon` ou `gemini-4-carbon`, `providers.rs:403-407`);
  - OpenAI (padrão `gpt-4.1-mini`), Anthropic (padrão `claude-sonnet-4-6`);
  - OpenRouter ou endpoint compatível (padrão `openai/gpt-4.1-mini`);
  - local por loopback (padrão `http://127.0.0.1:11434/v1` com `qwen3:0.6b`). Fonte: `settings.rs:318-327`.
  - O provedor de execução padrão no código é `Vessel::Gemini` (`settings.rs:304`). Na primeira execução, o app escolhe o provedor conforme a credencial que encontra. [DOC] V19
  - Endpoints remotos exigem HTTPS e recusam IP privado. [DOC] `SECURITY.md:37`
- **Voz** (`Speech`: `Fish, FishRealtime, Gemini, Duplex, Gemini4, Text`; padrão `Fish`): [CÓDIGO] `settings.rs:109-117,305`
  - Fish Audio Live 3, via Fish Agent: pacote `@fishaudio/agent-client` 1.2.1 (`package.json:22`). A CSP libera `*.livekit.cloud` e `*.fish.audio` (`tauri.conf.json:11`).
  - Fish Realtime: `wss://api.fish.audio/v1/realtime`.
  - Gemini Live: `models/gemini-live-1` e `models/gemini-4-live` (`voice.rs:235-237`).
  - Gemini Live Duplex: `gemini-live-duplex-1` via `wss://…/v1beta/interactions/live` (`voice/duplex.rs:35`, `voice/duplex/socket.rs:27`).
  - Tetos da sessão de voz: 5 min sem atividade e 30 min no máximo (`voice.rs:165-166`).
- **Pesquisa**: Firecrawl `https://api.firecrawl.dev/v2` (`firecrawl.rs:17`), com `FIRECRAWL_API_KEY`. [CÓDIGO]
- **Imagens do Studio**: `gemini-nano-banana-3:generateContent`, timeout de 150 s (`providers.rs:806`). [CÓDIGO] Embeddings da memória: `gemini-embedding-2` (`providers.rs:777`). [CÓDIGO]
- **Ponte MCP**: [CÓDIGO] `bridge.rs:53-77,120-144`, `mcp.rs:108-130`
  - escuta em `127.0.0.1:0` (porta aleatória, só loopback);
  - token Bearer UUID novo a cada início, comparado em tempo constante (`subtle::ct_eq`);
  - exige `Host` exato e recusa header `Origin` no `/mcp`;
  - corpo de até 32.000 bytes;
  - grava porta e token em `bridge.json`, por arquivo temporário trocado de uma vez.
  - Ferramentas: `status`, `stop`, `run_desktop_task` (sempre com cartão) e `research_with_firecrawl` (desligada por padrão).
- **Browser Guard** (extensão MV3): permissões `activeTab, scripting, storage`, host só `http://127.0.0.1/*`. Só consegue pedir para parar. [CÓDIGO] `browser-guard/manifest.json`.

## 6. Memória e fluxos salvos

- Fica tudo num SQLite: `workspace.sqlite` na pasta de dados (`~/Library/Application Support/ReflexDesk` ou `%LOCALAPPDATA%\ReflexDesk`), com WAL e `secure_delete=ON`. [CÓDIGO] `store.rs:104-113`, `settings.rs:558-563`.
- Tabelas: [CÓDIGO] `store.rs:118-173`
  - `facts` (memória: texto + embedding float32);
  - `conversation`, `chats`, `usage` (custo por modelo);
  - `workflows(name, payload JSON)`;
  - `workflow_repetitions(signature, runs)`.
  - Busca na memória por cosseno do embedding, ou por trigramas quando não há embedding (`store.rs:32-60,209-250`).
- **Oferta "depois de 2 sucessos": confere.** Cada execução verificada soma +1 na assinatura da tarefa. Quando a contagem chega **exatamente a 2**, aparece o aviso "This task has succeeded twice. Say 'remember how you did that'…". [CÓDIGO] `engine.rs:2418-2431`, `store.rs:374-375`. O app não salva sozinho: a pessoa precisa pedir (intenção `save_workflow`, `engine.rs:2290-2309`).
- Formato do workflow: `name, request, steps[{tool, operation, check}], follow_up`. Os dados digitados e o destino não são guardados. [CÓDIGO] `workflow.rs:16,65-73` e teste `workflow.rs:462`.
- **Acelera? Não há prova.** O workflow entra no prompt do planejador como "historical data", com a regra "cannot add actions, supply approval, or prove success" (`workflow.rs:54-58`). [CÓDIGO] Continua chamando o modelo. README:181 e VERIFICATION:192 dizem "not measured". [DOC]
  - **Divergência**: o REVERSE-ENGINEERING-GUIDE (linha 102) fala em "verified cheat sheet instead of rediscovering every click". O código e o README não dizem que pula passos.

## 7. Plataformas

- Tabela de capacidades no código: [CÓDIGO] `platform/mod.rs:69-120`
  - **macOS**: tudo ligado (controle do desktop, pausa por entrada, captura, lotes de abas, telas, janelas, comandos de sistema, Keychain).
  - **Windows**: controle do desktop, pausa e captura ligados; lotes de abas, telas, janelas e comandos de sistema **desligados**; Credential Manager ligado.
  - **Linux**: todas as capacidades de desktop **desligadas**. Sem cofre. Atalho global só sem Wayland (`WAYLAND_DISPLAY`).
- Windows: o código existe (`platform/windows.rs`, 975 linhas) e compila e passa testes no CI, mas "never run on a real desktop". [DOC] README:233, VERIFICATION:183.
- Linux: `platform/unsupported.rs` (63 linhas) é um adaptador vazio. Só `xdg-open` funciona, e só para endereço seguro. [CÓDIGO] O `docs/LINUX.md:10-23` confirma: compila, abre a interface (em tela virtual), chat, memória, pesquisa e Studio "expected, not exercised". Sem clicar e sem ler janelas. [DOC]
- Voz: "Works on the author's Mac. Not re-verified at a microphone for this release". [DOC] README:236.

## 8. Riscos

- **Build sem assinatura de editor e sem notarização** (Gatekeeper e SmartScreen vão reclamar). [DOC] README:279, VERIFICATION:191. No código, `build-macos-app.sh:84` assina com identidade local (`codesign --sign "$signer" --timestamp=none`), via `macos-signing.py`, só para o macOS guardar as permissões entre builds. Sem `notarytool`. [CÓDIGO]
- **Permissões pedidas no macOS**: Acessibilidade e Input Monitoring (para clicar e para o tap de teclado e mouse), Gravação de Tela (screenshot e OCR), Microfone e Apple Events (só para tema claro/escuro). [CÓDIGO] `src-rust/Info.plist:4-6`, [DOC] README:84. Rodando do código-fonte, a permissão vai para o **Terminal** que abriu o app. [DOC] README:86
- **Sem sandbox do sistema**: não há `.entitlements` no repo (find vazio), e `macOSPrivateApi: true` no Tauri (`tauri.conf.json:8`). É esperado para um app que controla outros apps, mas o processo roda com todos os poderes do usuário. [CÓDIGO]
- **Instalador**: NSIS em modo `currentUser`, MSI, DMG e ZIP (`tauri.conf.json:15-19`, `build.yml`). O CI só guarda artefatos; não há release publicada pelo workflow. [CÓDIGO]
- **Dependências**: 9 npm de runtime (Fish agent-client, DOMPurify, markdown-it, diff, fontes, ícones, Tauri API) e cerca de 30 crates. O lock do npm está fixo, e o CI usa `npm ci --ignore-scripts`, que não roda scripts de instalação. [CÓDIGO] `package.json:21-31`, `build.yml:62`.
- **Nome antigo "reflexdesk"**: está em 94 lugares no código e config (binário, pacote npm, identificador `app.reflexdesk.desktop`, pasta `ReflexDesk`, nome do servidor MCP `reflexdesk`, `mcp.rs:48`). README:281 explica que é para não perder permissões. [CÓDIGO]
- **Coisas para olhar com atenção**:
  - Sem `eval` e sem `new Function` no front. O front usa `innerHTML` com função `safe()` e DOMPurify, e a CSP tem `script-src 'self'`, `object-src 'none'` e `frame-src 'none'`. [CÓDIGO] `tauri.conf.json:11`
  - O app não baixa binário. O único download de instalador é no script de teste Linux (`scripts/linux-container-check.sh:23-25`: `curl … | bash` do NodeSource e rustup), que roda dentro de um container Docker. [CÓDIGO]
  - O **modo YOLO** autoriza compra sem cartão em pedido de voz ou digitado (texto da própria UI). É o maior risco de uso. [CÓDIGO] `layout.js:134`
  - Há um motor de compras e navegação com regras para amazon.ca, bestbuy.ca, youtube e x.com (Grok). Isso mostra que o app foi ajustado para os sites dos demos (lojas .ca; as medidas do doc foram feitas em Toronto). [CÓDIGO] `engine/shopping.rs`, `engine/retail/*`, `engine/grok.rs`
  - Histórico curto (40 h, 1 autor, primeiro commit de 65 mil linhas): ninguém de fora revisou ainda.

## 9. Teste de voz automático

> Os documentos `docs/VOICE-TESTING-PLAYBOOK.md` e `docs/REVERSE-ENGINEERING-GUIDE.md` citados nas seções 9 e 10 existem só no repositório original; não foram copiados para `app/`.

- O playbook (`docs/VOICE-TESTING-PLAYBOOK.md:8-20`) descreve o ciclo assim: [DOC]
  - o agente de código gera fala (`say` no macOS, espeak ou PowerShell) e toca no **alto-falante**;
  - o **microfone** real capta;
  - o agente lê os logs do back, a transcrição, a memória e os recibos de ferramenta;
  - corrige e roda de novo.
- O que mede: se a ferramenta certa disparou, correção no meio da frase, gravação e leitura da memória, e desligamento limpo (para parar a cobrança). [DOC]
- Roteiro de 4 falas: [DOC] `:34-45`
  1. aperto de mão;
  2. "salva lembrete amanhã… não, sexta ao meio-dia";
  3. "que dia ficou?";
  4. "encerra o teste".
- Regras do playbook: perfil isolado (`HOVER_DATA_DIR`), modo Safety, máximo de 3 rodadas e nota dada pelo estado gravado, nunca pela fala do assistente. [DOC] `:22-29,56-64`
- **Divergência**: o repo **não traz script do ciclo alto-falante → microfone**. O exemplo que existe, `src-rust/examples/audio_check.rs`, gera a fala com `say -o arquivo.aiff`, converte com ffmpeg para PCM 24 kHz e injeta direto no worklet de áudio do app, "without a real microphone, speakers" (linhas 1-2, 446-480). [CÓDIGO]
  - Esse exemplo mede tempos (`turn … ms`, `tool … ms`, `text … ms`) e se a ferramenta disparou.
  - O playbook é um prompt para o agente montar o ciclo; não é código entregue.
  - A própria VERIFICATION:186 marca a voz com microfone e alto-falante reais como "L, not run". [DOC]

## 10. REVERSE-ENGINEERING-GUIDE, os 6 passos

Resumo com minhas palavras. Tudo aqui é [DOC] (`docs/REVERSE-ENGINEERING-GUIDE.md`).

1. **Esperar 24 a 48 h e desmontar o demo.** Deixar a primeira onda de clones aparecer. Dar o vídeo e os prints do produto oficial a 2 ou 3 modelos (Claude Code, Codex, Gemini) e mapear 7 camadas: captura, juiz rápido, cérebro, voz/UI, ferramentas, memória de fluxos e freios. Fica com o "80% que você usa". (l. 21-37)
2. **Garimpar lacunas e repos.** Ver o que os primeiros usuários reclamam (Windows/Linux, usar assinatura própria, bloquear anônimo, voz de duas vias, memória de fluxo). Auditar de 3 a 6 repos abertos e pegar a melhor ideia de cada um, respeitando a licença. A lista inclui freefall, opensky, localdive, icode-dive, DeskDive e open-skydive. (l. 41-57)
3. **Arquitetura modular e caminho mais curto.** Cada camada atrás de um adaptador trocável. Ordem de preferência: CLI → MCP/API → scraper → árvore de acessibilidade + juiz rápido → pixel/screenshot só em último caso. (l. 61-79)
4. **Usar as assinaturas que você já paga.** Chamar os CLIs oficiais uma vez por pedido, sem ferramentas e com ambiente limpo, sem copiar credencial. Usar créditos do plano Google no Decision 2, Live e Studio. Manter sempre uma saída 100% local (Ollama/LM Studio, chave "Device only"). (l. 83-89)
5. **Camadas guiadas pela documentação oficial e um só trilho de ferramentas.** Dar ao agente a doc atual de cada API e exigir teste com servidor de mentira antes de gastar. Juntar juiz rápido com voz full-duplex. Voz e texto usam as mesmas ferramentas e o mesmo freio em Rust. Tarefa que deu certo 2 vezes vira workflow. (l. 93-102)
6. **Teste sem ninguém na frente (alto-falante → microfone)**, como na seção 9, com teto de rodadas e desligamento automático. (l. 106-115)

O guia ainda traz 6 prompts prontos, um por fase (l. 121 em diante).

## 11. Telas e ilustrações para vídeo

Em `docs/img/`, pelo alt text do README e do INTEGRATIONS e pelo tipo de arquivo. Vale para todas as capturas PNG: o README:173,324 diz que são **telas do app rodando com dados de exemplo, das fixtures de teste da UI**. Os SVGs são **ilustrações** originais, também sob MIT.

| Arquivo | O que mostra | Tipo |
| --- | --- | --- |
| `hover-hero.svg` | Animação: o Hover clica em "Unread" numa caixa de entrada e 4 e-mails viram 2 | Ilustração animada (exemplo) |
| `hover-still.png` | Quadro parado da mesma cena | Ilustração (exemplo) |
| `how-a-click-is-decided.svg` | Acha o botão Unread → regras locais permitem, perguntam ou bloqueiam → confere o filtro | Ilustração/diagrama |
| `decision-routing.svg` | Fluxo detalhado: comandos locais → intenção → guard Rust → entrada verificada | Diagrama |
| `take-control.svg` | Mexer o mouse ou digitar pausa; Esc duas vezes para | Ilustração |
| `connections-map.svg` | 3 caminhos: assinatura por CLI, chave de API ou modelo local | Diagrama |
| `morning-news.svg` | Exemplo de workflow salvo "Morning news" | Ilustração (exemplo) |
| `hover-dark.svg`, `hover-light.svg` | Logo e letreiro | Marca |
| `command-bar.png` | Barra flutuante com "Open Notes", Codex CLI escolhido, modo Safety | Captura com fixture |
| `approval-card.png` | Cartão de aprovação de uma **transferência de exemplo** (valor, motivo, Cancelar / Aprovar uma vez) | Captura com fixture (valor fictício) |
| `access.png` | Desktop access: Incognito shield ligada, imagens e prévias desligadas | Captura com fixture |
| `console-session.png` | Console: campo de pedido, Safety, atividade recente, ferramentas Research/Studio/Code/Memory | Captura com fixture |
| `voice-workspace.png` | Voz: medidor do microfone e da resposta, transcrição, pesquisa concluída | Captura com fixture |
| `connections.png` | Connections: modelo de execução, assinaturas ChatGPT e Claude, política de conexão | Captura com fixture |
| `google-workspace.png` | Memory & Workspace com Google Workspace ligado e botão Sign in with Google | Captura com fixture |
| `antigravity.png` | "Connect an MCP client" com Antigravity CLI escolhido e botão Copy | Captura com fixture |
| `public/firecrawl.png` | Logo do Firecrawl usado na UI | Marca de terceiro (cuidado ao usar) |

As ilustrações pequenas da UI em si são SVGs gerados por `scripts/illustrations.mjs`, sem imagem externa. [CÓDIGO]

---

## Divergências README × código (resumo)

1. **Testes**: o doc diz 66 JS e 264 Rust; o grep acha cerca de 64 e cerca de 268. Bate de perto. Não rodei.
2. **"Codex: tools and file access off for every call"**: vale para a chamada comum. O thread "Ask Codex" liga `web_search="live"`, depois de um cartão de aprovação.
3. **Teste de voz alto-falante → microfone**: o repo não tem esse script. O `audio_check` injeta áudio sintético direto, sem ar.
4. **Workflows**: o guia de engenharia reversa sugere que o workflow evita redescobrir os cliques. O código só dá uma dica ao planejador, e o README admite que a aceleração não foi medida.
5. **Teto de 12 passos e orçamento diário de US$ 1 do Decision 2**: estão no código e não aparecem no README.
6. **Provedores padrão no código**: Gemini como execução, Fish como voz, e modelos padrão `gpt-4.1-mini` e `claude-sonnet-4-6`. O README não diz quais são os padrões.
