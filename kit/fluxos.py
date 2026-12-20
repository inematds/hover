"""Fluxos salvos: guardar a "cola" de uma tarefa que já deu certo, para a IA não começar do zero.

Ideia do Hover: depois que uma tarefa dá certo DUAS vezes, ele oferece salvar os passos que
funcionaram ("Salve este fluxo como Notícias da manhã"). Na próxima vez, o planejador segue a cola
com dados novos. O próprio projeto avisa: a cola GUIA o planejador, não aprova ação nenhuma e
não mede ganho de velocidade. Aqui é igual: um arquivo JSON simples, que qualquer agente lê.

Regras deste kit:
  - só oferece salvar depois de 2 execuções que deram certo com os mesmos passos;
  - guarda só os passos que funcionaram (os que falharam saem da cola);
  - nunca guarda senha, chave ou número de cartão (o passo é recusado);
  - achar um fluxo é por palavras do pedido (sem IA), e a ação continua passando pelo portão.
"""
import json
import re
import unicodedata
from pathlib import Path

SEGREDO = re.compile(r"(sk-[A-Za-z0-9]{8,}|ghp_[A-Za-z0-9]{8,}|AIza[0-9A-Za-z_\-]{10,}|\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b"
                     r"|senha\s*[:=]|password\s*[:=]|api[_ ]?key\s*[:=])", re.I)
VAZIAS = {"a", "o", "as", "os", "de", "da", "do", "das", "dos", "e", "em", "no", "na", "um", "uma", "para",
          "pra", "com", "the", "of", "to", "in", "and", "me", "meu", "minha", "abra", "abre", "todas", "todos"}


def _palavras(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return {w for w in re.findall(r"[a-z0-9]+", t) if w not in VAZIAS and len(w) > 1}


class Fluxos:
    def __init__(self, arquivo):
        self.arquivo = Path(arquivo)
        self.dados = json.loads(self.arquivo.read_text()) if self.arquivo.exists() else {"execucoes": [], "fluxos": {}}

    def _grava(self):
        self.arquivo.parent.mkdir(parents=True, exist_ok=True)
        self.arquivo.write_text(json.dumps(self.dados, ensure_ascii=False, indent=2))

    def registrar(self, pedido, passos):
        """passos = lista de {"passo": texto, "ok": bool}. Devolve True quando já dá para oferecer salvar."""
        for p in passos:
            if SEGREDO.search(p["passo"]):
                raise ValueError(f"passo com senha/chave/cartão não é guardado: {p['passo'][:30]}…")
        bons = [p["passo"] for p in passos if p.get("ok")]
        deu_certo = bool(passos) and passos[-1].get("ok", False)
        self.dados["execucoes"].append({"pedido": pedido, "passos": bons, "deu_certo": deu_certo})
        self._grava()
        return self.oferecer(pedido)

    def oferecer(self, pedido):
        alvo = _palavras(pedido)
        iguais = [e for e in self.dados["execucoes"]
                  if e["deu_certo"] and _parecido(alvo, _palavras(e["pedido"]))]
        if len(iguais) < 2:
            return False
        return iguais[-1]["passos"] == iguais[-2]["passos"]

    def salvar(self, nome, pedido):
        if not self.oferecer(pedido):
            raise ValueError("ainda não: salve só depois de 2 vezes certas com os mesmos passos")
        ultima = [e for e in self.dados["execucoes"] if e["deu_certo"]
                  and _parecido(_palavras(pedido), _palavras(e["pedido"]))][-1]
        self.dados["fluxos"][nome] = {"pedido": pedido, "passos": ultima["passos"]}
        self._grava()
        return self.dados["fluxos"][nome]

    def achar(self, pedido):
        alvo = _palavras(pedido)
        melhor, nota = None, 0.0
        for nome, f in self.dados["fluxos"].items():
            n = _sobreposicao(alvo, _palavras(f["pedido"]) | _palavras(nome))
            if n > nota:
                melhor, nota = nome, n
        return (melhor, self.dados["fluxos"][melhor]) if melhor and nota >= 0.5 else (None, None)


def _jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def _sobreposicao(a, b):
    return len(a & b) / min(len(a), len(b)) if a and b else 0.0


def _parecido(a, b):
    return _jaccard(a, b) >= 0.5
