"""Confere se um pedido tem os 5 ingredientes do pedido ambicioso (PT, EN e ES).

1 meta grande · 2 régua (o número de hoje) · 3 freio (o que não pode quebrar)
4 juiz de fora (você mede/prova, não o agente) · 5 piso honesto (o que fazer se não der)
Extras (as outras ambições): altura, profundidade, alcance.
"""
import re

_N = r"\d+(?:[.,]\d+)?"
_UNID = (r"(?:ms|s|seg|segundos?|seconds?|segundos?|min|minutos?|minutes?|h|horas?|hours?|"
         r"linhas|lines|líneas|%|kb|mb|gb|erros?|errors?|errores|casos|cases|reais|dólares|dollars|d[oó]lares|"
         r"cliques|clicks|passos|steps|pasos|páginas|pages|p[aá]ginas|dias|days|d[ií]as|de \d+|of \d+|out of \d+)")

INGREDIENTES = [
    ("meta", "meta grande", [
        r"\b\d{2,}\s*(?:x|×|vezes|times|veces)\b", r"\b(?:dez|cem|mil|ten|hundred|thousand|diez|cien)\s+(?:vezes|times|veces)\b",
        r"\b(?:metade|half|mitad)\b", r"\btodos? os bugs|every bug|cada bug|todos los bugs\b",
        r"\bpiso\b|\bfloor\b|\bm[ií]nimo poss[ií]vel\b|\bas fast as possible\b|\bo mais r[aá]pido poss[ií]vel\b|\blo m[aá]s r[aá]pido posible\b"]),
    ("regua", "régua (o número de hoje)", [
        rf"(?:hoje|atualmente|leva|demora|today|currently|takes|hoy|actualmente|tarda)[^.\n]{{0,40}}?{_N}\s*{_UNID}",
        rf"{_N}\s*{_UNID}[^.\n]{{0,30}}(?:hoje|agora|today|now|hoy|ahora)"]),
    ("freio", "freio (o que não pode quebrar)", [
        r"\btestes?\b[^.\n]{0,40}\b(?:passa|passam|passar|verde)", r"\btests?\b[^.\n]{0,40}\b(?:pass|green)",
        r"\bpruebas?\b[^.\n]{0,40}\b(?:pasa|pasan|pasar)", r"sem quebrar|without breaking|sin romper",
        r"id[eê]ntic[ao]|identical|byte a byte|byte for byte|byte por byte",
        r"n[aã]o (?:mexa|toque|apague|mude)|don'?t (?:touch|change|delete)|no (?:toques|cambies|borres)",
        # o rótulo que o próprio kit e o guia ensinam ("Freio: …", "Não pode quebrar: …")
        r"\bfreio\s*:|n[aã]o pode quebrar|\bguardrail\s*:|\bbrake\s*:|keep [^.\n]{0,40}\bworking|must not break",
        r"\bfreno\s*:|no (?:se )?puede romper|debe seguir funcionando"]),
    ("juiz", "juiz de fora (prova medida)", [
        r"\bme[cç]a\b|\bmedi[cç][aã]o\b|\bmedir\b|\bcronometr", r"\bmeasure|\bbenchmark|\bprofil",
        r"\bmide\b|\bmedici[oó]n\b|\bmedir\b", r"\bprov[ea]\b|\bprove\b|\bproof\b|\bprueba\b|\bdemuestr",
        r"antes e depois|before and after|antes y despu[eé]s"]),
    ("piso", "piso honesto (se não der)", [
        r"se (?:\d+ vezes |isso )?(?:for|ficar) imposs[ií]vel|se n[aã]o (?:der|chegar|conseguir)",
        r"if (?:\w+ ){0,3}(?:is |proves )?impossible|if you can'?t|if it can'?t",
        r"si (?:\w+ ){0,3}(?:es )?imposible|si no (?:llegas|puedes|se puede)",
        r"piso real|real floor|true floor|piso de verdad|o limite real|the real limit|el l[ií]mite real"]),
]

EXTRAS = [
    ("altura", "altura (o objetivo além da tarefa)", [
        r"para que|o objetivo|o que eu quero (?:é|que aconte[cç]a)|so that|the goal|what i want|para que|el objetivo|lo que quiero"]),
    ("profundidade", "profundidade (como o melhor especialista)", [
        r"especialista|o melhor|os melhores|expert|the best|world-class|experto|los mejores|ferramentas? d[oe]s? (?:melhores|profissionais)"]),
    ("alcance", "alcance (outras áreas)", [
        r"outras? [aá]reas?|outros? campos?|equipe|time de|other fields|another field|team of|crew|otras? [aá]reas|otros campos|equipo"]),
]

DICA = {
    "meta": "Peça grande e um número só: \"deixe 100 vezes mais rápido\" ou \"chegue ao piso\".",
    "regua": "Diga o número de hoje: \"hoje leva 7,7 s\" (tempo, erros, linhas, cliques).",
    "freio": "Diga o que não pode quebrar: \"os testes têm de passar, com a saída idêntica\".",
    "juiz": "Peça a prova medida: \"meça antes e depois\". E meça você também (python3 -m kit medir).",
    "piso": "Dê a saída honesta: \"se for impossível, diga o piso real e prove\".",
}


def conferir(texto):
    t = texto.lower()
    tem = {}
    for chave, nome, padroes in INGREDIENTES + EXTRAS:
        tem[chave] = any(re.search(p, t) for p in padroes)
    nucleo = [c for c, _, _ in INGREDIENTES]
    nota = sum(tem[c] for c in nucleo)
    return {"nota": nota, "de": len(nucleo), "tem": tem,
            "faltam": [c for c in nucleo if not tem[c]],
            "dicas": [DICA[c] for c in nucleo if not tem[c]],
            "extras": [c for c, _, _ in EXTRAS if tem[c]]}


def nomes():
    return {c: n for c, n, _ in INGREDIENTES + EXTRAS}
