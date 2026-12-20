# PLAYBOOK: kit hover, da pasta vazia ao kit funcionando

Este manual mostra como montar, do zero, um kit que **lê** um agente de tela (o Hover), compara com os vizinhos e entrega
quatro ferramentas que valem para qualquer agente: o portão de 5 perguntas, os fluxos salvos, o teste de voz e o raio-x.
Tudo em Python puro, sem internet e sem IA na hora de rodar.

## 1. A árvore

```text
hover/
├── app/                      cópia do código do Hover (MIT), sem o histórico git; LICENSE original dentro
├── kit/
│   ├── __main__.py           linha de comando: comparar, montar, portao, fluxos, voz, raiox
│   ├── comparar.py           os 7 projetos (Skydive + 6 abertos) como dados + filtro por requisito
│   ├── montar.py             as 5 peças (cérebro, decisão, voz, pesquisa, imagem) e o que cada uma exige
│   ├── portao.py             as 5 perguntas por ação → PERMITIR / PERGUNTAR / BLOQUEAR
│   ├── fluxos.py             cola de tarefa que deu certo 2 vezes, em JSON, recusando segredo
│   ├── testevoz.py           roteiros de fala + gabarito; confere o registro da conversa
│   └── raiox.py              nota de 0 a 10 de um repositório, lendo sem rodar
├── tests/                    66 testes (unittest)
├── exemplos/                 acao-pagar.json, acao-injecao.json, registro-voz.json
├── ANALISE.md · COMPARACAO.md
└── guia/                     landing + guia PT/EN/ES
```

## 2. Os passos

| # | Passo | Como | Pronto quando |
|---|---|---|---|
| 1 | Baixar o agente e os vizinhos, só para ler | `git clone --depth 50 <repo>` numa pasta separada; nunca `npm install`, `cargo run` ou instalador | as pastas existem |
| 2 | Auditar o código | pedir à IA: cada fato com arquivo:linha e a marca [CÓDIGO] ou [DOC]; separar o que o README promete do que o código faz | `ANALISE.md` sem fato sem fonte |
| 3 | Comparar os vizinhos | mesma matriz para todos: sistemas, cérebro, voz, como clica, freios, memória, instalação, o que sai | `COMPARACAO.md` |
| 4 | Dados em código | passar a matriz para `comparar.py` (um dicionário por projeto, mesmas chaves) | `python3 -m kit comparar --tabela` |
| 5 | As peças | `montar.py`: para cada camada, a regra "tem assinatura? tem chave? quer privado?" | `montar --privado` exige modelo local |
| 6 | O portão | `portao.py`: 5 checagens; bloquear vence; YOLO pula só o risco de pedido seu; pedido externo sempre pergunta | `portao exemplos/acao-injecao.json` → BLOQUEAR |
| 7 | Fluxos | `fluxos.py`: oferecer salvar só no 2º acerto com os mesmos passos; tirar passos que falharam; recusar senha e chave | o teste do segredo passa |
| 8 | Teste de voz | `testevoz.py`: roteiros com gabarito (correção no meio da frase, interrupção, fila, pedido perigoso) | `voz conferir exemplos/registro-voz.json` → 4 de 5 |
| 9 | Raio-x | reaproveitar `raiox.py` e rodar em todos os vizinhos no mesmo dia | as notas estão na tabela |

## 3. Prompt para fazer com Claude Code ou Codex

```text
Crie a pasta hover/ com um kit em Python 3 só com a biblioteca padrão. Não instale nem rode o app analisado.
1) Baixe github.com/inematds/hover e leia ANALISE.md e COMPARACAO.md: são os dados.
2) Escreva kit/comparar.py (os 7 projetos como dicionários com as mesmas chaves e a função comparar(sistema,
   assinatura, quero, sem_api)), kit/montar.py (5 camadas, regras por assinatura/chaves/privado), kit/portao.py
   (5 perguntas: alvo, risco, injeção, passo anterior, janela; BLOQUEAR vence; YOLO só pula risco de pedido seu;
   origem externa sempre pergunta), kit/fluxos.py (salvar no 2º acerto, sem segredos) e kit/testevoz.py
   (roteiros + conferir(registro)).
3) Escreva testes unittest para cada regra, incluindo os casos que devem BLOQUEAR e o segredo recusado.
4) Rode os testes e me mostre a saída. Só pare quando passarem.
```

## 4. Testes

```bash
python3 -m unittest discover -s tests -t .     # → Ran 66 tests … OK
python3 -m kit portao exemplos/acao-pagar.json; echo $?   # PERGUNTAR → 1
python3 -m kit portao exemplos/acao-injecao.json; echo $? # BLOQUEAR → 3
```

## 5. Usar o portão no seu agente

O portão é uma função: `from kit.portao import conferir`. Antes de cada clique ou digitação, o seu agente monta o
dicionário da ação e só age com `PERMITIR`. Em `PERGUNTAR`, mostra o pedido e espera o seu sim (sem resposta = não).
Em `BLOQUEAR`, para e replaneja. Regra simples não pega tudo: combine com um segundo modelo que confere, como o
Decision 2 faz no Hover.

## 6. Atualizar a comparação (de tempos em tempos)

Os projetos mudam toda semana. Para atualizar: baixe de novo os repositórios, rode `python3 -m kit raiox <pasta>` em
cada um, revise as linhas que mudaram no `COMPARACAO.md` e no `kit/comparar.py` (com a data nova em `DATA`) e rode
os testes.
