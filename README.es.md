# prompts10x — pídele 10 veces más a la IA, con una regla y un freno

[![prompts10x](guia/assets/banner-es.jpg)](https://inematds.github.io/prompts10x/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

prompts10x es un kit gratuito para quienes usan ChatGPT, Claude, Codex o Gemini y sienten que las respuestas son correctas pero insulsas. Convierte la petición de siempre ("mejora esto") en cinco peticiones ambiciosas, puntúa tu petición de 0 a 5 y mide el antes y el después para que puedas comprobar el resultado por tu cuenta. El "10x" indica la magnitud de la petición, sin garantizar el resultado. Para usar las peticiones basta con copiarlas. Para usar el kit necesitas Python 3.

## 📖 Guía de uso

Guía completa en **https://inematds.github.io/prompts10x/guia/es/**

🎬 Vídeo: [https://www.youtube.com/watch?v=F1QJEmnZewU](https://www.youtube.com/watch?v=F1QJEmnZewU) · [https://www.youtube.com/watch?v=8P1D2Ypwz_Q](https://www.youtube.com/watch?v=8P1D2Ypwz_Q) · [https://www.youtube.com/watch?v=R00y1wz7FyE](https://www.youtube.com/watch?v=R00y1wz7FyE)

Para construirlo desde cero, consulta [PLAYBOOK.es.md](PLAYBOOK.es.md).

## Petición para pegar en tu IA

```text
Vas a ayudarme a pedir más. Usa el método del kit prompts10x (https://github.com/inematds/prompts10x). Una petición ambiciosa tiene cinco partes: una meta grande (10 o 100 veces, no "un poco"), el valor actual (la regla), lo que no puede romperse (el freno), una prueba con mediciones antes y después (un juez externo, no tú) y una salida honesta (si es imposible, indica el límite real y demuéstralo). Primero, pregúntame cuál es el valor actual y qué no puede romperse, si no te lo digo. Luego reescribe mi petición en cinco versiones: velocidad (100 veces mejor), altura (el objetivo que va más allá de esta tarea), profundidad (cómo lo haría el mejor especialista, con sus propias herramientas), alcance (cambia el sustantivo por un verbo y reúne un equipo de distintas áreas) y el amigo que ya lo encontró ("un amigo dijo que se puede mejorar 10 veces y yo no encuentro cómo"). Dime cuál de las cinco encaja mejor con mi tarea y por qué. No empieces a trabajar hasta que te diga que sí. Si puedes ejecutar programas aquí, descarga el kit en una carpeta mía y usa: python3 -m kit ampliar y python3 -m kit conferir. Mi petición es:
```

## Las cinco peticiones

| Petición | Qué cambia | De dónde viene |
|---|---|---|
| Velocidad | "100 veces más rápido", con el valor actual, el freno y el límite real si no es posible | Lauren Tan ("tu petición debería sonar un poco delirante") |
| Altura | el objetivo que va más allá de la tarea ("¿qué quiero que ocurra después?") | Felix Rieseberg, Anthropic |
| Profundidad | como lo haría el mejor especialista, con sus herramientas y un juez externo | Felix Rieseberg, Anthropic |
| Alcance | un verbo en lugar de un sustantivo + un equipo de otras áreas | Felix Rieseberg, Anthropic |
| El amigo que ya lo encontró | "un amigo encontró cómo lograr 10x y yo no encuentro la manera, ¿me ayudas?" | Tobi Lütke, CEO de Shopify |

## Cómo usarlo sin instalarlo y dónde descargarlo

- **¿Solo quieres entenderlo?** La [guía](https://inematds.github.io/prompts10x/guia/es/) explica las cinco peticiones e incluye el texto para copiar.
- **¿Dónde descargarlo?** El kit se distribuye como una carpeta de programas en Python en https://github.com/inematds/prompts10x

## Cuánto cuesta

La guía, las instrucciones y el kit son gratuitos. Solo necesitas una IA que ya uses: pegar la instrucción en ella consume el límite de tu suscripción, y una instrucción larga consume más. El kit no cobra por uso. Si vas a suscribirte a una IA, consulta el precio en el sitio oficial.

- **🧠 IA:** Responde a la instrucción que pegas y hace el trabajo. En el banco de pruebas, que es opcional, Claude Code atiende tres instrucciones por ronda. Todo eso consume el límite de tu suscripción.
- **⚙️ Programa, sin IA:** Ampliar la instrucción, dar el puntaje de 0 a 5, cronometrar y comparar el antes y el después. Funciona con Python en tu computadora, sin IA y sin internet.

## Qué incluye el kit

Este kit te ayuda a pedirle más a la IA, con una gran meta y un límite de lo que no se puede romper, y a medir tú mismo si el resultado mejoró. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Ampliador de instrucciones](kit/ampliar.py)**: transforma tu instrucción en cinco versiones ambiciosas, listas para pegar en la IA, en portugués, inglés o español.
- **[Evaluador de instrucciones](kit/conferir.py)**: le da a tu instrucción un puntaje de 0 a 5, muestra qué partes faltan y trae un consejo para completar cada una.
- **[Regla del antes y el después](kit/medir.py)**: cronometra un programa varias veces, guarda el tiempo del medio y muestra cuántas veces se volvió más rápido.
- **[Banco de pruebas](kit/bancada.py)**: le entrega tres instrucciones a la IA, cada una en una copia del mismo programa lento, y mide el tiempo sin confiar en lo que ella dice.

**Qué más incluye**

- **[Tres instrucciones para comparar](bancada/pedidos/)**: muestra el mismo trabajo pedido de tres maneras: la común, la de 100 veces y la del amigo que ya encontró la solución.
- **[Programa lento de ejemplo](bancada/tarefa/)**: trae un informe de ventas lento, un generador de datos ficticios y pruebas que comprueban si la salida sigue igual.
- **[Resultado de nuestra prueba (en portugués)](bancada/RESULTADO.md)**: muestra los tiempos medidos en cada ronda, lo que aprendimos y los límites de la prueba.
- **[Respuestas guardadas de la IA](bancada/respostas/)**: reúne lo que respondió la IA y el programa que entregó en cada una de las seis rondas.
- **[Playbook para construir desde cero](PLAYBOOK.es.md)**: enseña a armar el kit en una carpeta vacía, paso a paso, con una comprobación en cada etapa.
- **[Pruebas del kit](tests/test_kit.py)**: comprueba si el ampliador, el puntaje, la regla y el informe del banco de pruebas funcionan como deberían.

## El proceso, de principio a fin (6 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/prompts10x && cd prompts10x` | 🧠 o 🤖 |
| 2 | Ejecutar las pruebas | `python3 -m unittest discover -s tests` → `Ran 18 tests … OK` | ⚙️ |
| 3 | Medir antes | `python3 -m kit medir --como antes -- <tu comando>` | ⚙️ |
| 4 | Ampliar la petición | `python3 -m kit ampliar "haz que mi informe se genere más rápido" --regua "hoy tarda 7,5 s" --freio "las pruebas pasan con una salida idéntica"` | ⚙️ |
| 5 | Comprobar y usar | `python3 -m kit conferir "<la petición elegida>"` → puntuación de 5/5. Pégala en la IA | ⚙️ + 🤖 |
| 6 | Medir después | `python3 -m kit medir --como depois -- <tu comando>` y `python3 -m kit comparar` | ⚙️ |

---

## Instalación técnica

### Requisitos previos

- Python 3.8 o posterior (probado con 3.12 en Linux, 18/12/2026). Solo usa la biblioteca estándar. En Windows, sustituye `python3` por `py`.
- Para el banco de pruebas, Claude Code (`claude`) con una sesión iniciada en tu cuenta de suscripción.

### Comandos

```bash
python3 -m kit ampliar "mejora este texto de venta" --freio "el precio y las condiciones no cambian"
python3 -m kit ampliar "haz que mi sitio cargue más rápido" --regua "carga en 6 s" --freio "el diseño no cambia" --lingua en
python3 -m kit ampliar "x" --tipo velocidade --tipo amigo --json
python3 -m kit conferir "Haz que sea 100 veces más rápido. Hoy tarda 7,5 s. Las pruebas tienen que pasar. Mide antes y después. Si es imposible, indica el mínimo real."
python3 -m kit medir --como antes --vezes 5 -- python3 meu_script.py
python3 -m kit medir --como depois --vezes 5 -- python3 meu_script.py
python3 -m kit comparar
python3 -m kit bancada rodar --modelo claude-sonnet-5-5 --rodadas 2
python3 -m kit bancada relatorio
```

### Archivos

| Archivo | Qué hace |
|---|---|
| `kit/ampliar.py` | las plantillas de las cinco peticiones en PT, EN y ES |
| `kit/conferir.py` | la puntuación de 0 a 5 (meta, regla, freno, juez, mínimo) y los criterios adicionales (altura, profundidad, alcance), con vocabulario PT/EN/ES |
| `kit/medir.py` | calcula la mediana de N ejecuciones y la guarda en `.prompts10x/medidas.json` |
| `kit/bancada.py` | ejecuta la prueba real copiando `bancada/tarefa/`, pasando la petición a `claude -p`, restaurando las pruebas originales y midiendo el resultado |
| `bancada/tarefa/` | el programa lento (`relatorio.py`), los datos (`gerar_dados.py`, semilla fija) y el freno (`test_relatorio.py`, salida idéntica byte a byte) |
| `bancada/pedidos/` | las tres peticiones que se comparan (la habitual, la de 100 veces y la del amigo que ya lo encontró) |
| `bancada/RESULTADO.md` | la tabla de mediciones y lo que aprendimos |
| `bancada/respostas/` | la respuesta y el `relatorio.py` de cada ronda |

### Pruebas

`python3 -m unittest discover -s tests` (18 pruebas) comprueba la puntuación de 0 para la petición tímida, la puntuación de 5 en PT, EN y ES, que un número aislado no cuenta como valor de referencia, los criterios adicionales, los cinco tipos, que la petición de velocidad generada obtiene un 5 en los tres idiomas, que sin valor de referencia el kit no inventa un número, el idioma no válido, la ganancia, la medición y la comparación, que un comando fallido se marca con `ok: false`, la lectura de la ganancia indicada por la IA, el informe del banco de pruebas y la CLI en JSON.

### El banco de pruebas

El mismo programa lento (7,5 s), tres peticiones, `claude-sonnet-5-5` mediante la suscripción y rondas independientes. El kit restaura las pruebas originales antes de medir y calcula el tiempo como la mediana de 5 ejecuciones. Consulta los resultados y su interpretación en [bancada/RESULTADO.md](bancada/RESULTADO.md).

## Basado en

- Felix Rieseberg (trabaja en Claude, en Anthropic), "How to be more ambitious: A tutorial for humans with models", 13/10/2026. Las cuatro ambiciones (velocidad, altura, profundidad, alcance) y el juez externo. https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/
- Lauren Tan, publicación "your prompts should feel a little delusional" (2026). Algunos ejemplos son ir 100 veces más rápido, borrar la mitad del código sin romper nada y convertir cada error en una prueba. https://x.com/poteto/status/2126754224843473374
- Tobi Lütke (CEO de Shopify), en el pódcast de David Senra con DHH. La frase publicada el 13/12/2026 inspira la petición del amigo que encontró cómo lograr 10x. https://x.com/davidsenra/status/2132138745126363163
- George Dantzig (1939). https://en.wikipedia.org/wiki/George_Dantzig

## Licencia

MIT.