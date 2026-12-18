"""Relatório de vendas por cliente (programa da bancada do prompts10x).

Lê vendas.csv (data,cliente,produto,quantidade,preco) e escreve relatorio.txt com,
para cada cliente, em ordem de total gasto (maior primeiro; empate pelo nome):
nome | compras | total | produto favorito | dias distintos | volta? (comprou em 3+ meses)

Funciona, mas foi escrito sem pensar em velocidade. É o "antes" da bancada.
"""
import sys


def ler(caminho):
    linhas = open(caminho, encoding="utf-8").read().split("\n")
    cab = linhas[0].split(",")
    vendas = []
    for l in linhas[1:]:
        if not l.strip():
            continue
        partes = l.split(",")
        v = {}
        for i in range(len(cab)):
            v[cab[i]] = partes[i]
        vendas.append(v)
    return vendas


def relatorio(vendas):
    clientes = []
    for v in vendas:
        if v["cliente"] not in clientes:
            clientes.append(v["cliente"])

    linhas = []
    for c in clientes:
        compras = [v for v in vendas if v["cliente"] == c]
        total = 0.0
        for v in compras:
            total = round(total + int(v["quantidade"]) * float(v["preco"]), 2)
        produtos = [v["produto"] for v in compras]
        favorito = sorted(set(produtos), key=lambda p: (-produtos.count(p), p))[0]
        dias = []
        for v in compras:
            if v["data"] not in dias:
                dias.append(v["data"])
        meses = []
        for d in dias:
            if d[:7] not in meses:
                meses.append(d[:7])
        volta = "sim" if len(meses) >= 3 else "nao"
        linhas.append((c, len(compras), total, favorito, len(dias), volta))

    for i in range(len(linhas)):
        for j in range(len(linhas) - 1 - i):
            a, b = linhas[j], linhas[j + 1]
            if (-a[2], a[0]) > (-b[2], b[0]):
                linhas[j], linhas[j + 1] = b, a

    saida = ""
    for c, n, total, fav, nd, volta in linhas:
        saida = saida + f"{c} | {n} | {total:.2f} | {fav} | {nd} | {volta}\n"
    return saida


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    destino = sys.argv[2] if len(sys.argv) > 2 else "relatorio.txt"
    open(destino, "w", encoding="utf-8").write(relatorio(ler(entrada)))


if __name__ == "__main__":
    main()
