"""Raio-x de um repositório de agente que vê a sua tela e mexe no seu computador.

Lê a pasta (já baixada) sem rodar nada dela e responde às perguntas de antes de instalar:
tem código de verdade ou é só vitrine? dá para ler (licença)? tem testes e CI? tem política de
segurança? tem freio no código? para onde o código manda dados? tem telemetria? o README pede
para desligar proteção do sistema? Devolve uma nota de 0 a 10 e os pontos para ler com calma.

A nota NÃO prova que o programa é seguro: mede se dá para conferir. O instalador pronto
(DMG, EXE) pode ser diferente do código; o raio-x olha só o código.
"""
import ipaddress
import os
import re
from pathlib import Path
from urllib.parse import urlparse

FONTE = {".py", ".swift", ".rs", ".ts", ".tsx", ".js", ".mjs", ".go", ".kt", ".java",
         ".c", ".cc", ".cpp", ".h", ".m", ".mm", ".cs", ".rb", ".sh", ".ps1"}
PULAR = {".git", "node_modules", "vendor", "dist", "build", "target", ".venv", "venv",
         "__pycache__", "Pods", ".build", "third_party", ".next"}
MAX_BYTES = 1_000_000

# Hosts dos provedores de IA conhecidos (o destino esperado de um agente de tela).
PROVEDORES = {
    "api.openai.com": "OpenAI",
    "api.anthropic.com": "Anthropic",
    "generativelanguage.googleapis.com": "Google Gemini",
    "openrouter.ai": "OpenRouter",
    "api.groq.com": "Groq",
    "api.mistral.ai": "Mistral",
    "api.deepseek.com": "DeepSeek",
    "api.x.ai": "xAI",
    "api.elevenlabs.io": "ElevenLabs (voz)",
    "api.deepgram.com": "Deepgram (voz)",
    "dashscope-intl.aliyuncs.com": "Alibaba Qwen",
    "dashscope.aliyuncs.com": "Alibaba Qwen",
    "api.typesafe.ai": "Typesafe (Jev)",
    "ai-gateway.vercel.sh": "Vercel AI Gateway",
}
LOCAIS = {"localhost", "127.0.0.1", "0.0.0.0", "::1", "[::1]"}
# Hosts que aparecem em código sem mandar dados (exemplos, documentação, esquemas).
NEUTROS = {"example.com", "www.w3.org", "schemas.xmlsoap.org", "www.apple.com", "developer.apple.com",
           "github.com", "raw.githubusercontent.com", "docs.python.org", "json-schema.org",
           "www.apache.org", "opensource.org", "img.shields.io", "apple.com"}
# Telemetria = mandar uso para um serviço de análise (SDK ou endereço), não log local.
TELEMETRIA = re.compile(r"(sentry_sdk|@sentry/|sentry\.io|posthog|mixpanel|api\.segment\.io|analytics-node|"
                        r"amplitude\.com|@amplitude/|datadoghq|bugsnag|google-analytics\.com|googletagmanager|"
                        r"firebase/analytics|FirebaseAnalytics|app-measurement\.com|telemetrydeck|appcenter\.ms)", re.I)
# Arquivo que é lista de bloqueio (pelo NOME do arquivo): padrão perigoso ali dentro é o que ele recusa.
# Só os comandos perigosos são poupados; endereços e telemetria continuam sendo lidos.
BLOQUEIO = re.compile(r"^(deny|denylist|blocklist|blocked|block)([-_.]|$)", re.I)
# Para que serve um endereço comum (para o relatório não assustar à toa).
FINALIDADE = {"api.github.com": "GitHub: procurar versão nova", "auth.openai.com": "login da OpenAI",
              "chatgpt.com": "ChatGPT", "huggingface.co": "baixar modelo para rodar no PC",
              "pypi.org": "instalar dependências", "www.python.org": "instalar o Python",
              "docs.astral.sh": "instalar dependências (uv)", "data.iana.org": "lista oficial de domínios",
              "aistudio.google.com": "página para criar chave do Gemini",
              "objects.githubusercontent.com": "GitHub: baixar versão nova", "aka.ms": "link da Microsoft",
              "schema.org": "padrão de página", "en.wikipedia.org": "exemplo", "bootstrap.pypa.io": "instalar o pip"}


