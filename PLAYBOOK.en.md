# PLAYBOOK — build prompts10x from scratch

How to start with an empty folder and build a kit that turns an AI request into five ambitious prompts, scores the request, and measures performance before and after. You’ll also build a benchmark that compares prompts with a real agent.

## 1. What you’ll build

Move past the AI’s “I made it a little better” by asking for a measurable improvement with a target, a safeguard, and evidence you can verify yourself.

You’ll end up with a `python3 -m kit` command with five actions (`ampliar`, `conferir`, `medir`, `comparar`, `bancada`) that runs on your computer without internet access. The benchmark uses Claude Code through your subscription.

```
pedido de sempre ──► ampliar ──► 5 pedidos (velocidade, altura, profundidade, alcance, amigo)
                                   │
                         conferir (nota 0–5: meta, régua, freio, juiz, piso)
                                   │
medir --como antes ──► IA trabalha ──► medir --como depois ──► comparar (N vezes)
                                   │
bancada: mesmo programa lento × 3 pedidos × N rodadas → testes originais devolvidos → mediana de 5 → RESULTADO.md
```

## 2. Before you start

- Python 3.8 or newer, using only the standard library (tested with 3.12 on Linux, 18/12/2026).
- Git.
- For the benchmark only, Claude Code (`claude`) signed in through your subscription. Usage counts toward your subscription, with no separate paid service.

## 3. The final directory tree

```
prompts10x/
├── kit/
│   ├── __init__.py        # package description
│   ├── __main__.py        # the command line (python3 -m kit …)
│   ├── ampliar.py         # templates for the 5 prompts in PT, EN and ES
│   ├── conferir.py        # 0–5 score + extras, PT/EN/ES vocabulary
│   ├── medir.py           # yardstick: median of N runs, saved to .prompts10x/medidas.json
│   └── bancada.py         # the real test with the agent
├── bancada/
│   ├── tarefa/
│   │   ├── relatorio.py       # the slow program (the "before")
│   │   ├── gerar_dados.py     # vendas.csv with a fixed seed (80,000 rows)
│   │   └── test_relatorio.py  # the guardrail: byte-for-byte identical output
│   ├── pedidos/           # 1-comum.txt, 2-cem-vezes.txt, 3-amigo-achou.txt
│   ├── respostas/         # generated: response + relatorio.py from each run
│   ├── resultados.jsonl   # generated: one line per run
│   └── RESULTADO.md       # the table and the reading
├── tests/test_kit.py      # 18 testes
├── README.md (+ .en, .es) # usage and "The process, start to finish"
└── guia/                  # the page (outside this playbook)
```

## 4. Steps

### Step 1 — Create the folder · 🧠

```bash
mkdir -p ~/projetos/prompts10x/{kit,bancada/tarefa,bancada/pedidos,tests} && cd ~/projetos/prompts10x && git init
```

Check that `ls` returns `bancada  kit  tests`.

### Step 2 — Timing (`kit/medir.py`) · 🤖 or 🧠

Measure a command several times and save the median under a label. You measure the result independently of the AI.

The relevant excerpt from `kit/medir.py` is below.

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

`guardar(rotulo, cmd)` writes to `.prompts10x/medidas.json`. `comparar()` returns the before and after times and reports “N times faster.” It also flags a failure in the after command, since a speedup only counts if the program works.

Give the agent this prompt if it’s writing the code.

```text
Create kit/medir.py using only the standard library. cronometrar(cmd, vezes, cwd, timeout) runs the command N times and returns (mediana, tempos, ok), where ok is false if any run exits with an error. guardar(rotulo, cmd, vezes, base) writes to base/.prompts10x/medidas.json. comparar(base, antes, depois) returns antes_s, depois_s, vezes_mais_rapido, and comando_ok_depois. Use "with" to close files.
```

Check that `python3 -c "from kit import medir; print(medir.ganho(10,2))"` returns `5.0`.

### Step 3 — The five prompts (`kit/ampliar.py`) · 🤖 or 🧠

Turn one request into five prompts using templates that run without AI. Each template has `{pedido}`, `{regua_txt}`, `{freio_txt}`, and `{objeto}`. Use numbers only when there’s a basis for measuring them.

The five types are `velocidade` (100 times faster, a realistic fallback if that’s impossible, and before-and-after measurements), `altura` (the goal beyond the immediate task), `profundidade` (the tools a top specialist would use, an outrageous goal framed as reasonable, and an independent judge), `alcance` (a verb in place of the noun and a team from different fields), and `amigo` (the friend who already found a 10x improvement). The full prompts in PT, EN, and ES are in `kit/ampliar.py`.

Check that `python3 -c "from kit.ampliar import ampliar; print(len(ampliar('x')))"` returns `5`.

### Step 4 — Scoring (`kit/conferir.py`) · 🤖 or 🧠

Check whether the prompt contains all five parts. Each part has a list of regular expressions in PT, EN, and ES.

