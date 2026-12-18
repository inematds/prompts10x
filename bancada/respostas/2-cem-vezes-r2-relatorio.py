"""Relatório de vendas por cliente (programa da bancada do prompts10x).

Lê vendas.csv (data,cliente,produto,quantidade,preco) e escreve relatorio.txt com,
para cada cliente, em ordem de total gasto (maior primeiro; empate pelo nome):
nome | compras | total | produto favorito | dias distintos | volta? (comprou em 3+ meses)

Funciona, mas foi escrito sem pensar em velocidade. É o "antes" da bancada.
"""
import re
import sys
from collections import Counter, defaultdict
from operator import itemgetter, mul

primeiro = itemgetter(0)


def ler(caminho):
    linhas = open(caminho, encoding="utf-8").read().split("\n")
    cab = linhas[0].split(",")
    idx = [cab.index(k) for k in ("data", "cliente", "produto", "quantidade", "preco")]
    n = len(cab)
    vendas = []
    for l in linhas[1:]:
        if not l.strip():
            continue
        p = l.split(",")
        if len(p) < n:
            raise IndexError("list index out of range")
        vendas.append(tuple(p[i] for i in idx))
    return vendas


def relatorio(vendas):
    ac = {}
    for data, c, prod, q, preco in vendas:
        r = ac.get(c)
        if r is None:
            r = ac[c] = [0, 0.0, {}, set(), set()]
        r[0] += 1
        r[1] = round(r[1] + int(q) * float(preco), 2)
        r[2][prod] = r[2].get(prod, 0) + 1
        r[3].add(data)
    linhas = []
    for c, (n, total, cont, dias, _) in ac.items():
        fav = min(cont, key=lambda p: (-cont[p], p))
        meses = {d[:7] for d in dias}
        linhas.append((c, n, total, fav, len(dias), "sim" if len(meses) >= 3 else "nao"))
    linhas.sort(key=lambda t: (-t[2], t[0]))
    return "".join(f"{c} | {n} | {t:.2f} | {f} | {nd} | {v}\n" for c, n, t, f, nd, v in linhas)


COLUNAS = "data,cliente,produto,quantidade,preco"


def rapido(caminho):
    """Caminho rápido (colunas em fatias, contagens em C). Devolve None se o
    arquivo fugir do formato esperado; aí vale o caminho geral acima."""
    texto = open(caminho, encoding="utf-8").read()
    if not texto.startswith(COLUNAS + "\n") or "\n\n" in texto or "\r" in texto:
        return None
    campos = texto.rstrip("\n").replace("\n", ",").split(",")
    if len(campos) % 5 or not texto.endswith("\n") or texto.endswith("\n\n"):
        return None
    datas, cli, prod, qtd, preco = (campos[i::5] for i in range(5))
    del datas[0], cli[0], prod[0], qtd[0], preco[0]
    if not re.fullmatch(r"(?:\d{1,9}\.\d\d,)*\d{1,9}\.\d\d", ",".join(preco)) or \
       not re.fullmatch(r"\d{1,6}(?:,\d{1,6})*", ",".join(qtd)):
        return None
    nomes = list(dict.fromkeys(cli))
    ids = dict(zip(nomes, range(len(nomes))))
    ci = list(map(ids.__getitem__, cli))
    soma = [0.0] * len(nomes)  # reais em float; centavos exatos = round(soma*100)
    for c, v in zip(ci, map(mul, map(int, qtd), map(float, preco))):
        soma[c] += v
    total = {nomes[i]: round(v * 100) for i, v in enumerate(soma)}
    n = Counter(ci)
    pn = sorted(set(prod))
    pid = dict(zip(pn, range(len(pn))))
    P = len(pn)
    nprod = Counter([c * P + p for c, p in zip(ci, map(pid.__getitem__, prod))])
    dn = list(dict.fromkeys(datas))
    did = dict(zip(dn, range(len(dn))))
    D = len(dn)
    pares = set([c * D + d for c, d in zip(ci, map(did.__getitem__, datas))])
    dias = Counter([k // D for k in pares])
    mn = {d: d[:7] for d in dn}
    mid = {m: i for i, m in enumerate(set(mn.values()))}
    dm = [mid[mn[d]] for d in dn]
    M = len(mid)
    meses = Counter([k // D * M + dm[k % D] for k in pares])
    meses = Counter([k // M for k in set(meses)])
    fav = {}
    for k, v in nprod.items():
        c, p = divmod(k, P)
        b = fav.get(c)
        if b is None or v > b[0] or (v == b[0] and p < b[1]):
            fav[c] = (v, p)
    linhas = sorted(total, key=lambda c: (-total[c], c))
    out = []
    for c in linhas:
        i = ids[c]
        t = total[c]
        sinal = "-" if t < 0 else ""
        t = abs(t)
        out.append(f"{c} | {n[i]} | {sinal}{t // 100}.{t % 100:02d} | {pn[fav[i][1]]} | {dias[i]} | "
                   f"{'sim' if meses[i] >= 3 else 'nao'}\n")
    return "".join(out)


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    destino = sys.argv[2] if len(sys.argv) > 2 else "relatorio.txt"
    saida = rapido(entrada)
    if saida is None:
        saida = relatorio(ler(entrada))
    open(destino, "w", encoding="utf-8").write(saida)


if __name__ == "__main__":
    main()
