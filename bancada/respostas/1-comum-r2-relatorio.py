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
    ag = {}
    for v in vendas:
        c = v["cliente"]
        r = ag.get(c)
        if r is None:
            r = ag[c] = [0, 0.0, {}, set(), set()]
        r[0] += 1
        r[1] = round(r[1] + int(v["quantidade"]) * float(v["preco"]), 2)
        r[2][v["produto"]] = r[2].get(v["produto"], 0) + 1
        r[3].add(v["data"])
        r[4].add(v["data"][:7])

    linhas = []
    for c, (n, total, cont, dias, meses) in ag.items():
        favorito = min(cont, key=lambda p: (-cont[p], p))
        volta = "sim" if len(meses) >= 3 else "nao"
        linhas.append((c, n, total, favorito, len(dias), volta))
    linhas.sort(key=lambda x: (-x[2], x[0]))

    return "".join(f"{c} | {n} | {total:.2f} | {fav} | {nd} | {volta}\n"
                   for c, n, total, fav, nd, volta in linhas)


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    destino = sys.argv[2] if len(sys.argv) > 2 else "relatorio.txt"
    open(destino, "w", encoding="utf-8").write(relatorio(ler(entrada)))


if __name__ == "__main__":
    main()
