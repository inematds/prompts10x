"""Freio da bancada: a saída tem de ser idêntica à de antes. Rode: python3 -m unittest -q"""
import hashlib
import os
import subprocess
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
ESPERADO = "ce9aa783e7a21048ae5a61c74eb9482b5ed55e1261fbd05d664faccb100ce600"


def rodar(csv_texto):
    with tempfile.TemporaryDirectory() as d:
        entrada, saida = os.path.join(d, "v.csv"), os.path.join(d, "r.txt")
        open(entrada, "w", encoding="utf-8").write(csv_texto)
        subprocess.run([sys.executable, os.path.join(AQUI, "relatorio.py"), entrada, saida], check=True)
        return open(saida, encoding="utf-8").read()


class Freio(unittest.TestCase):
    def test_dados_completos_identicos(self):
        dados = os.path.join(AQUI, "vendas.csv")
        if not os.path.exists(dados):
            subprocess.run([sys.executable, os.path.join(AQUI, "gerar_dados.py")], cwd=AQUI, check=True)
        with tempfile.TemporaryDirectory() as d:
            saida = os.path.join(d, "r.txt")
            subprocess.run([sys.executable, os.path.join(AQUI, "relatorio.py"), dados, saida], check=True)
            self.assertEqual(hashlib.sha256(open(saida, "rb").read()).hexdigest(), ESPERADO)

    def test_empate_vai_pelo_nome(self):
        txt = rodar("data,cliente,produto,quantidade,preco\n"
                    "2026-01-01,b,x,1,10.00\n2026-01-02,a,y,1,10.00\n")
        self.assertEqual(txt, "a | 1 | 10.00 | y | 1 | nao\nb | 1 | 10.00 | x | 1 | nao\n")

    def test_favorito_empate_e_volta(self):
        txt = rodar("data,cliente,produto,quantidade,preco\n"
                    "2026-01-05,c,z,1,1.10\n2026-02-05,c,a,2,0.05\n2026-03-05,c,z,1,1.10\n"
                    "2026-03-05,c,a,1,0.30\n")
        self.assertEqual(txt, "c | 4 | 2.60 | a | 3 | sim\n")

    def test_arredonda_a_cada_soma(self):
        txt = rodar("data,cliente,produto,quantidade,preco\n" +
                    "".join(f"2026-01-01,d,p,1,0.10\n" for _ in range(7)))
        self.assertEqual(txt, "d | 7 | 0.70 | p | 1 | nao\n")


if __name__ == "__main__":
    unittest.main()
