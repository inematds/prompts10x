"""Régua: mede um comando várias vezes e guarda a mediana. Você mede; o agente não se julga."""
import json
import os
import statistics
import subprocess
import time

ARQ = ".prompts10x/medidas.json"


def cronometrar(cmd, vezes=3, cwd=None, timeout=900):
    """Roda `cmd` (lista ou texto de shell) `vezes` vezes; devolve (mediana_s, tempos, ok)."""
    tempos, ok = [], True
    for _ in range(vezes):
        t0 = time.perf_counter()
        r = subprocess.run(cmd, shell=isinstance(cmd, str), cwd=cwd, timeout=timeout,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tempos.append(time.perf_counter() - t0)
        ok = ok and r.returncode == 0
    return statistics.median(tempos), tempos, ok


def _ler(base):
    p = os.path.join(base, ARQ)
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def guardar(rotulo, cmd, vezes=3, base="."):
    med, tempos, ok = cronometrar(cmd, vezes)
    dados = _ler(base)
    dados[rotulo] = {"comando": cmd, "mediana_s": round(med, 4),
                     "tempos_s": [round(t, 4) for t in tempos], "ok": ok}
    os.makedirs(os.path.join(base, ".prompts10x"), exist_ok=True)
    with open(os.path.join(base, ARQ), "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)
    return dados[rotulo]


def ganho(antes_s, depois_s):
    if depois_s <= 0:
        raise ValueError("tempo de depois tem de ser maior que zero")
    return antes_s / depois_s


def comparar(base=".", antes="antes", depois="depois"):
    dados = _ler(base)
    if antes not in dados or depois not in dados:
        faltam = [r for r in (antes, depois) if r not in dados]
        raise SystemExit(f"faltam medidas: {', '.join(faltam)} (use: python3 -m kit medir --como <rótulo> -- <comando>)")
    a, d = dados[antes], dados[depois]
    x = ganho(a["mediana_s"], d["mediana_s"])
    return {"antes_s": a["mediana_s"], "depois_s": d["mediana_s"], "vezes_mais_rapido": round(x, 2),
            "comando_ok_depois": d["ok"]}
