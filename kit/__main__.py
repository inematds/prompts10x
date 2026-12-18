"""prompts10x — peça mais à IA, com régua e freio.

  python3 -m kit ampliar "deixe meu site mais rápido" --regua "carrega em 6 s" --freio "o layout não muda"
  python3 -m kit conferir "Deixe o relatório 100 vezes mais rápido. Hoje leva 7,7 s. ..."
  python3 -m kit medir --como antes -- python3 meu_script.py
  python3 -m kit medir --como depois -- python3 meu_script.py
  python3 -m kit comparar
  python3 -m kit bancada rodar [--modelo claude-sonnet-5-5] [--rodadas 2]
  python3 -m kit bancada relatorio
  python3 -m kit bancada remedir [--vezes 10]   (re-mede o código guardado, intercalado)
"""
import argparse
import json
import sys

from . import ampliar as amp
from . import bancada as banc
from . import conferir as conf
from . import medir as med

VERSAO = "0.1.0"


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="prompts10x: peça mais à IA, com régua e freio.")
    p.add_argument("--versao", action="version", version=VERSAO)
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("ampliar", help="transforma um pedido tímido em 5 pedidos ambiciosos")
    a.add_argument("pedido")
    a.add_argument("--regua", default="", help="o número de hoje (ex.: 'leva 7,7 s')")
    a.add_argument("--freio", default="", help="o que não pode quebrar (ex.: 'os testes passam')")
    a.add_argument("--objeto", default="", help="para o pedido do amigo (ex.: 'meu relatório')")
    a.add_argument("--lingua", default="pt", choices=["pt", "en", "es"])
    a.add_argument("--tipo", action="append", choices=amp.TIPOS, help="só estes tipos (pode repetir)")
    a.add_argument("--json", action="store_true")

    c = sub.add_parser("conferir", help="dá nota 0–5 ao pedido e diz o que falta")
    c.add_argument("pedido", nargs="?", help="texto do pedido (ou pelo stdin)")
    c.add_argument("--json", action="store_true")

    m = sub.add_parser("medir", help="mede um comando (mediana) e guarda com um rótulo")
    m.add_argument("--como", required=True, help="rótulo: antes, depois, v2…")
    m.add_argument("--vezes", type=int, default=3)
    m.add_argument("comando", nargs=argparse.REMAINDER)

    k = sub.add_parser("comparar", help="quantas vezes mais rápido entre dois rótulos")
    k.add_argument("--antes", default="antes")
    k.add_argument("--depois", default="depois")

    b = sub.add_parser("bancada", help="o teste real: 3 pedidos no mesmo programa lento")
    bs = b.add_subparsers(dest="acao", required=True)
    br = bs.add_parser("rodar")
    br.add_argument("--modelo", default="claude-sonnet-5-5")
    br.add_argument("--rodadas", type=int, default=2)
    br.add_argument("--so", action="append", help="só pedidos que começam com isto (ex.: 1, 2-cem)")
    br.add_argument("--comando", default=banc.COMANDO, help="comando do agente; {modelo} é trocado")
    br.add_argument("--timeout", type=int, default=1800)
    bs.add_parser("relatorio")
    bm = bs.add_parser("remedir", help="re-mede o código guardado contra o original, intercalado")
    bm.add_argument("--vezes", type=int, default=banc.VEZES)

    o = p.parse_args(argv)
    if o.cmd == "ampliar":
        res = amp.ampliar(o.pedido, o.regua, o.freio, o.objeto, o.lingua, o.tipo)
        if o.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            for r in res:
                print(f"## {r['nome']}\n\n{r['pedido']}\n")
    elif o.cmd == "conferir":
        texto = o.pedido if o.pedido else sys.stdin.read()
        r = conf.conferir(texto)
        if o.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        else:
            n = conf.nomes()
            print(f"nota {r['nota']}/{r['de']}")
            for chave in ["meta", "regua", "freio", "juiz", "piso"]:
                print(f"  {'✔' if r['tem'][chave] else '✘'} {n[chave]}")
            if r["extras"]:
                print("  extras: " + ", ".join(n[e] for e in r["extras"]))
            for d in r["dicas"]:
                print(f"  → {d}")
    elif o.cmd == "medir":
        cmd = o.comando[1:] if o.comando[:1] == ["--"] else o.comando
        if not cmd:
            p.error("faltou o comando depois de --")
        r = med.guardar(o.como, cmd, o.vezes)
        print(f"{o.como}: {r['mediana_s']:.3f} s (mediana de {o.vezes}){'' if r['ok'] else ' — o comando FALHOU'}")
    elif o.cmd == "comparar":
        r = med.comparar(antes=o.antes, depois=o.depois)
        aviso = "" if r["comando_ok_depois"] else "  ATENÇÃO: o comando de depois falhou; o ganho não vale."
        print(f"{r['antes_s']:.3f} s → {r['depois_s']:.3f} s = {r['vezes_mais_rapido']:g} vezes mais rápido.{aviso}")
    elif o.cmd == "bancada":
        if o.acao == "rodar":
            banc.rodar(o.modelo, o.rodadas, o.so, o.comando, o.timeout)
        elif o.acao == "remedir":
            banc.remedir(o.vezes)
            return 0
        print(banc.relatorio_md(banc.ler_resultados()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
