"""Montar: as 5 peças do Hover e qual escolher em cada uma, pelo que você tem e pelo que aceita.

O Hover é um conjunto de peças trocáveis. Este módulo diz, peça por peça, o que usar no seu caso,
o que precisa de chave de API (paga por uso) e o que fica no seu computador.
Fatos lidos no código do Hover 0.8.10 e reconferidos na 0.9.1 (ANALISE.md). Preços são do próprio projeto ou do fornecedor,
não medidos por nós.
"""

PECAS = ["execucao", "decisao", "voz", "pesquisa", "imagem"]


def montar(assinatura=None, google_key=False, fish_key=False, firecrawl_key=False, local=False, privado=False):
    """assinatura: None, "codex" (ChatGPT) ou "claude". local: tem Ollama/LM Studio rodando.
    privado: nada da tela pode sair do computador."""
    if assinatura not in (None, "codex", "claude"):
        raise ValueError("assinatura: codex ou claude")
    r, avisos = {}, []

    # 1. Execução (o cérebro que planeja e escreve)
    if privado:
        if not local:
            raise ValueError("privado exige um modelo local (Ollama ou LM Studio) rodando")
        r["execucao"] = ("modelo local (Ollama ou LM Studio), opção 'Device only'", "fica no PC", "zero")
        avisos.append("modelo pequeno planeja mal (o próprio projeto avisa): espere ajudar")
    elif assinatura:
        nome = "Codex CLI (login do ChatGPT)" if assinatura == "codex" else "Claude Code (login do Claude)"
        r["execucao"] = (nome + ", chamado uma vez por pedido, sem ferramentas", "vai ao fornecedor da assinatura",
                         "dentro do seu plano")
        avisos.append("uso automático da assinatura segue os termos de cada fornecedor")
    elif google_key:
        r["execucao"] = ("Gemini pela chave do Google AI Studio", "vai ao Google", "por uso")
    elif local:
        r["execucao"] = ("modelo local (Ollama ou LM Studio)", "fica no PC", "zero")
    else:
        r["execucao"] = ("falta: assinatura (Codex/Claude), chave de API ou modelo local", "-", "-")

    # 2. Decisão do clique (as 5 perguntas)
    if google_key and not privado:
        r["decisao"] = ("Gemini Decision 2: as 5 perguntas numa chamada só", "rótulos e texto da tela vão ao Google",
                        "por uso; o código tem teto de 1 dólar por dia")
    else:
        r["decisao"] = ("o mesmo modelo da execução responde as 5 perguntas, mais as regras locais em Rust",
                        "igual à execução", "sem custo extra, mais lento")
        avisos.append("sem Decision 2, no modo Segurança link e digitação também pedem o seu sim")

    # 3. Voz
    if privado:
        r["voz"] = ("só texto: o Hover não transcreve voz no PC", "nada", "zero")
    elif fish_key:
        r["voz"] = ("Fish Audio Live 3: ouve enquanto fala (full duplex)", "o áudio vai à Fish Audio", "por minuto")
        avisos.append("use fone: na caixa de som a voz escuta a si mesma")
    elif google_key:
        r["voz"] = ("Gemini Live Duplex 1 (full duplex)", "o áudio vai ao Google", "por uso")
    else:
        r["voz"] = ("só texto (voz precisa de chave da Fish Audio ou do Google)", "nada", "zero")

    # 4. Pesquisa
    if firecrawl_key and not privado:
        r["pesquisa"] = ("Firecrawl: traz a página limpa, sem clicar em banner", "a busca vai ao Firecrawl", "por uso")
    else:
        r["pesquisa"] = ("desligada (o resto funciona sem ela)", "nada", "zero")

    # 5. Imagem (Studio)
    if google_key and not privado:
        r["imagem"] = ("Studio com imagem do Google", "o pedido vai ao Google", "por uso")
    else:
        r["imagem"] = ("desligada (Studio precisa da chave do Google AI Studio)", "nada", "zero")

    if assinatura and not google_key:
        avisos.append("login do Google pelo Antigravity (agy) só liga as ferramentas por MCP; "
                      "não substitui a chave do Google para Gemini, voz, imagem e Decision 2")
    chaves = [n for n, t in (("Google AI Studio", google_key), ("Fish Audio", fish_key),
                             ("Firecrawl", firecrawl_key)) if t]
    return {"pecas": r, "avisos": avisos, "chaves": chaves}


ROTULO = {"execucao": "1. Cérebro (execução)", "decisao": "2. Decisão do clique", "voz": "3. Voz",
          "pesquisa": "4. Pesquisa", "imagem": "5. Imagem"}


def texto(res):
    out = []
    for p in PECAS:
        nome, sai, custo = res["pecas"][p]
        out.append(f"{ROTULO[p]}: {nome}\n    o que sai: {sai} · custo: {custo}")
    out.append("Chaves de API usadas: " + (", ".join(res["chaves"]) or "nenhuma"))
    for a in res["avisos"]:
        out.append(f"Atenção: {a}")
    return "\n".join(out)
