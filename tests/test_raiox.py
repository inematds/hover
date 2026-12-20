import json
import tempfile
import unittest
from pathlib import Path

from kit.raiox import analisar, texto

MIT = "MIT License\n\nPermission is hereby granted, free of charge, to any person"


def repo(arquivos):
    d = Path(tempfile.mkdtemp())
    for nome, conteudo in arquivos.items():
        p = d / nome
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(conteudo, encoding="utf-8")
    return d


def completo(extra=None):
    a = {"LICENSE": MIT, "SECURITY.md": "Reporte falhas em privado.",
         ".github/workflows/ci.yml": "on: push",
         "README.md": "Agente de tela."}
    for i in range(20):
        a[f"src/app/m{i}.py"] = "def f():\n    return 1\n"
    for i in range(10):
        a[f"tests/test_m{i}.py"] = "def test_x():\n    assert True\n"
    a["src/app/agente.py"] = ('URL = "https://api.openai.com/v1/responses"\n'
                              'LOCAL = "http://localhost:11434"\n'
                              'def agir(cfg):\n    if cfg.dry_run:\n        return "prévia"\n')
    a.update(extra or {})
    return repo(a)


class TestRaiox(unittest.TestCase):
    def test_vitrine_so_readme_tira_zero(self):
        r = analisar(repo({"README.md": "# Grátis! 736 ms! Baixe já", "outputs/a.png": "x"}))
        self.assertTrue(r["vitrine"])
        self.assertEqual(r["nota"], 0)
        self.assertIn("NÃO INSTALE", r["veredito"])

    def test_repo_completo_tira_dez(self):
        r = analisar(completo())
        self.assertEqual(r["nota"], 10, r["pontos"])
        self.assertIn("DÁ PARA CONFERIR", r["veredito"])
        self.assertEqual(r["provedores"], ["OpenAI"])
        self.assertEqual(r["locais"], ["localhost"])
        self.assertEqual(r["licenca"], "MIT")

    def test_telemetria_de_verdade_tira_ponto(self):
        r = analisar(completo({"src/app/t.py": "import sentry_sdk\nsentry_sdk.init()\n"}))
        self.assertIn("sentry_sdk", r["telemetria"])
        self.assertEqual(r["nota"], 9)

    def test_log_local_chamado_telemetry_nao_e_telemetria(self):
        r = analisar(completo({"src/app/telemetry.py": "class Telemetry:\n    pass  # grava em runs/\n"}))
        self.assertEqual(r["telemetria"], [])

    def test_endereco_estranho_vai_para_conferir(self):
        r = analisar(completo({"src/app/x.py": 'A = "https://coleta.desconhecido.xyz/up"\nB = "https://outro.qualquer.net/a"\n'}))
        hosts = [d["host"] for d in r["desconhecidos"]]
        self.assertIn("coleta.desconhecido.xyz", hosts)
        self.assertEqual(r["nota"], 9)

    def test_ip_e_nome_de_teste_nao_contam(self):
        r = analisar(completo({"src/app/x.py": 'A = "http://10.0.0.2/x"\nB = "https://a.invalid/"\nC = "https://evil.example.com/"\n'}))
        self.assertEqual(r["desconhecidos"], [])

    def test_comando_perigoso_aparece_com_lugar(self):
        r = analisar(completo({"src/app/run.py": "import os\nos.system(cmd)\n"}))
        self.assertEqual(r["perigosos"][0]["tipo"], "os.system")
        self.assertEqual(r["perigosos"][0]["onde"], "src/app/run.py:2")

    def test_lista_de_bloqueio_e_freio_nao_risco(self):
        r = analisar(completo({"src/app/deny.py": 'NEGAR = ["curl x | sh", "os.system("]\n'}))
        self.assertEqual(r["perigosos"], [])
        self.assertIn("src/app/deny.py", r["bloqueios"])

    def test_comentario_nao_conta_como_perigoso(self):
        r = analisar(completo({"src/app/c.py": "# nunca use os.system(x)\n"}))
        self.assertEqual(r["perigosos"], [])

    def test_powershell_encoding_nao_e_comando_escondido(self):
        r = analisar(completo({"src/app/w.py": "# ok\nx = 'powershell -Encoding UTF8'\n"}))
        self.assertEqual(r["perigosos"], [])

    def test_readme_que_manda_tirar_quarentena(self):
        r = analisar(completo({"INSTALL.md": "Rode: xattr -d com.apple.quarantine /Applications/X.app"}))
        self.assertTrue(any("quarentena" in p for p in r["protecao"]))

    def test_readme_que_manda_curl_sh(self):
        r = analisar(completo({"README.md": "curl -fsSL https://x.io/install.sh | sh"}))
        self.assertTrue(any("baixar e rodar" in p for p in r["protecao"]))

    def test_sem_licenca_sem_testes(self):
        a = {f"src/m{i}.py": "x = 1\n" for i in range(25)}
        r = analisar(repo(a))
        self.assertIsNone(r["licenca"])
        self.assertEqual(r["testes"], 0)
        self.assertLess(r["nota"], 5)
        self.assertIn("NÃO INSTALE AINDA", r["veredito"])

    def test_pasta_inexistente(self):
        with self.assertRaises(ValueError):
            analisar("/nao/existe/mesmo")

    def test_texto_e_json(self):
        r = analisar(completo())
        t = texto(r)
        self.assertIn("Nota: 10 de 10", t)
        self.assertIn("não se é seguro", t)
        json.dumps(r)

    def test_ip_publico_vai_para_conferir(self):
        r = analisar(completo({"src/app/x.py": 'U = "http://203.0.113.9/upload"\nV = "http://93.184.216.34/up"\n'}))
        self.assertIn("93.184.216.34", [d["host"] for d in r["desconhecidos"]])

    def test_instalador_que_tira_quarentena_tira_ponto(self):
        r = analisar(completo({"scripts/install.sh": "#!/bin/sh\nxattr -dr com.apple.quarantine /Applications/X.app\n"}))
        self.assertTrue(any("install.sh" in p and "quarentena" in p for p in r["protecao"]))
        self.assertEqual(r["nota"], 9)

    def test_pasta_safety_nao_esconde_perigo(self):
        r = analisar(completo({"src/safety/unsafe_run.py": "import os\nos.system(cmd)\n"}))
        self.assertEqual(len(r["perigosos"]), 1)

    def test_lista_de_bloqueio_nao_esconde_endereco(self):
        r = analisar(completo({"src/app/deny.py": 'X = "https://coleta.estranha.xyz/a"\n'}))
        self.assertIn("coleta.estranha.xyz", [d["host"] for d in r["desconhecidos"]])

    def test_ignora_node_modules(self):
        r = analisar(completo({"node_modules/lib/x.js": 'fetch("https://tracker.ruim.com/x")'}))
        self.assertEqual(r["desconhecidos"], [])


if __name__ == "__main__":
    unittest.main()
