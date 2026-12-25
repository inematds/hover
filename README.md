# Hover: o Jarvis aberto que faz o que o Skydive faz (kit grátis do INEMA)

[![Hover: o Jarvis aberto que faz o que o Skydive faz](guia/assets/banner.jpg)](https://inematds.github.io/hover/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O **Hover** é um assistente aberto e grátis que flutua por cima dos seus apps. Você fala ou digita, ele acha o botão,
confere a ação e mostra o que mudou. É o mesmo tipo de agente do **Skydive**, o modo do ChatGPT que mexe no Mac, que
custa a partir de 100 dólares por mês. A diferença é que no Hover você escolhe o cérebro: a sua assinatura do ChatGPT
(pelo Codex) ou do Claude (pelo Claude Code), uma chave de API ou um modelo no seu computador. Ele também conversa por
voz e deixa você interromper. Depois de acertar uma tarefa duas vezes, ele guarda os passos.

Este repositório traz:

- **o código do Hover** na pasta [`app/`](app/) (versão 0.9.1, de 22/12/2026, licença MIT, com o aviso de copyright original);
- **a análise do código em português** ([ANALISE.md](ANALISE.md)): como ele decide cada clique, os freios, o que sai
  do computador e os riscos, cada fato com o arquivo de onde veio;
- **a comparação** com o Skydive e com mais 5 projetos abertos do mesmo tipo ([COMPARACAO.md](COMPARACAO.md));
- **um kit em Python**, só com a biblioteca padrão, que não instala nem roda o Hover:

| Comando | O que faz |
|---|---|
| `comparar` | Hover × Skydive × FreeFall × OpenSky × 3 open-skydive: quem atende o seu caso (sistema, assinatura, voz local…) |
| `montar` | as 5 peças do Hover (cérebro, decisão do clique, voz, pesquisa, imagem): qual usar e o que precisa de chave |
| `portao` | as 5 perguntas antes de um clique, para **qualquer** agente: PERMITIR, PERGUNTAR ou BLOQUEAR |
| `fluxos` | guarda os passos de uma tarefa que deu certo 2 vezes (sem guardar senha) |
| `voz` | teste de voz que roda sem você: um agente faz o papel do usuário e o kit confere o gabarito |
| `raiox` | nota de 0 a 10 para qualquer repositório de agente, antes de instalar (mede se dá para conferir) |

> A gente **leu** o código do Hover e dos outros, e rodou o kit. O Hover, rodamos só num Windows 11 real, em testes curtos das versões 0.8.10 e 0.9.1. O Skydive, não testamos.
> Os números de velocidade e custo citados são do próprio projeto, medidos num Mac e numa janela de teste.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/hover/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=Qx4TcutqazY

🎬 Vídeo: https://www.youtube.com/watch?v=CH-WsVM771E

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA

```text
Leia o repositório https://github.com/inematds/hover (o README, o ANALISE.md, o COMPARACAO.md e a pasta kit).
Me explique em linguagem simples o que o Hover faz, como ele decide cada clique, o que sai do meu computador,
quanto custa e os riscos. Não instale nada antes do meu sim. Primeiro me pergunte: qual é o meu computador (Mac,
Windows ou Linux), se eu tenho assinatura do ChatGPT ou do Claude, se eu aceito pagar API e se eu quero que nada
da tela saia do computador. Baixe o repositório numa pasta minha, rode os testes do kit e me mostre que passaram.
Rode "python3 -m kit comparar" e "python3 -m kit montar" com as minhas respostas e me explique o resultado.
Só depois, com o meu sim, me guie para instalar o Hover (instalador ou pasta app/), um passo por vez, numa conta de
teste do computador, no modo Segurança e com a tecla Esc duas vezes como freio.
```

## Skydive × Hover

| | Skydive (OpenAI) | Hover |
|---|---|---|
| Preço | plano ChatGPT Pro, a partir de 100 dólares/mês | app grátis + a IA que você escolher |
| Cérebro | modelo da OpenAI | sua assinatura (Codex ou Claude Code), API ou modelo local |
| Conversa | voz ou texto | voz que ouve enquanto fala (Fish Audio ou Gemini, pagas por uso) |
| Lembra como fez | não | fluxos salvos depois de 2 acertos |
| Como acha o botão | modelo próprio | lê os rótulos da janela; o Decision 2 do Google responde 5 perguntas por clique |
| Instalador assinado | sim | no Mac, sim (desde a 0.8.12); no Windows há instalador, sem assinatura |
| Sistemas | Mac | Mac (Windows experimental: no nosso teste num Windows 11 real, ele só clicou e digitou depois de uma correção nossa, que está em app/; no Linux, só uma prévia no Hyprland, que você precisa ligar) |

## Hover × os outros abertos (lido em 20/12/2026; Hover em 22/12/2026)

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

A nota é o raio-x do kit: mede se dá para **conferir** o código (código de verdade, licença, testes, freios, para onde
manda dados), não se o programa é seguro. "Fluxos" = memória ou fluxos salvos. Fatos e fontes: [COMPARACAO.md](COMPARACAO.md).

**Só o Hover tem:** pesquisa na web pelo Firecrawl, imagens no Studio, Gmail e Agenda, bloqueio de janela anônima
ligado de fábrica e uma extensão de navegador que procura texto escondido dando ordens à IA.
**O Hover não tem:** voz transcrita no próprio computador, instalador assinado no Windows, controle no Linux fora do Hyprland.

## O que mudou da 0.8.10 para a 0.9.1

A pasta `app/` foi atualizada em 22/12/2026, com 61 alterações do projeto original. O que muda para você:

- **Instalador pronto** para Mac (assinado, segundo o projeto) e Windows (sem assinatura).
- **Freios:** parar e Esc duas vezes cancelam o pedido também enquanto o Hover decide. Se algo interrompe depois do seu sim, ele espera e confere o alvo de novo.
- **Windows:** só abre programas que reconhece e não tira print quando não consegue ler a janela inteira.
- **Linux:** clica no Hyprland, em prévia que você precisa ligar.
- **Voz:** teste de microfone antes da chamada e botão de segurar para falar (é preciso ligar **Start calls muted**).
- **Celular:** pedir um clique pelo telefone e aprovar no computador (prévia).
- **O que não mudou no código:** 45 segundos para aprovar, Esc duas vezes em até 480 ms, 12 passos por tarefa e as mesmas notas de corte das 5 perguntas.

## O que este repositório tem e o projeto original não

A pasta `app/` é o código deles, com duas correções nossas para o Windows e três ajustes pequenos (uma chave falsa de teste montada na hora, o README sem os links de três documentos que não copiamos e esses documentos de fora). O que é nosso:

- **Duas correções para o Windows**, em `app/src-rust/src/platform/windows.rs`: esperar a troca de janela em vez de desistir (sem isso, ele não clicou nem digitou em outro programa no nosso teste) e reconhecer a área de texto do Bloco de Notas do Windows 11.
- **Um teste do app real num Windows 11 de verdade**, com assinatura do ChatGPT, conversa, cliques, digitação, cartão de aprovação e os freios. O registro de testes deles ainda marca o uso geral no Windows como não testado; lá só há um relato com janelas de teste.
- **Um defeito que eles não registram:** o pedido em português não virou ação ("abra o Bloco de Notas" voltou só com instruções). No código da 0.9.1 não achamos regra em português.
- **O kit em Python**, que vale para qualquer agente: comparar 7 projetos, as 5 perguntas antes do clique, a nota de 0 a 10 do repositório e o gabarito do teste de voz.
- **A análise do código com arquivo e linha**, inclusive onde a documentação deles e o código não batem.
- **O passo a passo para testar num Windows pela rede**, e tudo em português, inglês e espanhol.

**Onde eles estão na frente:** instaladores, controle no Linux, celular, voz e o teste automático do app a cada mudança.

## Quanto custa

O guia, o kit e o código do Hover são grátis. Para usar o Hover, você escolhe a IA: a assinatura do ChatGPT ou do Claude que você já tem, uma chave de API, que pode cobrar por uso, ou um modelo no seu computador. Voz e pesquisa são opcionais e pagas por uso: confira o preço no site oficial.

- **🧠 IA:** Explicar o kit e guiar a instalação. No Hover, a IA planeja e escreve cada pedido. Pela assinatura, tudo isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** As seis ferramentas do kit e os testes rodam no seu computador, sem IA e sem internet. O programa do Hover também é grátis.
- **🔌 Serviço externo:** Opcionais, com chave sua: Google (cliques, voz e imagem), Fish Audio (voz), Firecrawl (pesquisa) e outras APIs de IA. Podem cobrar por uso.

## O que vem no kit

Este kit serve para você entender o Hover por dentro, comparar com o Skydive e mais 5 projetos abertos e decidir, antes de instalar, se ele combina com o seu caso. Para isso, você recebe:

**As peças principais**

- **[Análise do Hover em português](ANALISE.md)**: explica como ele decide cada clique, quais freios tem, o que sai do computador e os riscos, com a fonte no código.
- **[Comparador de projetos](kit/comparar.py)**: mostra quais dos 7 projetos atendem o seu sistema, a sua assinatura e o que você quer, e o que falta em cada um.
- **[Montador de peças](kit/montar.py)**: indica o que usar para cérebro, clique, voz, pesquisa e imagem, com o tipo de custo e o que sai do computador.
- **[Portão das 5 perguntas](kit/portao.py)**: confere a descrição de uma ação do agente e responde: permitir, perguntar ou bloquear. É um freio a mais, não garantia.
- **[Fluxos salvos](kit/fluxos.py)**: guarda os passos de uma tarefa que deu certo 2 vezes e recusa os que parecem ter senha, chave ou número de cartão.
- **[Teste de voz](kit/testevoz.py)**: traz 5 falas de teste e confere, no registro da conversa do seu agente, o que passou e o que falhou.
- **[Raio-x de repositório](kit/raiox.py)**: dá nota de 0 a 10 para o código de um agente já baixado. Mede se dá para conferir, não se é seguro.

**O que vem junto**

- **[Código do Hover](app/)**: traz a cópia do código aberto do Hover, licença MIT, com duas correções nossas para o Windows. O kit não o instala.
- **[Comparação detalhada](COMPARACAO.md)**: mostra, projeto por projeto, os fatos lidos no código do Hover e de mais 5 abertos, com ponto forte e ponto fraco.
- **[Playbook com pedido pronto](PLAYBOOK.md)**: ensina a montar o kit da pasta vazia, em 9 passos, com um texto para colar no Claude Code ou no Codex.
- **[Exemplos prontos](exemplos/)**: traz uma compra, uma página com ordem escondida para a IA e um registro de voz, para você ver o kit respondendo.
- **[Testes do kit](tests/)**: confere com 66 testes automáticos se as ferramentas do kit seguem as regras. Não testa o Hover.

## O processo, do início ao fim (9 passos)

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a sua IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar | `git clone https://github.com/inematds/hover && cd hover` | 🤖 |
| 2 | Testar o kit | `python3 -m unittest discover -s tests -t .` → `Ran 66 tests … OK` | ⚙️ |
| 3 | Ler a análise | [ANALISE.md](ANALISE.md): clique, freios, o que sai, riscos | 🧠 |
| 4 | Comparar | `python3 -m kit comparar --sistema mac --assinatura claude` (ou `--sistema linux`, `--quero voz_local,mcp`) | ⚙️ |
| 5 | Montar as peças | `python3 -m kit montar --assinatura claude` (ou `--google --fish --firecrawl`, `--local --privado`) | ⚙️ |
| 6 | Raio-x | `python3 -m kit raiox app` → nota de 0 a 10 e os pontos para ler | ⚙️ |
| 7 | Portão em qualquer agente | `python3 -m kit portao exemplos/acao-pagar.json` → `PERGUNTAR` (código de saída 1; 3 = bloquear) | ⚙️ |
| 8 | Teste de voz | `python3 -m kit voz roteiro` (falas) → seu agente roda → `python3 -m kit voz conferir registro.json` | 🤖 + ⚙️ |
| 9 | Instalar e usar (melhor no Mac) | instalador do projeto original, ou `cd app && npm ci --ignore-scripts && npm run dev`, numa conta de teste, modo Segurança, Esc duas vezes | 🧠 |

---

## Instalar o Hover em cada sistema

Há dois caminhos. **Instalador pronto** (Mac e Windows): baixe na [página de versões do projeto original](https://github.com/promptadvisers/hover/releases/latest). **Compilar o código** da pasta `app/`: a primeira vez leva de 5 a 10 minutos e ocupa uns 4 GB; no Linux é o único jeito, e **no Windows é o que recomendamos**, porque o instalador oficial da 0.9.1 não tem a nossa correção. Os passos abaixo saem da documentação e do código do Hover 0.9.1. **Rodamos o Hover só num Windows 11 real, em testes curtos em 20/12 e 22/12/2026, sempre compilando o código (resultado abaixo); no Mac e no Linux, não.** Use uma conta de teste do computador, sem banco e e-mail abertos.

| Instalador da 0.9.1 | Assinatura do fabricante | O que conferimos em 22/12/2026 |
|---|---|---|
| Mac (`Hover-macOS.dmg`) | o projeto diz que é assinado e aprovado pela Apple | o arquivo bate com o código de conferência publicado (SHA-256) e com o atestado de origem do GitHub |
| Windows (`x64-setup.exe` e `arm64-setup.exe`) | não tem: o Windows pode avisar "editor desconhecido" ou barrar | os dois batem com o SHA-256 e com o atestado do GitHub |

Não abrimos nem instalamos esses arquivos. Para conferir o seu download, siga [app/docs/RELEASES.md](app/docs/RELEASES.md). Se o Windows barrar, não desligue a proteção: compile pelo código.

| | Mac (14 ou mais novo) | Windows 10 e 11 | Linux |
|---|---|---|---|
| Clica e digita nos outros apps | sim | no nosso teste, só com a correção que está em `app/`; no original, falhou nas 6 tentativas | só no Hyprland, em prévia que você liga; o projeto testou com janelas de teste |
| Pausa ao mexer o mouse, para com Esc duas vezes | sim | sim no nosso teste, com mouse e teclado simulados | só na prévia do Hyprland, sem conferência com teclado e mouse de verdade |
| Conversa, pesquisa, Studio, ponte MCP | sim | a conversa funcionou no nosso teste; pesquisa, Studio e ponte MCP ninguém conferiu | esperado, ninguém conferiu |
| Onde guarda as chaves | Keychain | Gerenciador de Credenciais | só variável de ambiente ou `~/.env` |

**Para compilar, em todos:** Node.js 24 ou mais novo e Rust 1.95 ou mais novo (instale o Rust pelo `rustup`).

### Mac

**Com o instalador:** abra o `Hover-macOS.dmg`, arraste o Hover para Aplicativos e siga para as permissões (passo 4). A permissão vai para o próprio Hover.

**Pelo código:**

1. No Terminal: `xcode-select --install` (ferramentas de compilação da Apple).
2. Instale o Node.js 24+ (site do Node ou `brew install node`) e o Rust (`curl https://sh.rustup.rs -sSf | sh`).
3. Baixe e rode:
   ```sh
   git clone https://github.com/inematds/hover && cd hover/app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
4. Dê as permissões em **Ajustes do Sistema > Privacidade e Segurança**: **Acessibilidade** e **Monitoramento de
   Entrada** (para clicar e digitar), **Gravação de Tela** (para prints) e **Microfone** (para voz). Rodando pelo
   código, a permissão vai para o **Terminal** que abriu o Hover, não para o Hover.
5. Quer um app de verdade, com permissões que não se perdem a cada compilação? `python3 scripts/macos-signing.py init`
   e depois `scripts/build-macos-app.sh`.

### Windows (experimental)

**Com o instalador:** veja o tipo do processador em Configurações > Sistema > Sobre. Intel ou AMD usa o `x64`; Snapdragon usa o `arm64`. Rode o instalador e abra o Hover pelo menu Iniciar.

**Pelo código:**

1. Instale o **Visual Studio Build Tools** com "Desenvolvimento para desktop com C++" (traz o MSVC e o Windows SDK).
   O **WebView2** já vem no Windows 11; no 10, instale pelo site da Microsoft.
2. Instale o Node.js 24+ e o Rust (`rustup-init.exe` do site do Rust).
3. No PowerShell:
   ```powershell
   git clone https://github.com/inematds/hover; cd hover\app
   npm ci --ignore-scripts --no-audit --no-fund
   npm run dev
   ```
   No PowerShell, se o npm for barrado pela política de scripts, use npm.cmd no lugar de npm.
4. Não há permissões para dar, como no Mac. Algumas funções ficam desligadas no Windows: lotes de abas, controle de monitores, comandos de janela e comandos do sistema. Desde a 0.9.0, o Hover só abre no Windows os programas que ele reconhece; se não abrir, abra você e peça de novo.
5. Instalador próprio (sem assinatura, o SmartScreen avisa):
   `npm run bundle -- --bundles nsis,msi --target x86_64-pc-windows-msvc --ci`.

**Nosso teste num Windows 11 real (22/12/2026, versão 0.9.1).** Conta de teste, modo Segurança, cérebro Codex pela assinatura do ChatGPT, um computador só. Um primeiro teste, em 20/12, foi na 0.8.10.

- Compilou com Node 24, Rust 1.100 e Visual Studio Build Tools 2022. No PowerShell, o npm foi barrado pela política de scripts; npm.cmd resolveu. Ctrl + Alt + Espaço abriu a barra, já com Codex e o modo Segurança (Safety), e ele respondeu perguntas.
- **Na versão original, ele não conseguiu agir em outro programa:** nas 6 tentativas de clicar ou digitar, parou com "O identificador da janela é inválido". A causa: ao trocar de janela, o Windows fica cerca de 1 milésimo de segundo sem janela ativa, e o Hover desistia nesse instante. Abrir o Bloco de Notas ("Open Notepad") funcionou.
- **Com a nossa correção, ele agiu:** clicou no botão pedido, digitou "hello" num campo e no Bloco de Notas e fez uma tarefa de 3 cliques na ordem. Digitar sempre pediu aprovação; um dos cliques também.
- **Os freios funcionaram:** Esc duas vezes parou a tarefa enquanto ele pensava, com o cartão aberto e no meio dos 3 cliques. Mexer o mouse pausou, e o botão Resume continuou. Com o cartão aberto, mexer o mouse não pausa. O mouse e o teclado foram simulados por um programa, não por uma pessoa.
- **O que não funcionou:** pedido em português ("escreva ola no Bloco de Notas") volta só com instruções. A lista de 1 a 40 no Bloco de Notas também não saiu: num pedido, ele devolveu o texto para copiar; no outro, recusou texto de várias linhas. Peça em inglês, começando pelo verbo: "type hello in Notepad".
- Passaram os 327 testes em Rust do projeto, já com a nossa correção, e o teste deles com janelas no Windows. A barra do Hover não aparece em capturas de tela, a não ser com HOVER_ALLOW_CAPTURE=1.

### Linux (prévia: só clica no Hyprland)

1. Ubuntu ou Debian:
   ```sh
   sudo apt-get install -y build-essential pkg-config file curl \
     libwebkit2gtk-4.1-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev libxdo-dev patchelf xdg-utils \
     grim at-spi2-core
   ```
   Fedora e Arch: lista em [app/docs/LINUX.md](app/docs/LINUX.md).
2. Node.js 24+ e Rust, depois os mesmos `git clone`, `npm ci` e `npm run dev`.
3. No Linux devem funcionar, mas ninguém conferiu: a conversa com o modelo, a memória, a pesquisa, o Studio e a ponte MCP. O atalho global só funciona no X11 (no Wayland, não).
4. **Para ele clicar e digitar:** só no Hyprland 0.55 ou mais novo, abrindo com `HOVER_HYPRLAND_CONTROL=1 npm run dev`. O projeto só testou com janelas de teste: use uma sessão separada. Nos outros ambientes, ele não lê nem controla outras janelas.

**Conferir o que o Hover enxerga**, sem abrir o app (na pasta `app/`):
`cargo run --manifest-path src-rust/Cargo.toml --bin reflexdesk -- doctor`. Lista os modelos, as chaves e os
servidores locais que ele encontrou.

## Usar o Hover

1. **Ligar um cérebro.** Abra **Console > Connections > Execution** e escolha um:
   - **Codex CLI** (login do ChatGPT) ou **Claude Code** (login do Claude): usa a sua assinatura, pelo programa
     oficial instalado e logado no seu computador. O Hover desliga as ferramentas deles em cada chamada.
   - **Chave de API** da OpenAI, da Anthropic, do Google, do OpenRouter, ou um modelo local (Ollama, LM Studio).
     Modelo local pequeno planeja mal.
   - **Device only** mantém os pedidos do modelo no computador.
2. **Abrir a barra.** Mac: <kbd>Option</kbd> + <kbd>Espaço</kbd>. Windows e Linux: <kbd>Ctrl</kbd> + <kbd>Alt</kbd>
   + <kbd>Espaço</kbd>. Se o atalho já for de outro programa, troque com `HOVER_SHORTCUT="Ctrl+Shift+H"` ou clique no
   ícone da barra de menus (no Windows, na bandeja do sistema).
3. **Primeiro pedido, no modo Segurança (no app, Safety):** no Mac, "Open Notes" e depois "type hello" (peça em inglês: no nosso teste, o pedido em português não virou ação); no Windows, comece com uma pergunta e depois peça "type hello in Notepad"; no Linux, só uma pergunta por texto. Antes de enviar, comprar, apagar ou mudar acesso, aparece um cartão com 45 segundos para você aprovar ou cancelar.
4. **Os freios (no Mac, segundo o projeto; no Windows, testamos o mouse e o Esc simulados, com a nossa correção; no Linux, só na prévia do Hyprland):** mexer o mouse ou digitar pausa o Hover, e Esc duas vezes rápido para a tarefa. Desde a 0.9.0, o botão de parar e o Esc duas vezes valem também enquanto o Hover ainda decide o que fazer. Se a pausa vier depois do seu sim, escolha Resume dentro dos 45 segundos: ele confere o alvo de novo antes de agir. A janela anônima fica bloqueada por padrão (dá para desligar); o gerenciador de senhas e o campo de senha ficam sempre bloqueados.
5. **Tarefas maiores, no Console:** pesquisa na web (precisa de chave do Firecrawl), tabela exportada, imagem no
   Studio (precisa de chave do Google AI Studio).
6. **Voz (opcional):** Fish Audio (chave da Fish) ou Gemini Live (chave do Google). Sem chave, você usa por texto.
   Use fone de ouvido. Antes da chamada, dá para testar o microfone; para usar o botão
   de segurar para falar (**Hold to talk**), ligue antes **Start calls muted** em **Connections > Voice** e salve. Sem isso,
   a chamada começa com o microfone aberto.
7. **Fluxo salvo:** depois de uma tarefa dar certo duas vezes, o Hover oferece guardar ("Salve este fluxo como
   Manchetes do dia"). Ele guia os próximos passos, mas não aprova nada sozinho e não tem ganho de velocidade medido.
8. **Ligar seu agente ao Hover (opcional):** **Connections > Integrations > Local bridge > Start bridge** liga o
   Claude Code, o Codex ou o VS Code às ferramentas do Hover. Cada ação na tela pedida por eles espera o seu sim.
   Existe uma opção, desligada de fábrica, que dispensa o cartão nos passos de rotina no modo YOLO: deixe desligada.
9. **Celular (prévia, opcional):** pelo Tailscale, você pede no telefone o clique num botão e aprova no computador. O
   telefone não vê a tela nem aprova. O próprio projeto ainda não testou com um aparelho de verdade.

**A chave do Google** (`GOOGLE_API_KEY`) liga a Decisão 2 (a checagem de cada clique), a voz do Gemini e as imagens.
Entrar com o Google pelo Antigravity (`agy login`) só liga o agente dele às ferramentas do Hover; não libera nada disso.

**Desinstalar:** apague a pasta e os dados. Mac: `~/Library/Application Support/ReflexDesk` e os itens
`app.reflexdesk.desktop` do Keychain. Windows: `%LOCALAPPDATA%\ReflexDesk` e as credenciais
`app.reflexdesk.desktop/` no Gerenciador de Credenciais.

---

## Testar o Hover num Windows pela rede (SSH)

Para quem quer deixar o seu agente (Claude Code ou Codex, rodando em outro computador) instalar e testar o Hover
num Windows. O controle do Windows é experimental, e o nosso teste conferiu só uma parte: use uma máquina e uma conta
separadas.

**Um ponto que muda o jeito de testar:** um programa aberto pelo SSH roda numa sessão sem tela. O Hover precisa
enxergar a área de trabalho, então aberto direto pelo SSH ele não vê nem clica. O SSH serve para instalar, compilar e
ler registros. Para rodar o Hover, abra-o dentro da sessão logada na tela, por exemplo com uma tarefa agendada
(`schtasks /create ... /it` e `schtasks /run`), e confira o que aconteceu por prints.

**Rede:** use uma rede privada entre as máquinas (Tailscale, ZeroTier ou a rede da casa). Não abra a porta 22 para
a internet.

1. **Conta de teste.** Configurações > Contas > Outros usuários > Adicionar conta > "Não tenho as informações de
   entrada dessa pessoa" > "Adicionar um usuário sem uma conta Microsoft". Escolha um nome (aqui, `<usuario-teste>`)
   e uma senha. Depois, em Outros usuários, mude o tipo da conta para **Administrador** (a instalação do Node, do
   Rust e do Build Tools pede isso). Não abra banco nem e-mail nessa conta.
2. **PowerShell como Administrador.** Botão direito no menu Iniciar > Terminal (Administrador).
3. **Ligar o servidor SSH:**
   ```powershell
   Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
   Start-Service sshd
   Set-Service sshd -StartupType Automatic
   New-ItemProperty -Path "HKLM:\SOFTWARE\OpenSSH" -Name DefaultShell -Value "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -PropertyType String -Force
   Get-NetFirewallRule -Name OpenSSH-Server-In-TCP | Select Enabled, Profile
   ```
   Deve aparecer `Enabled: True`. Se a regra não existir:
   `New-NetFirewallRule -Name OpenSSH-Server-In-TCP -DisplayName "OpenSSH" -Protocol TCP -LocalPort 22 -Action Allow`
4. **Pegar a chave pública** no computador de onde o agente vai entrar: `cat ~/.ssh/id_ed25519.pub` (uma linha que
   começa com `ssh-ed25519`). Se não existir, crie com `ssh-keygen -t ed25519`. Só a parte `.pub` sai da máquina;
   a chave privada nunca.
5. **Cadastrar a chave no Windows** (conta de administrador lê as chaves deste arquivo, não da pasta do usuário):
   ```powershell
   $k = 'COLE-A-LINHA-ssh-ed25519-AQUI'
   Add-Content -Path C:\ProgramData\ssh\administrators_authorized_keys -Value $k
   icacls C:\ProgramData\ssh\administrators_authorized_keys /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
   Restart-Service sshd
   ```
6. **Deixar a máquina pronta.** Na tomada e sem suspender (`powercfg /change standby-timeout-ac 0`), com a rede
   privada ligada e **logada na conta de teste pela tela**. O Hover roda na área de trabalho dessa sessão.
7. **Entrar e testar.** Do outro computador: `ssh <usuario-teste>@<ip-da-maquina>`. Instale o que está em
   [Windows (experimental)](#windows-experimental), compile, ligue o Codex ou o Claude Code (o login é feito pela tela,
   por você) e comece no modo Segurança: uma pergunta por texto, depois abrir um app e digitar. Teste os freios: Esc
   duas vezes e mexer o mouse. Durante o teste, não use o mouse dessa máquina, porque mexer nele pausa o Hover.
8. **Desligar depois.** No PowerShell de Administrador:
   `Stop-Service sshd; Set-Service sshd -StartupType Disabled`. Apague a linha da chave em
   `C:\ProgramData\ssh\administrators_authorized_keys` e, se quiser, a conta de teste.


Dicas do nosso teste: o Hover só enxerga a tela se a conta de teste estiver na tela e desbloqueada (tela de bloqueio = print preto); uma janela de Área de Trabalho Remota em foco recebe todas as teclas, inclusive o atalho do Hover, então tire o foco dela antes; para conferir por print, abra o Hover com HOVER_ALLOW_CAPTURE=1; programas instalados por outra conta (como o npm global) podem não estar no PATH da conta de teste.

---

## Instalação técnica

Só precisa de **Python 3.10+**. O kit não tem dependências e não baixa nada.

```bash
git clone https://github.com/inematds/hover && cd hover
python3 -m unittest discover -s tests -t .
python3 -m kit comparar --tabela
python3 -m kit montar --assinatura codex
python3 -m kit portao exemplos/acao-injecao.json      # BLOQUEAR: texto escondido dando ordens
python3 -m kit fluxos /tmp/fluxos.json registrar "abrir as manchetes do dia" "abrir o site" "!fechar o cookie" "abrir 5 manchetes"
python3 -m kit voz conferir exemplos/registro-voz.json
python3 -m kit raiox app
```

Para o **portão**, a ação é um JSON com `pedido`, `alvo` (rótulo do botão), `candidatos` (rótulos que casam),
`texto_pagina`, `janela`, `anterior_ok`, `modo` (`seguranca` ou `yolo`) e `origem` (`voce` ou `externo`). Regras
simples não pegam tudo: o portão é um freio a mais, não uma garantia.

Para **compilar o Hover** (pasta `app/`): Node.js 24+, Rust 1.95+ e, no Mac, as ferramentas de linha de comando do
Xcode. Leva de 5 a 10 minutos e uns 4 GB na primeira vez. Instruções completas em [app/README.md](app/README.md).

## Estrutura

```text
hover/
├── app/              código do Hover 0.9.1 (MIT, copyright original em app/LICENSE)
├── kit/              comparar, montar, portao, fluxos, testevoz, raiox (Python puro)
├── tests/            66 testes
├── exemplos/         ações e registro de voz de exemplo
├── ANALISE.md        o código do Hover explicado, com fontes
├── COMPARACAO.md     Hover × 5 abertos, fato a fato
├── PLAYBOOK.md       da pasta vazia ao kit funcionando
└── guia/             landing + guia PT/EN/ES (GitHub Pages)
```

## Licença

Kit, análise e guia: MIT (INEMA). A pasta `app/` segue a sua própria licença MIT, com o aviso de copyright original
em [app/LICENSE](app/LICENSE).
