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
    idx = {nome: i for i, nome in enumerate(cab)}
    n = len(cab)
    vendas = []
    for l in linhas[1:]:
        if not l.strip():
            continue
        partes = l.split(",")
        v = {nome: partes[i] for nome, i in idx.items()}
        vendas.append(v)
    return vendas


def relatorio(vendas):
    info = {}
    for v in vendas:
        c = v["cliente"]
        d = info.get(c)
        if d is None:
            d = info[c] = [0, 0.0, {}, set()]
        d[0] += 1
        d[1] = round(d[1] + int(v["quantidade"]) * float(v["preco"]), 2)
        p = v["produto"]
        d[2][p] = d[2].get(p, 0) + 1
        d[3].add(v["data"])

    linhas = []
    for c, (n, total, prods, dias) in info.items():
        favorito = min(prods, key=lambda p: (-prods[p], p))
        meses = {x[:7] for x in dias}
        volta = "sim" if len(meses) >= 3 else "nao"
        linhas.append((c, n, total, favorito, len(dias), volta))

    linhas.sort(key=lambda t: (-t[2], t[0]))
    return "".join(f"{c} | {n} | {total:.2f} | {fav} | {nd} | {volta}\n"
                   for c, n, total, fav, nd, volta in linhas)


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    destino = sys.argv[2] if len(sys.argv) > 2 else "relatorio.txt"
    open(destino, "w", encoding="utf-8").write(relatorio(ler(entrada)))


if __name__ == "__main__":
    main()
