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

- **o código do Hover** na pasta [`app/`](app/) (versão 0.8.10, licença MIT, com o aviso de copyright original);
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

> A gente **leu** o código do Hover e dos outros, e rodou o kit. **Não testamos** o Hover nem o Skydive num computador.
> Os números de velocidade e custo citados são do próprio projeto, medidos num Mac e numa janela de teste.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/hover/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA

```text
Leia o repositório https://github.com/inematds/hover (o README, o ANALISE.md, o COMPARACAO.md e a pasta kit).
Me explique em linguagem simples o que o Hover faz, como ele decide cada clique, o que sai do meu computador,
quanto custa e os riscos. Não instale nada antes do meu sim. Primeiro me pergunte: qual é o meu computador (Mac,
Windows ou Linux), se eu tenho assinatura do ChatGPT ou do Claude, se eu aceito pagar API e se eu quero que nada
da tela saia do computador. Baixe o repositório numa pasta minha, rode os testes do kit e me mostre que passaram.
Rode "python3 -m kit comparar" e "python3 -m kit montar" com as minhas respostas e me explique o resultado.
Só depois, com o meu sim, me guie para compilar o Hover a partir da pasta app/, um passo por vez, numa conta de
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
| Instalador assinado | sim | não: você compila o código |
| Sistemas | Mac | Mac (Windows experimental, nunca rodou num desktop real; Linux não clica) |

## Hover × os outros abertos (lido em 20/12/2026)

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

A nota é o raio-x do kit: mede se dá para **conferir** o código (código de verdade, licença, testes, freios, para onde
manda dados), não se o programa é seguro. "Fluxos" = memória ou fluxos salvos. Fatos e fontes: [COMPARACAO.md](COMPARACAO.md).

**Só o Hover tem:** pesquisa na web pelo Firecrawl, imagens no Studio, Gmail e Agenda, bloqueio de janela anônima
ligado de fábrica e uma extensão de navegador que procura texto escondido dando ordens à IA.
**O Hover não tem:** voz transcrita no próprio computador, instalador pronto, controle no Linux.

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
| 9 | Compilar e usar (só no Mac) | `cd app && npm ci --ignore-scripts && npm run dev`, numa conta de teste, modo Segurança, Esc duas vezes | 🧠 |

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
├── app/              código do Hover 0.8.10 (MIT, copyright original em app/LICENSE)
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
