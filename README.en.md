# prompts10x — ask AI for 10 times more, with a yardstick and a guardrail

[![prompts10x](guia/assets/banner-en.jpg)](https://inematds.github.io/prompts10x/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

prompts10x is a free kit for anyone who uses ChatGPT, Claude, Codex, or Gemini and finds the answers competent but bland. It turns your usual request ("improve this") into five ambitious prompts, scores your prompt from 0 to 5, and measures the before and after so you can verify the outcome yourself. The "10x" describes the scale of the ask. The outcome depends on what the measurements show. You can copy the prompts as they are. To run the kit, you need Python 3.

## 📖 User guide

Read the full guide at **https://inematds.github.io/prompts10x/guia/en/**

🎬 Vídeo: [https://www.youtube.com/watch?v=F1QJEmnZewU](https://www.youtube.com/watch?v=F1QJEmnZewU) · [https://www.youtube.com/watch?v=8P1D2Ypwz_Q](https://www.youtube.com/watch?v=8P1D2Ypwz_Q) · [https://www.youtube.com/watch?v=R00y1wz7FyE](https://www.youtube.com/watch?v=R00y1wz7FyE)

To build it from scratch, see [PLAYBOOK.en.md](PLAYBOOK.en.md).

## Prompt to paste into your AI

```text
Help me ask for more. Use the method from the prompts10x kit (https://github.com/inematds/prompts10x). An ambitious prompt has five parts: a big goal (10 or 100 times, not "a little"), today's number (the yardstick), what must not break (the guardrail), evidence from before-and-after measurements (an independent judge, not you), and an honest fallback (if it's impossible, state the real limit and prove it). First, ask me for today's number and what must not break if I haven't told you. Then rewrite my request in five versions: speed (100 times better), height (the goal beyond this task), depth (how the best expert would do it, using their tools), reach (replace the noun with the verb and assemble a team from different fields), and the friend who already found a way ("a friend said it could be 10 times better, and I can't see how"). Tell me which of the five best fits my task and why. Wait for my go-ahead before starting the work. If you can run programs here, download the kit into one of my folders and use: python3 -m kit ampliar and python3 -m kit conferir. My request is:
```

## The five prompts

| Prompt | What changes | Where it comes from |
|---|---|---|
| Speed | "100 times faster," with today's number, the guardrail, and the real limit if the target is out of reach | Lauren Tan ("your prompts should feel a little delusional") |
| Height | The goal beyond the task ("what do I want to happen next?") | Felix Rieseberg, Anthropic |
| Depth | Work like the best expert, use their tools, and bring in an independent judge | Felix Rieseberg, Anthropic |
| Reach | Replace the noun with a verb and bring in a team from other fields | Felix Rieseberg, Anthropic |
| The friend who already found a way | "A friend found a 10x improvement and I can't find it. Can you help?" | Tobi Lütke, CEO of Shopify |

## How to use it without installing and where to download it

- **Just want to see how it works?** The [guide](https://inematds.github.io/prompts10x/guia/en/) explains the five prompts and gives you text to copy.
- **Where can I download it?** Get the kit's folder of Python programs at https://github.com/inematds/prompts10x. You can run it without an installer.

## How much it costs

The guide, the prompts, and the kit are free. All you need is an AI you already use: pasting a prompt into it uses your subscription allowance, and a big prompt uses more. The kit doesn’t charge for use. If you’re going to subscribe to an AI, check the price on its official site.

- **🧠 AI:** It responds to the prompt you paste and does the work. In the benchmark, which is optional, Claude Code handles three prompts per round. All of this uses your subscription allowance.
- **⚙️ Software, no AI:** Expanding the prompt, scoring it from 0 to 5, timing, and comparing before and after. It runs in Python on your computer, with no AI and no internet.

## What’s in the kit

This kit helps you ask the AI for more, with a big goal and a guardrail for what must not break, and measure for yourself whether the result improved. Here’s what you get:

**The main tools**

- **[Prompt expander](kit/ampliar.py)**: turns your prompt into five ambitious versions, ready to paste into the AI, in Portuguese, English, or Spanish.
- **[Prompt checker](kit/conferir.py)**: scores your prompt from 0 to 5, shows which parts are missing, and gives a tip for filling in each one.
- **[Before-and-after yardstick](kit/medir.py)**: times a program several times, keeps the middle time, and shows how many times faster it got.
- **[Test bench](kit/bancada.py)**: gives three prompts to the AI, each on a copy of the same slow program, and measures the time without trusting what the AI says.

**What else is included**

- **[Three prompts to compare](bancada/pedidos/)**: shows the same task asked three ways: the usual one, the 100 times one, and the friend who's already found it.
- **[Slow sample program](bancada/tarefa/)**: includes a slow sales report, a generator of fictional data, and tests that check whether the output stays the same.
- **[Results from our test (in Portuguese)](bancada/RESULTADO.md)**: shows the times measured in each round, what we learned, and the limits of the test.
- **[Saved AI responses](bancada/respostas/)**: gathers what the AI answered and the program it delivered in each of the six rounds.
- **[Playbook for building from scratch](PLAYBOOK.en.md)**: teaches you to build the kit in an empty folder, step by step, with a check at each stage.
- **[Kit tests](tests/test_kit.py)**: checks whether the expander, the score, the yardstick, and the test bench report work as they should.

## The process from start to finish (6 steps)

🧠 = you · ⚙️ = kit script (runs without AI or internet access) · 🤖 = AI working for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/prompts10x && cd prompts10x` | 🧠 or 🤖 |
| 2 | Run the tests | `python3 -m unittest discover -s tests` → `Ran 18 tests … OK` | ⚙️ |
| 3 | Measure the baseline | `python3 -m kit medir --como antes -- <your command>` | ⚙️ |
| 4 | Expand the prompt | `python3 -m kit ampliar "make my report run faster" --regua "it currently takes 7,5 s" --freio "the tests pass with identical output"` | ⚙️ |
| 5 | Check and use the prompt | `python3 -m kit conferir "<the chosen prompt>"` → once it scores 5/5, paste it into your AI | ⚙️ + 🤖 |
| 6 | Measure the result | `python3 -m kit medir --como depois -- <your command>` and `python3 -m kit comparar` | ⚙️ |

---

## Technical setup

### Prerequisites

- Python 3.8 or newer (tested with 3.12 on Linux, 18/12/2026). The kit uses only the standard library. On Windows, replace `python3` with `py`.
- To run the benchmark, sign in to Claude Code (`claude`) with your subscription.

### Commands

```bash
python3 -m kit ampliar "improve this sales copy" --freio "the price and terms must stay the same"
python3 -m kit ampliar "make my site faster" --regua "loads in 6 s" --freio "the layout does not change" --lingua en
python3 -m kit ampliar "x" --tipo velocidade --tipo amigo --json
python3 -m kit conferir "Make it 100 times faster. It currently takes 7,5 s. The tests must pass. Measure before and after. If the target is impossible, state the fastest achievable time."
python3 -m kit medir --como antes --vezes 5 -- python3 meu_script.py
python3 -m kit medir --como depois --vezes 5 -- python3 meu_script.py
python3 -m kit comparar
python3 -m kit bancada rodar --modelo claude-sonnet-5-5 --rodadas 2
python3 -m kit bancada relatorio
```

### Files

| File | What it does |
|---|---|
| `kit/ampliar.py` | Provides templates for the five prompts in PT, EN, and ES |
| `kit/conferir.py` | Scores prompts from 0 to 5 (goal, yardstick, guardrail, judge, limit) and checks for extras (height, depth, reach) using PT/EN/ES vocabulary |
| `kit/medir.py` | Calculates the median of N runs and stores it in `.prompts10x/medidas.json` |
| `kit/bancada.py` | Runs the benchmark by copying `bancada/tarefa/`, handing the prompt to `claude -p`, restoring the original tests, and measuring runtime |
| `bancada/tarefa/` | Contains the slow program (`relatorio.py`), the data generator (`gerar_dados.py`, fixed seed), and the guardrail (`test_relatorio.py`, byte-for-byte identical output) |
| `bancada/pedidos/` | Contains the three prompts compared in the benchmark (the ordinary prompt, the 100 times prompt, and the friend who already found a way) |
| `bancada/RESULTADO.md` | Contains the measured results and what we learned |
| `bancada/respostas/` | Contains the response and `relatorio.py` from each round |

### Tests

`python3 -m unittest discover -s tests` runs 18 tests. They cover the score of 0 for a timid prompt, scores of 5 in PT, EN, and ES, rejection of a bare number as a yardstick, the extras, the five prompt types, and a score of 5 for the generated speed prompt in all three languages. They also verify that the kit leaves the baseline unspecified when no yardstick is provided and cover invalid languages, performance gains, measurement and comparison, the `ok: false` status for a failed command, extraction of the gain reported by the AI, the benchmark report, and CLI output in JSON.

### The benchmark

The benchmark uses the same slow program (7,5 s), three prompts, and `claude-sonnet-5-5` through the subscription, with independent rounds. The kit restores the original tests before measuring and reports the median runtime across 5 runs. See the results and analysis in [bancada/RESULTADO.md](bancada/RESULTADO.md).

## Based on

- Felix Rieseberg (who works on Claude at Anthropic), "How to be more ambitious: A tutorial for humans with models", 13/10/2026. The four ambitions (speed, height, depth, reach) and the independent judge. https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/
- Lauren Tan, "your prompts should feel a little delusional" (2026). Examples include making something 100 times faster, deleting half the code without breaking anything, and turning every bug into a test. https://x.com/poteto/status/2126754224843473374
- Tobi Lütke (CEO of Shopify) on David Senra's podcast with DHH. The quote behind the prompt about the friend who found a 10x improvement was published on 13/12/2026. https://x.com/davidsenra/status/2132138745126363163
- George Dantzig (1939). https://en.wikipedia.org/wiki/George_Dantzig

## License

MIT.