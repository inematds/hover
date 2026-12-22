import contextlib
import io
import unittest
from pathlib import Path

from kit.__main__ import main
from kit.comparar import PROJETOS, REQUISITOS, comparar, tabela
from kit.montar import montar
from kit.raiox import analisar

RAIZ = Path(__file__).resolve().parent.parent


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
        rc = main(list(args))
    return rc, buf.getvalue()


class TestComparar(unittest.TestCase):
    def test_sete_projetos_com_skydive(self):
        self.assertEqual(len(PROJETOS), 7)
        self.assertFalse(PROJETOS["skydive"]["aberto"])

    def test_linux_hover_nao_clica(self):
        r = {x["chave"]: x for x in comparar(sistema="linux")}
        self.assertFalse(r["hover"]["atende"])
        self.assertTrue(r["opensky"]["atende"])
        # a prévia do Hyprland aparece no motivo, sem contar como "clica"
        self.assertIn("Hyprland", r["hover"]["faltam"][0])

    def test_mac_com_claude_e_mcp(self):
        bons = {x["chave"] for x in comparar(sistema="mac", assinatura="claude", quero=["mcp"]) if x["atende"]}
        self.assertEqual(bons, {"hover", "open-skydive-anil"})

    def test_so_hover_tem_pesquisa_e_imagem(self):
        bons = [x["chave"] for x in comparar(quero=["pesquisa", "imagem"]) if x["atende"]]
        self.assertEqual(bons, ["hover"])
        # instalador assinado do Hover vale só no Mac
        tem = lambda s: next(x for x in comparar(sistema=s, quero=["instalador_assinado"]) if x["chave"] == "hover")["faltam"]
        self.assertEqual(tem("mac"), [])
        self.assertTrue(any("instalador assinado" in f for f in tem("windows")))

    def test_voz_duplex_e_local_ninguem_tem_menos_freefall(self):
        bons = [x["chave"] for x in comparar(quero=["voz_duplex", "voz_local"]) if x["atende"]]
        self.assertEqual(bons, ["freefall"])

    def test_requisito_errado(self):
        with self.assertRaises(ValueError):
            comparar(quero=["voar"])

    def test_sistema_errado(self):
        with self.assertRaises(ValueError):
            comparar(sistema="dos")

    def test_tabela_tem_todos(self):
        t = tabela()
        for p in PROJETOS.values():
            self.assertIn(p["nome"], t)

    def test_todo_requisito_existe_em_todo_projeto(self):
        for p in PROJETOS.values():
            for q in REQUISITOS:
                self.assertIn(q, p)


class TestMontar(unittest.TestCase):
    def test_privado_sem_local_recusa(self):
        with self.assertRaises(ValueError):
            montar(privado=True)

    def test_privado_tudo_no_pc(self):
        r = montar(privado=True, local=True, google_key=True, fish_key=True)
        self.assertEqual(r["pecas"]["execucao"][1], "fica no PC")
        self.assertIn("só texto", r["pecas"]["voz"][0])
        self.assertNotIn("Decision 2:", r["pecas"]["decisao"][0])

    def test_assinatura_sem_google_avisa_agy(self):
        r = montar(assinatura="claude")
        self.assertTrue(any("agy" in a for a in r["avisos"]))
        self.assertEqual(r["chaves"], [])

    def test_google_liga_decisao_voz_imagem(self):
        r = montar(google_key=True)
        self.assertIn("Decision 2", r["pecas"]["decisao"][0])
        self.assertIn("Gemini Live", r["pecas"]["voz"][0])
        self.assertIn("Studio", r["pecas"]["imagem"][0])

    def test_fish_vence_gemini_na_voz(self):
        self.assertIn("Fish", montar(google_key=True, fish_key=True)["pecas"]["voz"][0])

    def test_sem_nada_diz_o_que_falta(self):
        self.assertIn("falta", montar()["pecas"]["execucao"][0])

    def test_assinatura_errada(self):
        with self.assertRaises(ValueError):
            montar(assinatura="gemini")


class TestCLI(unittest.TestCase):
    def test_portao_codigos(self):
        self.assertEqual(rodar("portao", str(RAIZ / "exemplos/acao-pagar.json"))[0], 1)
        self.assertEqual(rodar("portao", str(RAIZ / "exemplos/acao-injecao.json"))[0], 3)

    def test_voz_exemplo_tem_uma_falha(self):
        rc, out = rodar("voz", "conferir", str(RAIZ / "exemplos/registro-voz.json"))
        self.assertEqual(rc, 1)
        self.assertIn("4 de 5", out)

    def test_comparar_e_montar(self):
        self.assertEqual(rodar("comparar", "--tabela")[0], 0)
        self.assertEqual(rodar("montar", "--privado")[0], 2)

    def test_raiox_no_app_copiado(self):
        app = RAIZ / "app"
        if not app.exists():
            self.skipTest("pasta app/ ausente")
        r = analisar(str(app))
        self.assertGreaterEqual(r["nota"], 7)


if __name__ == "__main__":
    unittest.main()