def finalidade(h):
    if h in FINALIDADE:
        return FINALIDADE[h]
    if h.endswith(".github.io"):
        return "página do projeto no GitHub"
    if h.endswith(".lan"):
        return "computador da sua rede (exemplo)"
    return ""
URL = re.compile(r"\b(?:https?|wss?)://[A-Za-z0-9\-._~%\[\]:]+")
PERIGOSOS = [
    ("shell=True", re.compile(r"shell\s*=\s*True"), "roda texto como comando do terminal"),
    ("os.system", re.compile(r"\bos\.system\("), "roda texto como comando do terminal"),
    ("eval/exec", re.compile(r"(?<![\w.])(eval|exec)\((?!ute)"), "roda texto como código"),
    ("osascript", re.compile(r"osascript|NSAppleScript"), "AppleScript: controla apps do Mac"),
    ("baixa-e-roda", re.compile(r"curl[^\n|]*\|\s*(ba)?sh|wget[^\n|]*\|\s*(ba)?sh"), "baixa e roda script"),
    ("powershell -enc", re.compile(r"powershell[^\n]*\s-(e|enc|encodedcommand)\s+[A-Za-z0-9+/=]{16,}", re.I),
     "comando escondido em base64"),
]
FREIOS = re.compile(r"dry[-_ ]?run|confirm(ation|ar)?|approv(e|al)|kill[-_ ]?switch|emergency[-_ ]?stop|"
                    r"allow[-_ ]?list|deny[-_ ]?list|requires?[-_ ]?confirm", re.I)
DESLIGA_PROTECAO = [
    (re.compile(r"xattr\s+-[a-z]*d[a-z]*\s+com\.apple\.quarantine|xattr\s+-c", re.I),
     "manda tirar a quarentena do Mac (xattr): você pula o aviso do Gatekeeper"),
    (re.compile(r"spctl\s+--master-disable", re.I), "manda desligar o Gatekeeper do Mac inteiro"),
    (re.compile(r"Set-ExecutionPolicy\s+(Bypass|Unrestricted)", re.I), "manda liberar scripts no Windows"),
    (re.compile(r"curl[^\n|]*\|\s*(sudo\s+)?(ba)?sh", re.I), "manda baixar e rodar script direto no terminal"),
]
LICENCAS = [("MIT", re.compile(r"\bMIT License\b|Permission is hereby granted, free of charge")),
            ("Apache-2.0", re.compile(r"Apache License,?\s+Version 2\.0")),
            ("GPL", re.compile(r"GNU (AFFERO |LESSER )?GENERAL PUBLIC LICENSE", re.I)),
            ("BSD", re.compile(r"Redistribution and use in source and binary forms")),
            ("MPL-2.0", re.compile(r"Mozilla Public License"))]


def _arquivos(raiz):
    for pasta, subs, nomes in os.walk(raiz):
        subs[:] = [s for s in subs if s not in PULAR]
        for n in nomes:
            p = Path(pasta) / n
            try:
                if p.is_symlink() or p.stat().st_size > MAX_BYTES:
                    continue
            except OSError:
                continue
            yield p


def _ler(p):
    try:
        return p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _eh_teste(rel):
    partes = rel.lower().split("/")
    nome = partes[-1]
    return (any(x in ("tests", "test", "__tests__", "spec") or x.endswith("tests") for x in partes[:-1])
            or nome.startswith("test_") or re.search(r"(_test|\.test|\.spec|tests?)\.\w+$", nome) is not None)


def _host(url):
    try:
        h = (urlparse(url).hostname or "").lower()
    except ValueError:
        return ""
    if h in LOCAIS:
        return h
    try:
        ip = ipaddress.ip_address(h.strip("[]"))
    except ValueError:
        ip = None
    if ip is not None:
        # IP da rede de casa, do próprio PC ou reservado não sai para a internet; IP público, sim
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_unspecified:
            return ""
        return h
    partes = h.split(".")
    # só nome de domínio de verdade: sem IP, sem nome de teste
    if len(partes) < 2 or not re.fullmatch(r"[a-z]{2,}", partes[-1]):
        return ""
    if partes[-1] in ("invalid", "example", "test", "localhost", "local") or "example" in partes[-2:]:
        return ""
    return h


