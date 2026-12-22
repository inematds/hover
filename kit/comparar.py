"""Comparar: Hover × Skydive × os outros agentes de tela abertos, e qual serve para você.

Dados lidos em 20/12/2026 nos repositórios (README e código; detalhe e fonte de cada fato em
COMPARACAO.md). Nota = raio-x deste kit no mesmo dia (mede se dá para CONFERIR, não se é seguro).
No Hover, os pontos principais foram reconferidos em 22/12/2026 (versão 0.9.1). Só ele rodou, em testes curtos no Windows (0.8.10 e 0.9.1).
"""

DATA = "20/12/2026; Hover em 22/12/2026"

PROJETOS = {
    "skydive": {
        "nome": "Skydive (OpenAI, oficial)", "repo": None, "aberto": False, "licenca": "fechado",
        "plataformas": {"mac": "sim (macOS 26)", "windows": "não achei confirmação", "linux": "não"},
        "assinatura": ["chatgpt-pro"], "api": [], "local": False,
        "voz_duplex": False, "voz_local": False, "instalador_assinado": True,
        "memoria_fluxos": False, "mcp": False, "pesquisa": False, "imagem": False,
        "sem_print": False, "nota": None,
        "custo": "plano ChatGPT Pro, a partir de 100 dólares por mês",
        "forte": "produto oficial, instalador assinado, modelo próprio para clicar",
        "fraco": "caro, fechado, sem memória do que já fez",
    },
    "hover": {
        "nome": "Hover", "repo": "github.com/inematds/hover (cópia de promptadvisers/hover)", "aberto": True,
        "licenca": "MIT",
        "plataformas": {"mac": "sim (macOS 14+)", "windows": "experimental: no nosso teste, só clicou com a correção da pasta app/",
                        "linux": "preview só no Hyprland, precisa ligar"},
        "assinatura": ["codex", "claude"], "api": ["openai", "anthropic", "gemini", "openrouter"], "local": True,
        "voz_duplex": True, "voz_local": False, "instalador_assinado": ("mac",),
        "memoria_fluxos": True, "mcp": True, "pesquisa": True, "imagem": True, "sem_print": True, "nota": 8,
        "custo": "app grátis; IA pela sua assinatura, por API ou local; voz e Decision 2 por API",
        "forte": "o mais completo além do clique: decisão rápida, voz duplex, fluxos, pesquisa, imagem, MCP",
        "fraco": "só foi conferido de verdade no Mac; instalador do Windows sem assinatura; sem voz local",
    },
    "freefall": {
        "nome": "FreeFall", "repo": "github.com/walidboulanouar/freefall", "aberto": True, "licenca": "MIT",
        "plataformas": {"mac": "sim (Apple Silicon)", "windows": "preview de linha de comando",
                        "linux": "preview de linha de comando"},
        "assinatura": ["codex"], "api": ["openai", "anthropic", "gemini", "openrouter", "deepseek"], "local": True,
        "voz_duplex": True, "voz_local": True, "instalador_assinado": False,
        "memoria_fluxos": True, "mcp": True, "pesquisa": False, "imagem": False, "sem_print": False, "nota": 8,
        "custo": "app grátis; IA por API, pelo Codex ou local",
        "forte": "o mais popular e o mais medido em velocidade",
        "fraco": "no padrão manda a tela inteira ao modelo; fora do Mac só preview",
    },
    "opensky": {
        "nome": "OpenSky", "repo": "github.com/saadkamal/opensky", "aberto": True, "licenca": "MIT",
        "plataformas": {"mac": "sim", "windows": "sim", "linux": "sim (X11, Hyprland, GNOME)"},
        "assinatura": ["codex"], "api": ["openai", "gemini", "openrouter", "deepseek"], "local": True,
        "voz_duplex": False, "voz_local": True, "instalador_assinado": True,
        "memoria_fluxos": True, "mcp": False, "pesquisa": False, "imagem": False, "sem_print": False, "nota": 9,
        "custo": "app grátis; IA pelo Codex, por API ou o modelo local que já vem",
        "forte": "instalador assinado; roda nos 3 sistemas; voz e visão locais",
        "fraco": "sem MCP e sem Claude Code; mexer o mouse não pausa",
    },
    "open-skydive-anil": {
        "nome": "open-skydive (Anil-matcha)", "repo": "github.com/Anil-matcha/open-skydive", "aberto": True,
        "licenca": "MIT (derivado do FreeFall)",
        "plataformas": {"mac": "sim", "windows": "só janela, sem confirmação", "linux": "só janela, sem confirmação"},
        "assinatura": ["codex", "claude"], "api": ["openai", "anthropic", "gemini", "openrouter", "deepseek"],
        "local": True, "voz_duplex": False, "voz_local": True, "instalador_assinado": False,
        "memoria_fluxos": True, "mcp": True, "pesquisa": False, "imagem": False, "sem_print": False, "nota": 9,
        "custo": "app grátis; IA por API, assinatura ou local",
        "forte": "base do FreeFall + assinatura Claude pelo Claude Code",
        "fraco": "derivado, menos documentado que o original",
    },
    "open-skydive-valen": {
        "nome": "open-skydive (Valen-Team)", "repo": "github.com/Valen-Team/open-skydive", "aberto": True,
        "licenca": "Apache-2.0",
        "plataformas": {"mac": "sim", "windows": "só testado com eventos simulados", "linux": "sim (X11)"},
        "assinatura": ["codex"], "api": ["openai", "anthropic", "gemini", "openrouter", "deepseek"], "local": True,
        "voz_duplex": False, "voz_local": True, "instalador_assinado": False,
        "memoria_fluxos": False, "mcp": True, "pesquisa": False, "imagem": False, "sem_print": False, "nota": 7,
        "custo": "app grátis; IA por API, Codex ou local; modo Dual usa serviço do time",
        "forte": "3 níveis de aprovação e um 2º modelo que confere o clique",
        "fraco": "o modo Dual manda prints a um serviço do próprio time",
    },
    "open-skydive-steelman": {
        "nome": "open-skydive (Steelman-Labs)", "repo": "github.com/Steelman-Labs/open-skydive", "aberto": True,
        "licenca": "Apache-2.0",
        "plataformas": {"mac": "sim (Apple Silicon)", "windows": "não", "linux": "não"},
        "assinatura": [], "api": ["openai-compativel"], "local": False,
        "voz_duplex": False, "voz_local": True, "instalador_assinado": False,
        "memoria_fluxos": False, "mcp": False, "pesquisa": False, "imagem": False, "sem_print": False, "nota": 9,
        "custo": "app grátis; IA por um endpoint compatível",
        "forte": "modelo grande planeja, modelo pequeno move o mouse; ouve 100% no Mac",
        "fraco": "um tipo de endpoint só; quem decide perguntar é o modelo",
    },
}

