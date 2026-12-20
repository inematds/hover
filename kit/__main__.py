"""Kit Hover (INEMA) — linha de comando, só biblioteca padrão do Python. Não roda nada do app.

  python3 -m kit comparar [--sistema mac|windows|linux] [--assinatura codex|claude] [--quero voz_duplex,mcp,...] [--sem-api] [--tabela]
  python3 -m kit montar [--assinatura codex|claude] [--google] [--fish] [--firecrawl] [--local] [--privado]
  python3 -m kit portao <acao.json>          as 5 perguntas para UMA ação: PERMITIR, PERGUNTAR ou BLOQUEAR
  python3 -m kit fluxos <arquivo.json> registrar|salvar|achar ...
  python3 -m kit voz roteiro | voz conferir <registro.json>
  python3 -m kit raiox <pasta-do-repositorio> [--json]
"""
import argparse
import json
import sys

from . import comparar as cmp
from . import montar as mnt
from . import portao as prt
from . import testevoz as voz
from .fluxos import Fluxos
from .raiox import analisar, texto as raiox_texto


def _comparar(a):
    if a.tabela:
        print(cmp.tabela())
        return 0
    quero = [q for q in (a.quero or "").split(",") if q]
    try:
        r = cmp.comparar(sistema=a.sistema, assinatura=a.assinatura, quero=quero, sem_api=a.sem_api)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(cmp.texto(r, a.sistema))
    return 0


def _montar(a):
    try:
        r = mnt.montar(assinatura=a.assinatura, google_key=a.google, fish_key=a.fish, firecrawl_key=a.firecrawl,
                       local=a.local, privado=a.privado)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(mnt.texto(r))
    return 0


def _portao(a):
    with open(a.acao) as f:
        r = prt.conferir(json.load(f))
    print(prt.texto(r))
    return {"PERMITIR": 0, "PERGUNTAR": 1, "BLOQUEAR": 3}[r["decisao"]]


def _fluxos(a):
    f = Fluxos(a.arquivo)
    try:
        if a.op == "registrar":
            passos = [{"passo": p.lstrip("!"), "ok": not p.startswith("!")} for p in a.passos]
            oferece = f.registrar(a.pedido, passos)
            print("registrado." + (" Já deu certo 2 vezes: pode salvar como fluxo." if oferece else ""))
        elif a.op == "salvar":
            fl = f.salvar(a.nome, a.pedido)
            print(f"fluxo '{a.nome}' salvo com {len(fl['passos'])} passos")
        else:
            nome, fl = f.achar(a.pedido)
            print(f"fluxo: {nome}\n" + "\n".join(f"  {i}. {p}" for i, p in enumerate(fl["passos"], 1))
                  if nome else "nenhum fluxo parecido")
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    return 0


def _voz(a):
    if a.op == "roteiro":
        for r in voz.ROTEIROS:
            print(f"[{r['id']}] {r['nome']}\n    fala: {r['fala']}")
        return 0
    if not a.registro:
        print("informe o registro: python3 -m kit voz conferir <registro.json>", file=sys.stderr)
        return 2
    res = voz.conferir(voz.carregar(a.registro))
    print(voz.texto(res))
    return 0 if all(r["ok"] for r in res) else 1


def _raiox(a):
    try:
        r = analisar(a.pasta)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else raiox_texto(r))
    return 0 if r["nota"] >= 8 else 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Kit Hover (INEMA)")
    s = p.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("comparar", help="Hover × Skydive × outros abertos")
    c.add_argument("--sistema", default="mac")
    c.add_argument("--assinatura", choices=["codex", "claude"])
    c.add_argument("--quero", help="lista separada por vírgula: " + ",".join(cmp.REQUISITOS))
    c.add_argument("--sem-api", action="store_true", help="não quero pagar API")
    c.add_argument("--tabela", action="store_true")
    m = s.add_parser("montar", help="qual peça usar em cada camada")
    m.add_argument("--assinatura", choices=["codex", "claude"])
    m.add_argument("--google", action="store_true", help="tenho chave do Google AI Studio")
    m.add_argument("--fish", action="store_true", help="tenho chave da Fish Audio")
    m.add_argument("--firecrawl", action="store_true", help="tenho chave do Firecrawl")
    m.add_argument("--local", action="store_true", help="tenho Ollama ou LM Studio rodando")
    m.add_argument("--privado", action="store_true", help="nada da tela pode sair do computador")
    g = s.add_parser("portao", help="as 5 perguntas para uma ação")
    g.add_argument("acao")
    f = s.add_parser("fluxos", help="cola de tarefas que já deram certo")
    f.add_argument("arquivo")
    f.add_argument("op", choices=["registrar", "salvar", "achar"])
    f.add_argument("pedido")
    f.add_argument("resto", nargs="*", help="registrar: passos (prefixo ! = falhou); salvar: nome")
    v = s.add_parser("voz", help="teste de voz sem você")
    v.add_argument("op", choices=["roteiro", "conferir"])
    v.add_argument("registro", nargs="?")
    r = s.add_parser("raiox", help="nota de um repositório antes de instalar")
    r.add_argument("pasta")
    r.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    if a.cmd == "fluxos":
        a.passos = a.resto
        a.nome = a.resto[0] if a.resto else ""
        if a.op == "salvar" and not a.nome:
            print("salvar: informe o nome do fluxo", file=sys.stderr)
            return 2
    return {"comparar": _comparar, "montar": _montar, "portao": _portao, "fluxos": _fluxos,
            "voz": _voz, "raiox": _raiox}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
