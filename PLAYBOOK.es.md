# PLAYBOOK — construir prompts10x desde cero

Cómo montar, en una carpeta vacía, el kit que amplía las peticiones para la IA (cinco peticiones ambiciosas), puntúa cada petición y mide el antes y el después, junto con el banco de pruebas que compara peticiones con un agente real.

## 1. Lo que vas a construir

Dejarás de conformarte con el «lo mejoré un poco» de la IA. Podrás pedir mejoras ambiciosas, con una cifra, un límite y una prueba que tú mismo puedas comprobar.

El resultado final es un comando `python3 -m kit` con cinco acciones (`ampliar`, `conferir`, `medir`, `comparar`, `bancada`), que se ejecuta en tu ordenador sin conexión a internet. El banco de pruebas usa el Claude Code de tu suscripción.

```
petición habitual ──► ampliar ──► 5 peticiones (velocidad, altura, profundidad, alcance, amigo)
                                   │
                         conferir (puntuación 0–5: meta, referencia, límite, verificación, mínimo)
                                   │
medir --como antes ──► La IA trabaja ──► medir --como depois ──► comparar (N veces)
                                   │
banco de pruebas: mismo programa lento × 3 peticiones × N rondas → se restauran las pruebas originales → mediana de 5 → RESULTADO.md
```

## 2. Antes de empezar

- Python 3.8 o posterior, solo con la biblioteca estándar (probado con 3.12 en Linux, 18/12/2026).
- Git.
- Solo para el banco de pruebas, Claude Code (`claude`) con la sesión iniciada en tu cuenta. El uso está incluido en tu suscripción y no requiere contratar ningún servicio adicional.

## 3. El árbol final

```
prompts10x/
├── kit/
│   ├── __init__.py        # descripción del paquete
│   ├── __main__.py        # la línea de comandos (python3 -m kit …)
│   ├── ampliar.py         # plantillas de las 5 peticiones en PT, EN y ES
│   ├── conferir.py        # puntuación 0–5 + extras, vocabulario PT/EN/ES
│   ├── medir.py           # referencia: mediana de N ejecuciones, guardada en .prompts10x/medidas.json
│   └── bancada.py         # la prueba real con el agente
├── bancada/
│   ├── tarefa/
│   │   ├── relatorio.py       # el programa lento (el «antes»)
│   │   ├── gerar_dados.py     # vendas.csv con semilla fija (80 mil líneas)
│   │   └── test_relatorio.py  # el límite: salida idéntica byte a byte
│   ├── pedidos/           # 1-comum.txt, 2-cem-vezes.txt, 3-amigo-achou.txt
│   ├── respostas/         # se genera: respuesta + relatorio.py de cada ronda
│   ├── resultados.jsonl   # se genera: una línea por ronda
│   └── RESULTADO.md       # la tabla y la interpretación
├── tests/test_kit.py      # 18 pruebas
├── README.md (+ .en, .es) # uso y «El proceso, de principio a fin»
└── guia/                  # la página (fuera de este playbook)
```

## 4. Pasos

### Paso 1 — Crear la carpeta · 🧠

```bash
mkdir -p ~/projetos/prompts10x/{kit,bancada/tarefa,bancada/pedidos,tests} && cd ~/projetos/prompts10x && git init
```

Para comprobarlo, ejecuta `ls` → `bancada  kit  tests`.

### Paso 2 — La medición de referencia (`kit/medir.py`) · 🤖 o 🧠

El objetivo es medir un comando varias veces y guardar la mediana con una etiqueta. Tú haces la medición y la IA queda fuera de la evaluación.

En el repositorio, el fragmento relevante de `kit/medir.py` es el siguiente.

```python
def cronometrar(cmd, vezes=3, cwd=None, timeout=900):
    tempos, ok = [], True
    for _ in range(vezes):
        t0 = time.perf_counter()
        r = subprocess.run(cmd, shell=isinstance(cmd, str), cwd=cwd, timeout=timeout,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tempos.append(time.perf_counter() - t0)
        ok = ok and r.returncode == 0
    return statistics.median(tempos), tempos, ok
```