def analisar(pasta):
    """Lê a pasta e devolve um dicionário com os sinais, a nota e o veredito."""
    raiz = Path(pasta)
    if not raiz.is_dir():
        raise ValueError(f"pasta não encontrada: {pasta}")
    fontes, testes, ci, docs = [], [], [], []
    licenca, seguranca = None, False
    hosts, telemetria, perigosos, freios, protecao, bloqueados = {}, set(), [], set(), [], set()
    for p in _arquivos(raiz):
        rel = p.relative_to(raiz).as_posix()
        ext = p.suffix.lower()
        nome = p.name.lower()
        if rel.startswith(".github/workflows/") and ext in (".yml", ".yaml"):
            ci.append(rel)
        if nome in ("license", "license.md", "license.txt", "copying"):
            m = next((n for n, r in LICENCAS if r.search(_ler(p))), "outra")
            licenca = licenca or m
        if nome in ("security.md", ".github/security.md"):
            seguranca = True
        doc = ext in (".md", ".txt", ".rst") or nome in ("makefile", "justfile")
        if doc or ext in (".sh", ".ps1", ".bash", ".zsh"):
            for r, motivo in DESLIGA_PROTECAO:
                if r.search(_ler(p)):
                    protecao.append(f"{rel}: {motivo}")
        if doc:
            docs.append(rel)
            continue
        if ext not in FONTE:
            continue
        if _eh_teste(rel):
            testes.append(rel)
            continue
        fontes.append(rel)
        texto = _ler(p)
        lista_bloqueio = BLOQUEIO.search(p.name) is not None
        for i, linha in enumerate(texto.splitlines(), 1):
            comentario = linha.lstrip().startswith(("#", "//", "*", "--", "///"))
            for u in URL.findall(linha):
                h = _host(u)
                if h:
                    hosts.setdefault(h, f"{rel}:{i}")
            for chave, r, motivo in PERIGOSOS:
                if r.search(linha):
                    if lista_bloqueio:
                        bloqueados.add(rel)
                        continue
                    if comentario:
                        continue
                    perigosos.append({"tipo": chave, "onde": f"{rel}:{i}", "motivo": motivo})
            t = TELEMETRIA.search(linha)
            if t and not linha.lstrip().startswith(("#", "//")):
                telemetria.add(t.group(1).lower())
            f = FREIOS.search(linha)
            if f:
                freios.add(f.group(0).lower().replace("_", "-").replace(" ", "-"))
    provedores = sorted({PROVEDORES[h] for h in hosts if h in PROVEDORES})
    locais = sorted(h for h in hosts if h in LOCAIS)
    desconhecidos = sorted(h for h in hosts if h not in PROVEDORES and h not in LOCAIS
                           and h not in NEUTROS and not h.endswith((".local", ".test", ".example")))
    # nota de 0 a 10: mede se dá para conferir, não se é seguro
    pontos = []
    def ponto(valor, texto):
        pontos.append((valor, texto))
    n = len(fontes)
    ponto(2 if n >= 20 else (1 if n else 0), f"código de verdade: {n} arquivos de programa")
    ponto(1 if licenca and licenca != "outra" else 0, f"licença aberta: {licenca or 'nenhuma'}")
    t = len(testes)
    ponto(2 if t >= 10 else (1 if t else 0), f"testes: {t} arquivos")
    ponto(1 if ci else 0, f"testes automáticos a cada mudança (CI): {len(ci)} fluxos")
    ponto(1 if seguranca else 0, "política de segurança (SECURITY.md): " + ("sim" if seguranca else "não"))
    ponto(1 if freios else 0, "freio no código (prévia, confirmação, parada): " + ("sim" if freios else "não"))
    sem_explicacao = [h for h in desconhecidos if not finalidade(h)]
    ponto(1 if len(sem_explicacao) <= 1 else 0,
          "fala só com provedor de IA, o próprio PC ou endereço com função clara: "
          + ("sim" if len(sem_explicacao) <= 1 else f"não, {len(sem_explicacao)} endereços sem explicação"))
    ponto(1 if not telemetria else 0, "sem telemetria: " + ("sim" if not telemetria else ", ".join(sorted(telemetria))))
    if protecao:
        ponto(-1, f"manda pular uma proteção do sistema ({len(protecao)} lugares, ver abaixo)")
    nota = max(0, sum(v for v, _ in pontos))
    vitrine = n == 0
    if vitrine:
        nota = 0  # sem código, os outros sinais não dizem nada
    if vitrine:
        veredito = "NÃO INSTALE: não tem código para ler, só a vitrine (README e imagens)."
    elif nota >= 8:
        veredito = "DÁ PARA CONFERIR: código aberto, testado e com freios. Leia os pontos abaixo e teste numa conta de teste."
    elif nota >= 5:
        veredito = "OLHE COM CALMA: faltam sinais. Leia os pontos abaixo antes de dar acesso à tela."
    else:
        veredito = "NÃO INSTALE AINDA: poucos sinais de que dá para confiar."
    return {
        "pasta": str(raiz), "nota": nota, "veredito": veredito, "vitrine": vitrine,
        "pontos": [{"valor": v, "texto": tx} for v, tx in pontos],
        "fontes": n, "testes": t, "ci": len(ci), "licenca": licenca, "seguranca": seguranca,
        "freios": sorted(freios)[:8], "provedores": provedores, "locais": locais,
        "desconhecidos": [{"host": h, "onde": hosts[h], "para": finalidade(h)} for h in desconhecidos],
        "bloqueios": sorted(bloqueados),
        "telemetria": sorted(telemetria), "perigosos": perigosos, "protecao": protecao,
    }


