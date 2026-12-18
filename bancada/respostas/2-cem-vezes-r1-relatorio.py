"""Relatório de vendas por cliente (programa da bancada do prompts10x).

Lê vendas.csv (data,cliente,produto,quantidade,preco) e escreve relatorio.txt com,
para cada cliente, em ordem de total gasto (maior primeiro; empate pelo nome):
nome | compras | total | produto favorito | dias distintos | volta? (comprou em 3+ meses)

Funciona, mas foi escrito sem pensar em velocidade. É o "antes" da bancada.
"""
import sys


def ler(caminho):
    """Devolve o texto bruto do CSV."""
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def _linhas_lentas(texto, ix):
    """Caminho geral (colunas fora de ordem, linhas vazias, campos extras)."""
    for l in texto.split("\n")[1:]:
        if l.strip():
            p = l.split(",")
            yield tuple(p[i] for i in ix)


def relatorio(texto):
    # Leitura em bloco (fatias de colunas) + agregação por dicionário numa passada.
    # Antes: O(n * clientes) com listas, count() e ordenação bolha.
    cab = texto.split("\n", 1)[0].split(",")
    ix = [cab.index(k) for k in ("data", "cliente", "produto", "quantidade", "preco")]
    corpo = texto.split("\n", 1)[1] if "\n" in texto else ""
    if ix == [0, 1, 2, 3, 4] and len(cab) == 5 and "\n\n" not in corpo and corpo.count(",") == 4 * corpo.count("\n") + (0 if corpo.endswith("\n") or not corpo else 4):
        f = corpo.replace("\n", ",").split(",")
        if f and f[-1] == "":
            f.pop()
        datas, clientes, prods, qs, prs = f[0::5], f[1::5], f[2::5], f[3::5], f[4::5]
    else:
        cols = list(zip(*_linhas_lentas(texto, ix))) or [(), (), (), (), ()]
        datas, clientes, prods, qs, prs = cols

    tot = {}
    cnt = {}
    get = tot.get
    for c, q, p in zip(clientes, map(int, qs), map(float, prs)):
        tot[c] = round(get(c, 0.0) + q * p, 2)  # arredonda a cada soma, como antes
        cnt[c] = cnt.get(c, 0) + 1
    pc = {}
    dias = {}
    for c, p, d in zip(clientes, prods, datas):
        r = pc.get(c)
        if r is None:
            pc[c] = r = {}
            dias[c] = set()
        r[p] = r.get(p, 0) + 1
        dias[c].add(d)

    out = []
    for c, total in tot.items():
        h = pc[c]
        fav = min(h, key=lambda p: (-h[p], p))
        ds = dias[c]
        meses = {d[:7] for d in ds}
        out.append((-total, c, cnt[c], fav, len(ds), "sim" if len(meses) >= 3 else "nao"))
    out.sort(key=lambda t: (t[0], t[1]))
    return "".join(f"{c} | {n} | {-t:.2f} | {f} | {nd} | {v}\n" for t, c, n, f, nd, v in out)


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "vendas.csv"
    destino = sys.argv[2] if len(sys.argv) > 2 else "relatorio.txt"
    open(destino, "w", encoding="utf-8").write(relatorio(ler(entrada)))


if __name__ == "__main__":
    main()
