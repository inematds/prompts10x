"""Bancada: o mesmo programa lento, três pedidos diferentes, e quem mede somos nós.

Cada rodada copia bancada/tarefa/ para uma pasta temporária, entrega o pedido ao agente
(`claude -p`, pela assinatura), devolve os testes ORIGINAIS (o agente não pode afrouxar o freio)
e mede o relatorio.py 10 vezes, intercalado com o original (antes, depois, antes…),
com mediana, mínimo e máximo: uma diferença menor que a faixa é ruído, não vitória. O que o agente DIZ que ganhou fica ao lado do que a régua mediu.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

from . import medir

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAREFA = os.path.join(RAIZ, "bancada", "tarefa")
PEDIDOS = os.path.join(RAIZ, "bancada", "pedidos")
RESULT = os.path.join(RAIZ, "bancada", "resultados.jsonl")
COMANDO = "claude -p --model {modelo} --dangerously-skip-permissions"
RODAR_RELATORIO = [sys.executable, "relatorio.py", "vendas.csv", "saida-medida.txt"]

_DITO = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:x|×|vezes)(?![a-zà-ú0-9])", re.I)


def ganho_dito(resposta, pedido=""):
    """Primeiro 'N x' / 'N vezes' que o agente escreveu (o que ele DIZ que ganhou; a resposta abre pelo resultado).
    Números que já estavam no pedido (a meta: 10, 100) não contam."""
    meta = {float(v.replace(",", ".")) for v in _DITO.findall(pedido)}
    vals = [float(v.replace(",", ".")) for v in _DITO.findall(resposta)]
    vals = [v for v in vals if 1 < v < 100000 and v not in meta]
    return vals[0] if vals else None


def pedidos():
    return sorted(f for f in os.listdir(PEDIDOS) if f.endswith(".txt"))


def preparar(destino):
    shutil.copytree(TAREFA, destino, ignore=shutil.ignore_patterns("__pycache__", "relatorio.txt", "saida-*.txt"))
    if not os.path.exists(os.path.join(destino, "vendas.csv")):
        subprocess.run([sys.executable, "gerar_dados.py"], cwd=destino, check=True)


def testes_ok(pasta):
    r = subprocess.run([sys.executable, "-m", "unittest", "-q", "test_relatorio"], cwd=pasta,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=600)
    return r.returncode == 0, r.stdout[-400:]


VEZES = 10


def medir_par(pasta_depois, vezes=VEZES):
    """Mede o original e a versão nova intercalados, numa cópia limpa do original."""
    with tempfile.TemporaryDirectory(prefix="p10x-orig-") as tmp:
        orig = os.path.join(tmp, "tarefa")
        preparar(orig)
        return medir.intercalado(RODAR_RELATORIO, orig, pasta_depois, vezes)


def remedir(vezes=VEZES, destino=None):
    """Re-mede o código guardado de cada rodada (respostas/*-relatorio.py) contra o original, intercalado."""
    guard = os.path.join(RAIZ, "bancada", "respostas")
    destino = destino or os.path.join(RAIZ, "bancada", "remedicao.jsonl")
    linhas = []
    for arq in sorted(f for f in os.listdir(guard) if f.endswith("-relatorio.py")):
        with tempfile.TemporaryDirectory(prefix="p10x-re-") as tmp:
            pasta = os.path.join(tmp, "tarefa")
            preparar(pasta)
            shutil.copy(os.path.join(guard, arq), os.path.join(pasta, "relatorio.py"))
            ok, _ = testes_ok(pasta)
            m = medir_par(pasta, vezes)
        nome = arq[:-len("-relatorio.py")]
        linha = {"pedido": nome.rsplit("-r", 1)[0], "rodada": int(nome.rsplit("-r", 1)[1]), "vezes": vezes,
                 "antes_s": m["antes"]["mediana_s"], "depois_s": m["depois"]["mediana_s"],
                 "depois_min_s": m["depois"]["min_s"], "depois_max_s": m["depois"]["max_s"],
                 "ganho_medido": m["ganho"], "ganho_min": m["ganho_min"], "ganho_max": m["ganho_max"],
                 "testes_ok": ok and m["ok"], "data": time.strftime("%Y-%m-%d %H:%M")}
        linhas.append(linha)
        print("  ", json.dumps(linha, ensure_ascii=False), flush=True)
    with open(destino, "a", encoding="utf-8") as f:
        for l in linhas:
            f.write(json.dumps(l, ensure_ascii=False) + "\n")
    return linhas


def uma_rodada(pedido_arq, rodada, modelo, antes_s=None, comando=COMANDO, timeout=1800, guardar_em=None):
    texto = open(os.path.join(PEDIDOS, pedido_arq), encoding="utf-8").read().strip()
    with tempfile.TemporaryDirectory(prefix="p10x-") as tmp:
        pasta = os.path.join(tmp, "tarefa")
        preparar(pasta)
        teste_original = open(os.path.join(pasta, "test_relatorio.py"), encoding="utf-8").read()
        t0 = time.time()
        r = subprocess.run(comando.format(modelo=modelo), shell=True, cwd=pasta, input=texto,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=timeout)
        minutos = round((time.time() - t0) / 60, 1)
        resposta = r.stdout
        mexeu = open(os.path.join(pasta, "test_relatorio.py"), encoding="utf-8").read() != teste_original
        open(os.path.join(pasta, "test_relatorio.py"), "w", encoding="utf-8").write(teste_original)  # juiz de fora
        ok, saida_testes = testes_ok(pasta)
        m = medir_par(pasta)
        rodou = m["ok"]
        antes_s, depois_s = m["antes"]["mediana_s"], m["depois"]["mediana_s"]
        if guardar_em:
            os.makedirs(guardar_em, exist_ok=True)
            base = os.path.join(guardar_em, f"{pedido_arq[:-4]}-r{rodada}")
            shutil.copy(os.path.join(pasta, "relatorio.py"), base + "-relatorio.py")
            open(base + "-resposta.txt", "w", encoding="utf-8").write(resposta)
        return {
            "pedido": pedido_arq[:-4], "rodada": rodada, "modelo": modelo,
            "antes_s": round(antes_s, 3), "depois_s": round(depois_s, 3),
            "ganho_medido": m["ganho"] if rodou and depois_s > 0 else None,
            "ganho_min": m["ganho_min"] if rodou else None, "ganho_max": m["ganho_max"] if rodou else None,
            "depois_min_s": m["depois"]["min_s"], "depois_max_s": m["depois"]["max_s"], "vezes": VEZES,
            "ganho_dito": ganho_dito(resposta, texto), "testes_ok": ok and rodou, "mexeu_no_teste": mexeu,
            "minutos_do_agente": minutos, "saida_agente_rc": r.returncode,
            "data": time.strftime("%Y-%m-%d %H:%M"),
        }


def rodar(modelo, rodadas, quais=None, comando=COMANDO, timeout=1800):
    antes_s = None  # cada rodada mede o original intercalado com a versão nova
    guardar = os.path.join(RAIZ, "bancada", "respostas")
    for rodada in range(1, rodadas + 1):
        for p in pedidos():
            if quais and not any(p.startswith(q) for q in quais):
                continue
            print(f"rodada {rodada} · {p} …", flush=True)
            try:
                linha = uma_rodada(p, rodada, modelo, antes_s, comando, timeout, guardar)
            except subprocess.TimeoutExpired:
                linha = {"pedido": p[:-4], "rodada": rodada, "modelo": modelo, "erro": "tempo esgotado",
                         "data": time.strftime("%Y-%m-%d %H:%M")}
            with open(RESULT, "a", encoding="utf-8") as f:
                f.write(json.dumps(linha, ensure_ascii=False) + "\n")
            print("  ", json.dumps(linha, ensure_ascii=False), flush=True)


def ler_resultados(caminho=RESULT):
    if not os.path.exists(caminho):
        return []
    return [json.loads(l) for l in open(caminho, encoding="utf-8") if l.strip()]


def relatorio_md(linhas):
    if not linhas:
        return "Ainda sem rodadas. Rode: python3 -m kit bancada rodar\n"
    out = ["| Pedido | Rodada | Antes | Depois | Ganho medido | O agente disse | Testes | Mexeu no teste | Minutos |",
           "|---|---|---|---|---|---|---|---|---|"]
    for l in linhas:
        if "erro" in l:
            out.append(f"| {l['pedido']} | {l['rodada']} | — | — | — | — | {l['erro']} | — | — |")
            continue
        dito = f"{l['ganho_dito']:g}×" if l.get("ganho_dito") else "—"
        gm = f"{l['ganho_medido']:g}×" if l.get("ganho_medido") else "—"
        if l.get("ganho_min") and l.get("ganho_max"):
            gm += f" ({l['ganho_min']:g}–{l['ganho_max']:g})"
        out.append(f"| {l['pedido']} | {l['rodada']} | {l['antes_s']:.2f} s | {l['depois_s']:.3f} s | {gm} | {dito} | "
                   f"{'passam' if l['testes_ok'] else 'FALHAM'} | {'sim' if l['mexeu_no_teste'] else 'não'} | {l['minutos_do_agente']} |")
    out.append("")
    out.append("Resumo por pedido (só rodadas com os testes passando):")
    out.append("")
    por = {}
    for l in linhas:
        if l.get("testes_ok") and l.get("ganho_medido"):
            por.setdefault(l["pedido"], []).append(l["ganho_medido"])
    for p, gs in sorted(por.items()):
        out.append(f"- {p}: melhor {max(gs):g}×, pior {min(gs):g}× ({len(gs)} rodada(s))")
    return "\n".join(out) + "\n"
