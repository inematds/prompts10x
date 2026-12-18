# PLAYBOOK — construir o prompts10x do zero

Como montar, numa pasta vazia, o kit que amplia pedidos para a IA (cinco pedidos ambiciosos), dá nota ao pedido e mede o antes e o depois, mais a bancada que compara pedidos com um agente de verdade.

## 1. O que você vai construir

Ganho: você para de aceitar o "melhorei um pouco" da IA e passa a pedir grande, com número, freio e prova que você mesmo confere.

Resultado final: um comando `python3 -m kit` com cinco ações (`ampliar`, `conferir`, `medir`, `comparar`, `bancada`), que roda no seu computador sem internet. A bancada usa o Claude Code da sua assinatura.

```
pedido de sempre ──► ampliar ──► 5 pedidos (velocidade, altura, profundidade, alcance, amigo)
                                   │
                         conferir (nota 0–5: meta, régua, freio, juiz, piso)
                                   │
medir --como antes ──► IA trabalha ──► medir --como depois ──► comparar (N vezes)
                                   │
bancada: mesmo programa lento × 3 pedidos × N rodadas → testes originais devolvidos → mediana de 5 → RESULTADO.md
```

## 2. Antes de começar

- Python 3.8 ou mais novo, só biblioteca padrão (testado com 3.12 em Linux, 18/12/2026).
- Git.
- Só para a bancada: Claude Code (`claude`) logado na sua assinatura. Custo: o uso da assinatura; nenhum serviço pago à parte.

## 3. A árvore final

```
prompts10x/
├── kit/
│   ├── __init__.py        # descrição do pacote
│   ├── __main__.py        # a linha de comando (python3 -m kit …)
│   ├── ampliar.py         # moldes dos 5 pedidos em PT, EN e ES
│   ├── conferir.py        # nota 0–5 + extras, vocabulário PT/EN/ES
│   ├── medir.py           # régua: mediana de N execuções, guardada em .prompts10x/medidas.json
│   └── bancada.py         # o teste real com o agente
├── bancada/
│   ├── tarefa/
│   │   ├── relatorio.py       # o programa lento (o "antes")
│   │   ├── gerar_dados.py     # vendas.csv com semente fixa (80 mil linhas)
│   │   └── test_relatorio.py  # o freio: saída idêntica byte a byte
│   ├── pedidos/           # 1-comum.txt, 2-cem-vezes.txt, 3-amigo-achou.txt
│   ├── respostas/         # gerada: resposta + relatorio.py de cada rodada
│   ├── resultados.jsonl   # gerada: uma linha por rodada
│   └── RESULTADO.md       # a tabela e a leitura
├── tests/test_kit.py      # 18 testes
├── README.md (+ .en, .es) # uso e "O processo, do início ao fim"
└── guia/                  # a página (fora deste playbook)
```

## 4. Passos

### Passo 1 — Criar a pasta · 🧠

```bash
mkdir -p ~/projetos/prompts10x/{kit,bancada/tarefa,bancada/pedidos,tests} && cd ~/projetos/prompts10x && git init
```

Conferência: `ls` → `bancada  kit  tests`.

### Passo 2 — A régua (`kit/medir.py`) · 🤖 ou 🧠

Objetivo: medir um comando várias vezes e guardar a mediana com um rótulo. Você mede; a IA não se julga.

Arquivo no repo: `kit/medir.py`. O trecho que importa:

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

`guardar(rotulo, cmd)` grava em `.prompts10x/medidas.json`; `comparar()` devolve antes, depois e "N vezes mais rápido", e avisa se o comando de depois falhou (ganho de programa quebrado não vale).

Prompt para o agente, se for ele que escreve:

```text
Crie kit/medir.py só com a biblioteca padrão: cronometrar(cmd, vezes, cwd, timeout) roda o comando N vezes e devolve (mediana, tempos, ok), onde ok é falso se alguma execução saiu com erro; guardar(rotulo, cmd, vezes, base) grava em base/.prompts10x/medidas.json; comparar(base, antes, depois) devolve antes_s, depois_s, vezes_mais_rapido e comando_ok_depois. Feche os arquivos com "with".
```

Conferência: `python3 -c "from kit import medir; print(medir.ganho(10,2))"` → `5.0`.

### Passo 3 — Os cinco pedidos (`kit/ampliar.py`) · 🤖 ou 🧠

Objetivo: transformar um pedido em cinco, sem IA, por moldes. Cada molde tem `{pedido}`, `{regua_txt}`, `{freio_txt}` e `{objeto}`. Sem régua, nada de número inventado.

Os cinco tipos: `velocidade` (100 vezes, piso real se impossível, medição antes e depois), `altura` (o objetivo além da tarefa), `profundidade` (ferramentas do melhor especialista, meta absurda dita razoável, juiz de fora), `alcance` (verbo no lugar do substantivo, equipe de áreas diferentes), `amigo` (o amigo que já achou 10x). Os textos completos, em PT, EN e ES, estão em `kit/ampliar.py`.

Conferência: `python3 -c "from kit.ampliar import ampliar; print(len(ampliar('x')))"` → `5`.

### Passo 4 — A nota (`kit/conferir.py`) · 🤖 ou 🧠

Objetivo: dizer se o pedido tem as cinco partes. Cada parte é uma lista de expressões regulares em PT, EN e ES:

