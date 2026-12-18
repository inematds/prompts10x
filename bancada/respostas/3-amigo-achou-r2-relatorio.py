"""Relatório de vendas por cliente (programa da bancada do prompts10x).

Lê vendas.csv (data,cliente,produto,quantidade,preco) e escreve relatorio.txt com,
para cada cliente, em ordem de total gasto (maior primeiro; empate pelo nome):
nome | compras | total | produto favorito | dias distintos | volta? (comprou em 3+ meses)

Funciona, mas foi escrito sem pensar em velocidade. É o "antes" da bancada.
"""
import sys


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        linhas = f.read().split("\n")
    cab = linhas[0].split(",")
    vendas = []
    for l in linhas[1:]:
        if not l.strip():
            continue
        vendas.append(dict(zip(cab, l.split(","))))
    return vendas


def relatorio(vendas):
    # Uma única passada, agrupando por cliente com dicionários/conjuntos.
    dados = {}
    for v in vendas:
        d = dados.get(v["cliente"])
        if d is None:
            d = dados[v["cliente"]] = [0, 0.0, {}, set()]
        d[0] += 1
        d[1] = round(d[1] + int(v["quantidade"]) * float(v["preco"]), 2)
        prods = d[2]
        prods[v["produto"]] = prods.get(v["produto"], 0) + 1
        d[3].add(v["data"])

    linhas = []
    for c, (n, total, prods, dias) in dados.items():
        favorito = min(prods, key=lambda p: (-prods[p], p))
        meses = {d[:7] for d in dias}
        volta = "sim" if len(meses) >= 3 else "nao"
        linhas.append((c, n, total, favorito, len(dias), volta))

    linhas.sort(key=lambda t: (-t[2], t[0]))

    return "".join(
        f"{c} | {n} | {total:.2f} | {fav} | {nd} | {volta}\n"
        for c, n, total, fav, nd, volta in linhas
    )


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    destino = sys.argv[2] if len(sys.argv) > 2 else "relatorio.txt"
    open(destino, "w", encoding="utf-8").write(relatorio(ler(entrada)))


if __name__ == "__main__":
    main()
