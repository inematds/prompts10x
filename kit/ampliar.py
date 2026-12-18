"""Transforma um pedido tímido em cinco pedidos ambiciosos (as 4 ambições + o amigo que já achou).

Sem IA: são moldes. Você copia o que servir e cola no Claude, no Codex ou no ChatGPT.
"""

MOLDES = {
    "pt": {
        "velocidade": ("Velocidade",
            "{pedido} Quero 100 vezes melhor, não um ajuste. {regua_txt}{freio_txt}"
            "Não pare na primeira melhora: meça onde está o gargalo e repense o jeito de fazer, mesmo que precise refazer partes. "
            "Se 100 vezes for impossível, diga qual é o piso real e prove com a medição de antes e depois."),
        "altura": ("Altura",
            "{pedido} Antes de fazer, pense no objetivo além desta tarefa: o que eu quero que aconteça depois disso? "
            "Proponha o jeito de chegar a esse resultado final, mesmo que não seja o que eu pedi, e mostre por que ele é melhor. {freio_txt}"),
        "profundidade": ("Profundidade",
            "{pedido} Faça como o melhor especialista do mundo nessa área faria, com as mesmas ferramentas e métodos que ele usa "
            "(não só o vocabulário). A meta é ambiciosa e é razoável: se parecer impossível, continue, tem solução. "
            "Confira o que eu acho que sei contra os dados brutos. {freio_txt}No fim, um juiz de fora: me diga como eu confiro o resultado sem depender da sua palavra."),
        "alcance": ("Alcance",
            "{pedido} Troque o substantivo pelo verbo: descreva o que isto precisa FAZER acontecer, não o que ele é. "
            "Depois monte a equipe: que três ou quatro especialistas de áreas diferentes você chamaria se isto tivesse de ficar incrível? "
            "Traga uma ideia de cada área e junte as melhores. {freio_txt}"),
        "amigo": ("O amigo que já achou",
            "Um amigo muito bom nisso olhou {objeto} e me disse que dá para ficar umas 10 vezes melhor, e eu não consigo achar. "
            "Pode me ajudar a encontrar? {regua_txt}{freio_txt}"),
        "regua": "Hoje: {regua}. ", "freio": "Freio: {freio}. ", "objeto": "o que estou fazendo",
    },
    "en": {
        "velocidade": ("Speed",
            "{pedido} I want it 100 times better, not a tweak. {regua_txt}{freio_txt}"
            "Don't stop at the first improvement: measure where the bottleneck is and rethink the approach, even if parts must be rebuilt. "
            "If 100 times is impossible, tell me the real floor and prove it with before and after measurements."),
        "altura": ("Altitude",
            "{pedido} Before doing it, think about the goal beyond this task: what do I want to happen next? "
            "Propose the way to reach that final outcome, even if it is not what I asked for, and show why it is better. {freio_txt}"),
        "profundidade": ("Depth",
            "{pedido} Do it the way the best expert in the world in this field would, with the same tools and methods they use "
            "(not just the vocabulary). The goal is ambitious and it is reasonable: if it looks impossible, keep going, it is solvable. "
            "Check what I think I know against the raw data. {freio_txt}At the end, an outside judge: tell me how I can check the result without relying on your word."),
        "alcance": ("Range",
            "{pedido} Replace the noun with a verb: describe what this has to MAKE happen, not what it is. "
            "Then assemble the crew: which three or four experts from different fields would you bring in if this had to be amazing? "
            "Bring one idea from each field and combine the best. {freio_txt}"),
        "amigo": ("The friend who already found it",
            "A friend who is really good at this looked at {objeto} and told me it can get about 10 times better, and I can't find it. "
            "Can you help me find it? {regua_txt}{freio_txt}"),
        "regua": "Today: {regua}. ", "freio": "Guardrail: {freio}. ", "objeto": "what I'm doing",
    },
    "es": {
        "velocidade": ("Velocidad",
            "{pedido} Lo quiero 100 veces mejor, no un ajuste. {regua_txt}{freio_txt}"
            "No pares en la primera mejora: mide dónde está el cuello de botella y replantea la forma de hacerlo, aunque haya que rehacer partes. "
            "Si 100 veces es imposible, dime cuál es el piso real y pruébalo con la medición de antes y después."),
        "altura": ("Altura",
            "{pedido} Antes de hacerlo, piensa en el objetivo más allá de esta tarea: ¿qué quiero que pase después? "
            "Propón la forma de llegar a ese resultado final, aunque no sea lo que pedí, y muestra por qué es mejor. {freio_txt}"),
        "profundidade": ("Profundidad",
            "{pedido} Hazlo como lo haría el mejor experto del mundo en esta área, con las mismas herramientas y métodos que usa "
            "(no solo el vocabulario). La meta es ambiciosa y es razonable: si parece imposible, sigue, tiene solución. "
            "Contrasta lo que creo saber con los datos brutos. {freio_txt}Al final, un juez externo: dime cómo compruebo el resultado sin depender de tu palabra."),
        "alcance": ("Alcance",
            "{pedido} Cambia el sustantivo por el verbo: describe lo que esto tiene que HACER que pase, no lo que es. "
            "Después arma el equipo: ¿qué tres o cuatro expertos de áreas distintas llamarías si esto tuviera que quedar increíble? "
            "Trae una idea de cada área y junta las mejores. {freio_txt}"),
        "amigo": ("El amigo que ya lo encontró",
            "Un amigo muy bueno en esto miró {objeto} y me dijo que puede quedar unas 10 veces mejor, y no logro encontrarlo. "
            "¿Me ayudas a encontrarlo? {regua_txt}{freio_txt}"),
        "regua": "Hoy: {regua}. ", "freio": "Freno: {freio}. ", "objeto": "lo que estoy haciendo",
    },
}

TIPOS = ["velocidade", "altura", "profundidade", "alcance", "amigo"]


def ampliar(pedido, regua="", freio="", objeto="", lingua="pt", tipos=None):
    if lingua not in MOLDES:
        raise ValueError(f"língua {lingua!r}: use pt, en ou es")
    m = MOLDES[lingua]
    pedido = pedido.strip()
    pedido = pedido[:1].upper() + pedido[1:]
    if pedido and pedido[-1] not in ".!?":
        pedido += "."
    campos = {
        "pedido": pedido,
        "regua_txt": m["regua"].format(regua=regua.strip().rstrip(".")) if regua.strip() else "",
        "freio_txt": m["freio"].format(freio=freio.strip().rstrip(".")) if freio.strip() else "",
        "objeto": objeto.strip() or m["objeto"],
    }
    saida = []
    for t in tipos or TIPOS:
        nome, molde = m[t]
        texto = " ".join(molde.format(**campos).split())
        saida.append({"tipo": t, "nome": nome, "pedido": texto})
    return saida