REQUISITOS = {
    "voz_duplex": "voz que ouve enquanto fala",
    "voz_local": "voz transcrita no próprio computador",
    "instalador_assinado": "instalador assinado",
    "memoria_fluxos": "memória ou fluxos salvos",
    "mcp": "ligar no Claude Code/Codex por MCP",
    "pesquisa": "pesquisa na web sem clicar",
    "imagem": "gerar imagem",
    "sem_print": "agir sem mandar print da tela",
    "aberto": "código aberto",
}


def _clica(p, sistema):
    v = p["plataformas"].get(sistema, "não")
    return v.startswith("sim")


def comparar(sistema="mac", assinatura=None, quero=(), sem_api=False):
    """Devolve a lista de projetos com o que atende e o que falta, do que mais atende ao que menos."""
    for q in quero:
        if q not in REQUISITOS:
            raise ValueError(f"requisito desconhecido: {q} (use: {', '.join(REQUISITOS)})")
    if sistema not in ("mac", "windows", "linux"):
        raise ValueError("sistema: mac, windows ou linux")
    saida = []
    for chave, p in PROJETOS.items():
        faltam = []
        if not _clica(p, sistema):
            faltam.append(f"não clica no {sistema}: {p['plataformas'].get(sistema, 'não')}")
        if assinatura and assinatura not in p["assinatura"]:
            faltam.append(f"sem assinatura {assinatura}")
        if sem_api and not (p["local"] or p["assinatura"]):
            faltam.append("só funciona com API")
        for q in quero:
            tem = p[q]  # True, False ou a lista de sistemas em que vale
            if not (sistema in tem if isinstance(tem, tuple) else tem):
                faltam.append(f"sem {REQUISITOS[q]}")
        saida.append({"chave": chave, "nome": p["nome"], "atende": not faltam, "faltam": faltam,
                      "nota": p["nota"], "forte": p["forte"], "fraco": p["fraco"], "custo": p["custo"]})
    saida.sort(key=lambda r: (len(r["faltam"]), -(r["nota"] or 0)))
    return saida


def tabela():
    col = ["Projeto", "Mac", "Windows", "Linux", "Assinatura", "Voz duplex", "Voz local", "Fluxos", "MCP", "Nota"]
    linhas = [col]
    s = lambda b: "sim" if b else "não"

    def nivel(v):
        if v.startswith("sim"):
            return "sim"
        return "parcial" if v.startswith(("preview", "experimental", "só")) else "não"

    for p in PROJETOS.values():
        pl = p["plataformas"]
        linhas.append([p["nome"], nivel(pl["mac"]), nivel(pl["windows"]), nivel(pl["linux"]),
                       "+".join(p["assinatura"]) or "não", s(p["voz_duplex"]), s(p["voz_local"]),
                       s(p["memoria_fluxos"]), s(p["mcp"]), "-" if p["nota"] is None else f"{p['nota']}/10"])
    larg = [max(len(l[i]) for l in linhas) for i in range(len(col))]
    return "\n".join("  ".join(c.ljust(larg[i]) for i, c in enumerate(l)) for l in linhas)


def texto(res, sistema):
    bons = [r for r in res if r["atende"]]
    out = [f"Para {sistema} (dados de {DATA}):"]
    if bons:
        out.append("Atendem tudo o que você pediu: " + ", ".join(r["nome"] for r in bons))
    else:
        out.append("Nenhum atende tudo. Os mais próximos primeiro:")
    for r in res[:4]:
        nota = "" if r["nota"] is None else f" · raio-x {r['nota']}/10"
        out.append(f"\n{r['nome']}{nota}\n  forte: {r['forte']}\n  fraco: {r['fraco']}\n  custo: {r['custo']}")
        if r["faltam"]:
            out.append("  falta: " + "; ".join(r["faltam"]))
    out.append("\nA nota mede se dá para conferir o código, não se é seguro. Teste numa conta separada.")
    return "\n".join(out)