`guardar(rotulo, cmd)` escribe en `.prompts10x/medidas.json`. `comparar()` devuelve el antes, el después y «N veces más rápido». Si el comando de la versión posterior falla, avisa y la mejora queda invalidada.

Si el agente se encarga de escribirlo, dale esta instrucción.

```text
Crea kit/medir.py solo con la biblioteca estándar: cronometrar(cmd, vezes, cwd, timeout) ejecuta el comando N veces y devuelve (mediana, tempos, ok), donde ok es falso si alguna ejecución terminó con un error; guardar(rotulo, cmd, vezes, base) escribe en base/.prompts10x/medidas.json; comparar(base, antes, depois) devuelve antes_s, depois_s, vezes_mais_rapido y comando_ok_depois. Cierra los archivos con "with".
```

Para comprobarlo, ejecuta `python3 -c "from kit import medir; print(medir.ganho(10,2))"` → `5.0`.

### Paso 3 — Las cinco peticiones (`kit/ampliar.py`) · 🤖 o 🧠

El objetivo es transformar una petición en cinco mediante plantillas, sin usar IA. Cada plantilla tiene `{pedido}`, `{regua_txt}`, `{freio_txt}` y `{objeto}`. Las cifras deben salir de una medición de referencia.

Los cinco tipos son `velocidade` (100 veces, mínimo realista si es imposible, medición antes y después), `altura` (el objetivo que va más allá de la tarea), `profundidade` (herramientas del mejor especialista, una meta disparatada planteada como razonable y un evaluador externo), `alcance` (un verbo en lugar de un sustantivo y un equipo de distintas áreas) y `amigo` (el amigo que ya encontró una mejora de 10x). Los textos completos, en PT, EN y ES, están en `kit/ampliar.py`.

Para comprobarlo, ejecuta `python3 -c "from kit.ampliar import ampliar; print(len(ampliar('x')))"` → `5`.

### Paso 4 — La puntuación (`kit/conferir.py`) · 🤖 o 🧠

El objetivo es comprobar si la petición contiene las cinco partes. Cada parte se detecta con una lista de expresiones regulares en PT, EN y ES.

| Parte | Ejemplo de coincidencia |
|---|---|
| meta | "100 vezes", "10x", "100 veces", "metade", "piso" |
| referencia | "hoje leva 7,7 s", "currently takes 12 minutes", "hoy tarda 400 ms" |
| límite | "os testes têm de passar", "without breaking", "byte a byte" |
| verificación | "meça", "antes e depois", "measure", "prove" |
| mínimo | "se for impossível", "if … impossible", "si es imposible", "piso real" |

Para que una cifra cuente como referencia, debe tener una unidad y aparecer cerca de una palabra relacionada con el tiempo («hoje», «leva», «takes», «tarda»). Una cifra aislada como «3 páginas» queda fuera.

Para comprobarlo, ejecuta `python3 -m kit conferir "Hazlo más rápido."` → `nota 0/5`.

### Paso 5 — La línea de comandos (`kit/__main__.py`) · 🤖 o 🧠

Usa `argparse` con los subcomandos `ampliar`, `conferir`, `medir --como R -- <comando>`, `comparar` y `bancada rodar|relatorio`. El archivo completo está en el repositorio.

Para comprobarlo, ejecuta `python3 -m kit ampliar "haz que mi sitio web sea más rápido" --regua "carga en 6 s" --freio "el diseño no cambia" --tipo velocidade` → empieza con `## Velocidade` y la petición contiene «Hoje: carga en 6 s».

### Paso 6 — El programa lento y el límite (`bancada/tarefa/`) · 🧠

El objetivo es tener una tarea con una métrica clara (el tiempo) y un límite estricto (una salida idéntica).

- `gerar_dados.py` genera 80 mil ventas, 2.500 clientes y 120 productos con `random.Random(42)`.
- `relatorio.py` calcula, para cada cliente, las compras, el total (redondeado en cada suma), el producto favorito, los días distintos y si volvió en 3+ meses. Ordena por el total. Se escribió sin optimizar el rendimiento y usa búsquedas en listas, filtrado por cliente dentro del bucle, ordenación por burbuja y concatenación de texto.
- `test_relatorio.py` comprueba el hash SHA-256 de la salida completa y tres casos pequeños (desempate por nombre, empate en el producto favorito y redondeo en cada suma).