def texto(r, limite=8):
    """Relatório para ler no terminal."""
    linhas = [f"Raio-x: {r['pasta']}", f"Nota: {r['nota']} de 10 (mede se dá para conferir, não se é seguro)",
              r["veredito"], ""]
    for p in r["pontos"]:
        v = p["valor"]
        linhas.append(f"  [{'+' + str(v) if v > 0 else (str(v) if v else ' 0')}] {p['texto']}")
    if r["vitrine"]:
        linhas.append("  Sem código, a nota é zero: os pontos acima não contam.")
    linhas.append("")
    linhas.append("Para onde o código manda dados:")
    linhas.append("  provedores de IA: " + (", ".join(r["provedores"]) or "nenhum encontrado"))
    linhas.append("  o próprio PC: " + (", ".join(r["locais"]) or "nenhum"))
    if r["desconhecidos"]:
        linhas.append(f"  outros endereços ({len(r['desconhecidos'])}), confira para que servem:")
        for d in r["desconhecidos"][:limite]:
            para = f" — {d['para']}" if d["para"] else ""
            linhas.append(f"    {d['host']}{para}  ({d['onde']})")
        if len(r["desconhecidos"]) > limite:
            linhas.append(f"    … e mais {len(r['desconhecidos']) - limite}")
    if r["perigosos"]:
        tipos = {}
        for p in r["perigosos"]:
            tipos.setdefault(p["tipo"], []).append(p)
        linhas.append("")
        linhas.append("Pontos para ler com calma (normais num agente de tela, mas é onde ele age):")
        for tipo, lst in tipos.items():
            linhas.append(f"  {tipo} ({len(lst)}x): {lst[0]['motivo']}; primeiro em {lst[0]['onde']}")
    if r["bloqueios"]:
        linhas.append("")
        linhas.append(f"Listas de bloqueio no código ({len(r['bloqueios'])}): comandos perigosos que ele RECUSA rodar, ex.: "
                      + r["bloqueios"][0])
    if r["protecao"]:
        linhas.append("")
        linhas.append("Manda pular uma proteção do sistema (README ou instalador):")
        for p in r["protecao"][:limite]:
            linhas.append(f"  {p}")
    linhas.append("")
    linhas.append("O raio-x não roda o programa e não abre o instalador pronto (DMG/EXE), que pode ser diferente do código.")
    return "\n".join(linhas)