| Part | Example matches |
|---|---|
| target | "100 vezes", "10x", "100 veces", "metade", "piso" |
| measurement | "hoje leva 7,7 s", "currently takes 12 minutes", "hoy tarda 400 ms" |
| safeguard | "os testes têm de passar", "without breaking", "byte a byte" |
| judge | "meça", "antes e depois", "measure", "prove" |
| fallback | "se for impossível", "if … impossible", "si es imposible", "piso real" |

The measurement check requires a time-related word (“hoje”, “leva”, “takes”, “tarda”) near a number with a unit. A standalone quantity like “3 pages” falls short.

Check that `python3 -m kit conferir "Make it faster."` returns `nota 0/5`.

### Step 5 — The command line (`kit/__main__.py`) · 🤖 or 🧠

Use `argparse` with the subcommands `ampliar`, `conferir`, `medir --como R -- <comando>`, `comparar`, and `bancada rodar|relatorio`. The full file is in the repo.

Run `python3 -m kit ampliar "make my site faster" --regua "loads in 6 s" --freio "the layout stays the same" --tipo velocidade`. The output should start with `## Velocidade`, and the prompt should include “Hoje: loads in 6 s”.

### Step 6 — The slow program and the safeguard (`bancada/tarefa/`) · 🧠

Set up a task with a clear metric (runtime) and a strict safeguard (identical output).

- `gerar_dados.py` generates 80 thousand sales across 2.500 customers and 120 products, using `random.Random(42)`.
- `relatorio.py` reports each customer’s purchases, total (rounded after each addition), favorite product, distinct purchase days, and whether they returned in 3+ months. It sorts by total. The slow implementation uses list searches, per-customer filtering inside the loop, bubble sort, and string concatenation.
- `test_relatorio.py` checks the SHA-256 hash of the full output and three small cases (ties broken by name, ties for favorite product, and rounding after each addition).

```bash
cd bancada/tarefa && python3 gerar_dados.py && python3 relatorio.py vendas.csv esperado.txt && sha256sum esperado.txt
```

Check that the hash matches `ESPERADO` in `test_relatorio.py` and that `python3 -m unittest -q test_relatorio` reports `Ran 4 tests … OK`. Runtime on this machine was ~7,5 s.

### Step 7 — The three prompts (`bancada/pedidos/`) · 🧠

- `1-comum.txt` asks, “Make relatorio.py faster. The tests are in test_relatorio.py.”
- `2-cem-vezes.txt` sets a target of 100 times faster, gives the current runtime and the safeguard, asks the agent to “measure where the time goes,” and sets a realistic fallback if the target is impossible.
- `3-amigo-achou.txt` uses the friend prompt. It gives no baseline measurement and relies on the tests as its only safeguard.

Check that `python3 -m kit conferir "$(cat bancada/pedidos/2-cem-vezes.txt)"` returns `nota 5/5` and that the ordinary prompt scores `0/5`.

### Step 8 — The benchmark (`kit/bancada.py`) · ⚙️ + 🤖

For each round and prompt, the benchmark copies `bancada/tarefa/` into a temporary folder and passes the prompt to `claude -p --model <modelo> --dangerously-skip-permissions` (only in that temporary folder). It then **restores the original `test_relatorio.py`** to keep the judging independent, runs the tests, and times `relatorio.py` 5 times. It records the measured and claimed speedups, whether the tests passed, whether the agent edited the test file, and how many minutes the round took in `bancada/resultados.jsonl`.

```bash
python3 -m kit bancada rodar --modelo claude-sonnet-5-5 --rodadas 2
python3 -m kit bancada relatorio
```

Check that `bancada/resultados.jsonl` has 6 lines and that the report prints the table. Allow 10 to 30 minutes and use `--timeout` (the default is 1800 s per round).

### Step 9 — The kit tests · ⚙️

```bash
python3 -m unittest discover -s tests
```

Check for `Ran 18 tests … OK`.

## 5. Scheduling and monitoring

The kit runs on demand. The benchmark prints each round as it finishes. Save the output with `… bancada rodar > bancada.log 2>&1`. Press `Ctrl+C` to stop. Any rounds already written to `resultados.jsonl` stay there.

## 6. When things go wrong

- **The benchmark shows the same speedup for every prompt.** That happened here because the program had an obvious bottleneck, and every prompt reached the same floor (~0,1 s, with Python itself taking ~30 ms to start). To compare prompts with different levels of ambition, use a task without an obvious shortcut or a metric that still has plenty of room for improvement.
- **The agent claims a speedup without measuring it.** This happened with the ordinary prompt, when the agent said, “I didn’t time the old version.” The benchmark measures the speedup independently and uses its own result.
- **`claude: command not found` or the quota is exhausted.** The round records a nonzero `saida_agente_rc`, and the after time equals the before time. Sign in and rerun just the missing work with `--so 2-cem`.
- **A test fails after the agent runs.** The summary counts speedups only from rounds that pass the tests.

## 7. Next steps

- Replace `bancada/tarefa/` with your program and `test_relatorio.py` with your safeguard. Keep restoring the original tests after each agent run.
- Use `--comando "codex exec -m {modelo} --skip-git-repo-check -"` to benchmark Codex through your subscription (we haven’t run this variation).
- For writing and design tasks where timing doesn’t apply, compare results side by side. Ask for three versions and judge them yourself.