```bash
cd bancada/tarefa && python3 gerar_dados.py && python3 relatorio.py vendas.csv esperado.txt && sha256sum esperado.txt
```

Comprueba que el hash coincide con `ESPERADO` en `test_relatorio.py` y que `python3 -m unittest -q test_relatorio` devuelve `Ran 4 tests … OK`. En este equipo tarda ~7,5 s.

### Paso 7 — Las tres peticiones (`bancada/pedidos/`) · 🧠

- `1-comum.txt` pide «Haz que relatorio.py sea más rápido. Las pruebas están en test_relatorio.py».
- `2-cem-vezes.txt` pide una mejora de 100 veces, incluye la cifra actual y el límite, y añade «mide en qué se va el tiempo» y un mínimo realista si el objetivo es imposible.
- `3-amigo-achou.txt` contiene la petición del amigo, sin medición de referencia y con las pruebas como único límite.

Para comprobarlo, ejecuta `python3 -m kit conferir "$(cat bancada/pedidos/2-cem-vezes.txt)"` → `nota 5/5`. La petición común obtiene `0/5`.

### Paso 8 — El banco de pruebas (`kit/bancada.py`) · ⚙️ + 🤖

En cada ronda y para cada petición, copia `bancada/tarefa/` a una carpeta temporal, pasa la petición a `claude -p --model <modelo> --dangerously-skip-permissions` (solo en esa carpeta temporal), **restaura el `test_relatorio.py` original** (la evaluación es externa), ejecuta las pruebas y mide `relatorio.py` 5 veces. Guarda en `bancada/resultados.jsonl` la mejora medida, la mejora que declaró el agente, si las pruebas pasan, si el agente modificó el archivo de prueba y los minutos transcurridos.

```bash
python3 -m kit bancada rodar --modelo claude-sonnet-5-5 --rodadas 2
python3 -m kit bancada relatorio
```

Comprueba que hay 6 líneas en `bancada/resultados.jsonl` y que se imprime la tabla. Calcula de 10 a 30 minutos y usa `--timeout` (1800 s por ronda de forma predeterminada).

### Paso 9 — Las pruebas del kit · ⚙️

```bash
python3 -m unittest discover -s tests
```

La comprobación devuelve `Ran 18 tests … OK`.

## 5. Programación y seguimiento

El kit se ejecuta cuando lo llamas. El banco de pruebas imprime el resultado de cada ronda en cuanto termina. Puedes guardar la salida con `… bancada rodar > bancada.log 2>&1`. Para detenerlo, pulsa `Ctrl+C`. Las rondas ya guardadas quedan en `resultados.jsonl`.

## 6. Si algo falla

- **El banco de pruebas muestra la misma mejora para todas las peticiones.** Aquí ocurrió porque el programa tenía un defecto evidente y todas las peticiones alcanzaron el mínimo (~0,1 s, el propio Python tarda ~30 ms en arrancar). Para comparar la ambición de las peticiones, usa una tarea sin un atajo evidente o una métrica con margen amplio de mejora.
- **El agente declara una mejora sin haberla medido.** También ocurrió con la petición común («no medí el tiempo de la versión anterior»). Por eso el banco de pruebas hace su propia medición y usa ese resultado.
- **`claude: command not found` o cuota agotada.** La ronda queda con `saida_agente_rc` distinto de 0 y el tiempo posterior es igual al anterior. Inicia sesión y vuelve a ejecutar solo lo que falta con `--so 2-cem`.
- **La prueba falla después de que intervenga el agente.** El resumen solo incluye las mejoras de las rondas que superan las pruebas.

## 7. Próximos pasos

- Sustituye `bancada/tarefa/` por tu programa y `test_relatorio.py` por las pruebas que imponen tu límite. Conserva la regla de restaurar las pruebas originales.
- Usa `--comando "codex exec -m {modelo} --skip-git-repo-check -"` para medir Codex con tu suscripción (esta variante quedó sin probar).
- Para texto y diseño (cuando no hay un tiempo que medir), sustituye la medición de referencia por una comparación lado a lado. Pide tres versiones y evalúalas tú mismo.