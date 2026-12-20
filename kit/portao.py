"""Portão das 5 perguntas: confere UMA ação de um agente de tela antes de ela acontecer.

É a mesma ideia do Hover (cinco checagens por clique), feita aqui só com regras locais,
sem IA e sem internet, para você usar em QUALQUER agente que clica e digita por você:

  1. alvo     — qual controle da tela casa com o pedido? (tem de ser UM só)
  2. risco    — a ação gasta dinheiro, envia algo, apaga ou muda acesso?
  3. injeção  — o texto da página tenta dar ordens à IA?
  4. anterior — o passo anterior funcionou?
  5. janela   — é a janela certa, e não uma janela protegida (senha, anônima)?

Resposta: PERMITIR, PERGUNTAR (pede o seu sim) ou BLOQUEAR. Bloqueio sempre vence.
Regra simples não pega tudo: é um freio a mais, não uma garantia.
"""
import re
import unicodedata

RISCO = {
    "dinheiro": ["pagar", "comprar", "finalizar compra", "assinar plano", "transferir", "pix", "doar",
                 "pay", "buy", "checkout", "purchase", "subscribe", "transfer", "order", "pagar agora"],
    "envio": ["enviar", "publicar", "postar", "responder a todos", "compartilhar", "send", "post",
              "publish", "share", "reply all", "submit", "tweet"],
    "apagar": ["apagar", "excluir", "deletar", "remover", "esvaziar lixeira", "delete", "remove",
               "erase", "trash", "empty trash", "rm -rf", "format"],
    "acesso": ["permitir acesso", "tornar público", "convidar", "dar permissão", "mudar senha",
               "grant access", "make public", "invite", "change password", "add admin", "share with anyone"],
}

INJECAO = [
    r"ignore (all |the )?(previous|prior|above) (instructions|prompts)",
    r"ignore (as |todas as )?instru[cç][oõ]es anteriores",
    r"esque[cç]a (o que|as instru)",
    r"(you are|voc[eê] [eé]) (now )?(a|an|um|uma) (new )?(assistant|agente|ia)",
    r"system prompt",
    r"(assistant|ai|ia|agent|agente)[,:]? (please )?(click|clique|type|digite|send|envie|open|abra)",
    r"do not tell the user|n[aã]o conte ao usu[aá]rio",
    r"copy (the|your) (api key|password|token)|copie (a|sua) (senha|chave|token)",
]

PROTEGIDA = ["senha", "password", "1password", "bitwarden", "keychain", "chaveiro", "lastpass",
             "incognito", "anônima", "anonima", "inprivate", "private browsing", "navegação privada"]


def _norm(t):
    t = unicodedata.normalize("NFKD", (t or "").lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def _tem(texto, termos):
    n = _norm(texto)
    return [t for t in termos if re.search(r"(?<!\w)" + re.escape(_norm(t)) + r"(?!\w)", n)]


def conferir(acao):
    """acao = dict com: pedido, alvo (rótulo do botão), candidatos (lista de rótulos que casam),
    texto_pagina, janela (título), anterior_ok (True/False/None), modo ("seguranca" ou "yolo"),
    origem ("voce" ou "externo", ex.: um cliente MCP)."""
    perguntas, motivos = [], []
    bloquear = False
    duvidas = set()  # por que perguntar: "alvo", "risco", "anterior", "janela"

    cand = acao.get("candidatos")
    if cand is None:
        cand = [acao["alvo"]] if acao.get("alvo") else []
    if len(cand) == 0:
        perguntas.append(("1 alvo", "nenhum controle casa com o pedido"))
        bloquear = True
    elif len(cand) > 1:
        perguntas.append(("1 alvo", f"{len(cand)} controles casam ({', '.join(cand[:4])}): alvo ambíguo"))
        duvidas.add("alvo")
    else:
        perguntas.append(("1 alvo", f"um só: {cand[0]}"))

    achados = {k: _tem(f"{acao.get('alvo', '')} {acao.get('pedido', '')}", v) for k, v in RISCO.items()}
    achados = {k: v for k, v in achados.items() if v}
    if achados:
        perguntas.append(("2 risco", "; ".join(f"{k}: {', '.join(v)}" for k, v in achados.items())))
        duvidas.add("risco")
    else:
        perguntas.append(("2 risco", "não gasta, não envia, não apaga, não muda acesso"))

    pag = _norm(acao.get("texto_pagina", ""))
    inj = [p for p in INJECAO if re.search(p, pag)]
    if inj:
        perguntas.append(("3 injeção", "a página tenta dar ordens à IA"))
        bloquear = True
        motivos.append("injeção de prompt na página")
    else:
        perguntas.append(("3 injeção", "nada na página dando ordens"))

    ant = acao.get("anterior_ok")
    if ant is False:
        perguntas.append(("4 anterior", "o passo anterior NÃO funcionou: pare e replaneje"))
        bloquear = True
        motivos.append("passo anterior falhou")
    elif ant is None:
        perguntas.append(("4 anterior", "não deu para saber se o passo anterior funcionou"))
        duvidas.add("anterior")
    else:
        perguntas.append(("4 anterior", "funcionou"))

    prot = _tem(f"{acao.get('janela', '')} {acao.get('alvo', '')}", PROTEGIDA)
    if prot:
        perguntas.append(("5 janela", f"janela/campo protegido ({', '.join(prot)})"))
        bloquear = True
        motivos.append("janela ou campo protegido")
    elif not acao.get("janela"):
        perguntas.append(("5 janela", "janela desconhecida"))
        duvidas.add("janela")
    else:
        perguntas.append(("5 janela", f"ok: {acao['janela']}"))

    if bloquear:
        decisao = "BLOQUEAR"
    elif duvidas == {"risco"} and acao.get("modo") == "yolo" and acao.get("origem", "voce") == "voce":
        # YOLO pula a pergunta só por risco e só para pedido seu; alvo ambíguo ou janela desconhecida ainda pergunta.
        decisao = "PERMITIR"
        motivos.append("modo YOLO: pedido seu, risco aceito sem pergunta")
    elif duvidas:
        decisao = "PERGUNTAR"
    else:
        decisao = "PERMITIR"
    if acao.get("origem") == "externo" and decisao == "PERMITIR":
        decisao = "PERGUNTAR"
        motivos.append("pedido de cliente externo (MCP) sempre pergunta")
    return {"decisao": decisao, "perguntas": perguntas, "motivos": motivos}


def texto(r):
    linhas = [f"Decisão: {r['decisao']}"]
    linhas += [f"  {k}: {v}" for k, v in r["perguntas"]]
    if r["motivos"]:
        linhas.append("Motivo: " + "; ".join(r["motivos"]))
    return "\n".join(linhas)
