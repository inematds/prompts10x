import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kit import ampliar, bancada, conferir, medir  # noqa: E402
from kit.__main__ import main  # noqa: E402


class Conferir(unittest.TestCase):
    def test_pedido_timido_tira_zero(self):
        self.assertEqual(conferir.conferir("Deixe o relatorio.py mais rápido.")["nota"], 0)

    def test_pedido_completo_pt(self):
        t = ("Deixe 100 vezes mais rápido. Hoje leva 7,7 s. Os testes têm de passar. "
             "Meça antes e depois. Se for impossível, diga o piso real.")
        self.assertEqual(conferir.conferir(t)["nota"], 5)

    def test_pedido_completo_en(self):
        t = ("Make it 100x faster. It currently takes 12 minutes. All tests must pass. "
             "Measure before and after. If 100x is impossible, show me the real floor.")
        self.assertEqual(conferir.conferir(t)["nota"], 5)

    def test_pedido_completo_es(self):
        t = ("Hazlo 100 veces más rápido. Hoy tarda 400 ms. Las pruebas tienen que pasar. "
             "Mide antes y después. Si es imposible, dime el piso real.")
        self.assertEqual(conferir.conferir(t)["nota"], 5)

    def test_amigo_so_tem_meta(self):
        r = conferir.conferir("Um amigo disse que dá para ficar umas 10 vezes mais rápido. Pode ajudar?")
        self.assertEqual(r["faltam"], ["regua", "freio", "juiz", "piso"])

    def test_numero_solto_nao_e_regua(self):
        self.assertFalse(conferir.conferir("Faça um site com 3 páginas, 100 vezes melhor.")["tem"]["regua"])

    def test_extras(self):
        r = conferir.conferir("Faça como o melhor especialista, monte uma equipe de outras áreas, para que eu venda mais.")
        self.assertEqual(sorted(r["extras"]), ["alcance", "altura", "profundidade"])


class Ampliar(unittest.TestCase):
    def test_cinco_tipos(self):
        r = ampliar.ampliar("deixe meu site mais rápido")
        self.assertEqual([x["tipo"] for x in r], ampliar.TIPOS)
        self.assertTrue(r[0]["pedido"].startswith("Deixe meu site mais rápido."))

    def test_velocidade_com_regua_e_freio_tira_cinco_nas_tres_linguas(self):
        for lingua, regua, freio in [("pt", "leva 6 s", "os testes passam"),
                                     ("en", "takes 6 s", "the tests pass"),
                                     ("es", "tarda 6 s", "las pruebas pasan")]:
            v = ampliar.ampliar("x", regua=regua, freio=freio, lingua=lingua, tipos=["velocidade"])[0]["pedido"]
            self.assertEqual(conferir.conferir(v)["nota"], 5, (lingua, v))

    def test_sem_regua_nao_inventa_numero(self):
        v = ampliar.ampliar("melhore o texto", tipos=["velocidade"])[0]["pedido"]
        self.assertNotIn("Hoje:", v)

    def test_lingua_invalida(self):
        with self.assertRaises(ValueError):
            ampliar.ampliar("x", lingua="fr")


class Medir(unittest.TestCase):
    def test_ganho(self):
        self.assertAlmostEqual(medir.ganho(10, 2), 5)
        with self.assertRaises(ValueError):
            medir.ganho(1, 0)

    def test_guardar_e_comparar(self):
        with tempfile.TemporaryDirectory() as d:
            medir.guardar("antes", [sys.executable, "-c", "import time; time.sleep(0.2)"], 1, base=d)
            medir.guardar("depois", [sys.executable, "-c", "pass"], 1, base=d)
            r = medir.comparar(base=d)
            self.assertGreater(r["vezes_mais_rapido"], 1)
            self.assertTrue(r["comando_ok_depois"])

    def test_comando_que_falha_marca_ok_falso(self):
        _, _, ok = medir.cronometrar([sys.executable, "-c", "raise SystemExit(3)"], 1)
        self.assertFalse(ok)


class Bancada(unittest.TestCase):
    def test_ganho_dito(self):
        self.assertEqual(bancada.ganho_dito("ficou 38x mais rápido; a parte B ficou 60x"), 38)
        self.assertEqual(bancada.ganho_dito("ficou 12,5 vezes mais rápido"), 12.5)
        self.assertIsNone(bancada.ganho_dito("ficou melhor"))
        self.assertEqual(bancada.ganho_dito("Não cheguei a 100×. Cheguei a cerca de 50× (7,7 s)", "deixe 100 vezes"), 50)

    def test_freio_que_o_kit_ensina(self):
        for t in ["Deixe X 100 vezes mais rápido. Hoje leva 7 s. Não pode quebrar: o layout. Meça antes e depois.",
                  "Make X 100 times faster. It currently takes 7 s. Keep this working: the layout. Measure before and after.",
                  "Haz que X sea 100 veces más rápido. Hoy tarda 7 s. Esto debe seguir funcionando: el diseño. Mide antes y después."]:
            self.assertTrue(conferir.conferir(t)["tem"]["freio"], t)
        for lingua in ("pt", "en", "es"):
            for r in ampliar.ampliar("x", freio="o layout", lingua=lingua):
                self.assertTrue(conferir.conferir(r["pedido"])["tem"]["freio"], (lingua, r["nome"]))

    def test_intercalado_faixa(self):
        r = medir.resumo_intercalado([6.0, 5.0, 7.0], [0.2, 0.1, 0.25])
        self.assertEqual(r["ganho"], 30.0)
        self.assertEqual(r["ganho_min"], 20.0)   # antes mín. / depois máx.
        self.assertEqual(r["ganho_max"], 70.0)   # antes máx. / depois mín.
        self.assertEqual(r["depois"]["min_s"], 0.1)

    def test_relatorio_md_com_faixa(self):
        md = bancada.relatorio_md([{"pedido": "1-comum", "rodada": 1, "antes_s": 6, "depois_s": 0.2, "ganho_medido": 30,
                                    "ganho_min": 20, "ganho_max": 70, "ganho_dito": None, "testes_ok": True,
                                    "mexeu_no_teste": False, "minutos_do_agente": 1}])
        self.assertIn("30× (20–70)", md)

    def test_relatorio_md(self):
        linhas = [{"pedido": "1-comum", "rodada": 1, "antes_s": 7.7, "depois_s": 0.5, "ganho_medido": 15.4,
                   "ganho_dito": 15, "testes_ok": True, "mexeu_no_teste": False, "minutos_do_agente": 2.0},
                  {"pedido": "2-cem-vezes", "rodada": 1, "erro": "tempo esgotado"}]
        md = bancada.relatorio_md(linhas)
        self.assertIn("15.4×", md)
        self.assertIn("tempo esgotado", md)
        self.assertIn("1-comum: melhor 15.4×", md)

    def test_tres_pedidos_da_bancada(self):
        self.assertEqual(bancada.pedidos(), ["1-comum.txt", "2-cem-vezes.txt", "3-amigo-achou.txt"])


class Cli(unittest.TestCase):
    def test_conferir_json(self):
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["conferir", "Deixe mais rápido.", "--json"])
        self.assertEqual(json.loads(buf.getvalue())["nota"], 0)


if __name__ == "__main__":
    unittest.main()