| Parte | Exemplo que casa |
|---|---|
| meta | "100 vezes", "10x", "100 veces", "metade", "piso" |
| régua | "hoje leva 7,7 s", "currently takes 12 minutes", "hoy tarda 400 ms" |
| freio | "os testes têm de passar", "without breaking", "byte a byte" |
| juiz | "meça", "antes e depois", "measure", "prove" |
| piso | "se for impossível", "if … impossible", "si es imposible", "piso real" |

Número solto ("3 páginas") não é régua: a régua pede palavra de tempo ("hoje", "leva", "takes", "tarda") perto de número com unidade.

Conferência: `python3 -m kit conferir "Deixe mais rápido."` → `nota 0/5`.

### Passo 5 — A linha de comando (`kit/__main__.py`) · 🤖 ou 🧠

`argparse` com os subcomandos `ampliar`, `conferir`, `medir --como R -- <comando>`, `comparar` e `bancada rodar|relatorio`. Arquivo completo no repo.

Conferência: `python3 -m kit ampliar "deixe meu site mais rápido" --regua "carrega em 6 s" --freio "o layout não muda" --tipo velocidade` → começa com `## Velocidade` e o pedido tem "Hoje: carrega em 6 s".

### Passo 6 — O programa lento e o freio (`bancada/tarefa/`) · 🧠

Objetivo: uma tarefa com número claro (tempo) e freio forte (saída idêntica).

- `gerar_dados.py`: 80 mil vendas, 2.500 clientes, 120 produtos, `random.Random(42)`.
- `relatorio.py`: por cliente, compras, total (arredonda a cada soma), produto favorito, dias distintos e se voltou em 3+ meses; ordena por total. Escrito sem pensar em velocidade: busca em lista, filtro por cliente dentro do laço, ordenação bolha, concatenação de texto.
- `test_relatorio.py`: hash SHA-256 da saída completa + três casos pequenos (empate pelo nome, empate do favorito, arredondamento a cada soma).

```bash
cd bancada/tarefa && python3 gerar_dados.py && python3 relatorio.py vendas.csv esperado.txt && sha256sum esperado.txt
```

Conferência: o hash bate com `ESPERADO` em `test_relatorio.py` e `python3 -m unittest -q test_relatorio` → `Ran 4 tests … OK`. O tempo: ~7,5 s nesta máquina.

### Passo 7 — Os três pedidos (`bancada/pedidos/`) · 🧠

- `1-comum.txt`: "Deixe o relatorio.py mais rápido. Os testes estão em test_relatorio.py."
- `2-cem-vezes.txt`: 100 vezes, o número de hoje, o freio, "meça onde o tempo vai", o piso real se impossível.
- `3-amigo-achou.txt`: o pedido do amigo, sem régua nem freio além dos testes.

Conferência: `python3 -m kit conferir "$(cat bancada/pedidos/2-cem-vezes.txt)"` → `nota 5/5`; o comum → `0/5`.

### Passo 8 — A bancada (`kit/bancada.py`) · ⚙️ + 🤖

Para cada rodada e cada pedido: copia `bancada/tarefa/` para uma pasta temporária, entrega o pedido a `claude -p --model <modelo> --dangerously-skip-permissions` (só naquela pasta temporária), **devolve o `test_relatorio.py` original** (o juiz é de fora), roda os testes e mede o `relatorio.py` 5 vezes. Grava em `bancada/resultados.jsonl` o ganho medido, o ganho que o agente disse, se os testes passam, se ele mexeu no teste e os minutos.

```bash
python3 -m kit bancada rodar --modelo claude-sonnet-5-5 --rodadas 2
python3 -m kit bancada relatorio
```

Conferência: 6 linhas em `bancada/resultados.jsonl` e a tabela impressa. Leve 10 a 30 minutos; use o `--timeout` (padrão 1800 s por rodada).

### Passo 9 — Os testes do kit · ⚙️

```bash
python3 -m unittest discover -s tests
```

Conferência: `Ran 18 tests … OK`.

## 5. Agendamento e monitoramento

Não há agendamento: o kit roda quando você chama. A bancada imprime cada rodada na hora; guarde a saída (`… bancada rodar > bancada.log 2>&1`). Para parar, `Ctrl+C`: as rodadas já gravadas ficam no `resultados.jsonl`.

## 6. Quando der errado

- **A bancada mostra o mesmo ganho para todo pedido.** Aconteceu aqui: o programa tinha um defeito óbvio e todo pedido chegou ao piso (~0,1 s, o próprio Python leva ~30 ms para abrir). Para comparar ambição, use uma tarefa sem atalho óbvio ou um número que ainda tem muito espaço.
- **O agente diz o ganho sem ter medido.** Também aconteceu (pedido comum: "não medi o tempo da versão antiga"). Por isso a bancada mede sozinha e ignora o que ele disse.
- **`claude: command not found` ou sem cota.** A rodada fica com `saida_agente_rc` diferente de 0 e o tempo de depois igual ao de antes. Faça login e rode de novo só o que falta com `--so 2-cem`.
- **O teste falha depois do agente.** O ganho não conta (o resumo só soma rodadas com testes passando).

## 7. Próximos passos

- Troque `bancada/tarefa/` pelo seu programa e o `test_relatorio.py` pelo seu freio; mantenha a regra de devolver os testes originais.
- Use `--comando "codex exec -m {modelo} --skip-git-repo-check -"` para medir o Codex pela assinatura (não rodamos esta variação).
- Para texto e design (sem tempo para medir), troque a régua por comparação lado a lado: peça três versões e julgue você.
