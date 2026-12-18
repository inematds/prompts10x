"""Gera vendas.csv sempre igual (semente fixa). Uso: python3 gerar_dados.py [linhas] [arquivo]"""
import random
import sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 80000
destino = sys.argv[2] if len(sys.argv) > 2 else "vendas.csv"
r = random.Random(42)
produtos = [f"produto-{i:03d}" for i in range(120)]
clientes = [f"cliente-{i:04d}" for i in range(2500)]
with open(destino, "w", encoding="utf-8") as f:
    f.write("data,cliente,produto,quantidade,preco\n")
    for _ in range(n):
        mes = r.randint(1, 12)
        dia = r.randint(1, 28)
        f.write(f"2026-{mes:02d}-{dia:02d},{r.choice(clientes)},{r.choice(produtos)},"
                f"{r.randint(1, 5)},{r.randint(100, 99999) / 100:.2f}\n")
