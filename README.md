# prompts10x — peça 10 vezes mais à IA, com régua e freio

[![prompts10x](guia/assets/banner.jpg)](https://inematds.github.io/prompts10x/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O prompts10x é um kit gratuito para quem usa ChatGPT, Claude, Codex ou Gemini e sente que a resposta vem certinha e morna. Ele transforma o pedido de sempre ("melhore isto") em cinco pedidos ambiciosos, dá nota de 0 a 5 ao seu pedido e mede o antes e o depois, para você não depender da palavra da IA. O "10x" é o tamanho do pedido, não uma garantia de resultado. Para os pedidos basta copiar; para o kit, Python 3.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/prompts10x/guia/**

🎬 Vídeo: [https://www.youtube.com/watch?v=F1QJEmnZewU](https://www.youtube.com/watch?v=F1QJEmnZewU) · [https://www.youtube.com/watch?v=8P1D2Ypwz_Q](https://www.youtube.com/watch?v=8P1D2Ypwz_Q) · [https://www.youtube.com/watch?v=R00y1wz7FyE](https://www.youtube.com/watch?v=R00y1wz7FyE)

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md) · [EN](PLAYBOOK.en.md) · [ES](PLAYBOOK.es.md)

## Pedido para colar na sua IA

```text
Você vai me ajudar a pedir mais. Use o método do kit prompts10x (https://github.com/inematds/prompts10x). Um pedido ambicioso tem cinco partes: meta grande (10 ou 100 vezes, não "um pouco"), o número de hoje (a régua), o que não pode quebrar (o freio), a prova medida antes e depois (juiz de fora, não você) e a saída honesta (se for impossível, diga o limite real e prove). Primeiro, me pergunte o número de hoje e o que não pode quebrar, se eu não disser. Depois reescreva o meu pedido em cinco versões: velocidade (100 vezes melhor), altura (o objetivo além desta tarefa), profundidade (como o melhor especialista faria, com as ferramentas dele), alcance (troque o substantivo pelo verbo e monte uma equipe de áreas diferentes) e o amigo que já achou ("um amigo disse que dá para ficar 10 vezes melhor e eu não acho"). Diga qual das cinco combina mais com a minha tarefa e por quê. Não comece o trabalho antes do meu sim. Se você puder rodar programas aqui, baixe o kit numa pasta minha e use: python3 -m kit ampliar e python3 -m kit conferir. Meu pedido é:
```

## Os cinco pedidos

| Pedido | O que muda | De onde vem |
|---|---|---|
| Velocidade | "100 vezes mais rápido", com o número de hoje, o freio e o limite real se não der | Lauren Tan ("seu pedido deve parecer um pouco delirante") |
| Altura | o objetivo além da tarefa ("o que eu quero que aconteça depois?") | Felix Rieseberg, Anthropic |
| Profundidade | como o melhor especialista, com as ferramentas dele, e juiz de fora | Felix Rieseberg, Anthropic |
| Alcance | verbo no lugar do substantivo + equipe de outras áreas | Felix Rieseberg, Anthropic |
| O amigo que já achou | "um amigo achou 10x e eu não acho; me ajuda?" | Tobi Lütke, CEO da Shopify |

## Usar sem instalar e onde baixar

- **Quer só entender?** O [guia](https://inematds.github.io/prompts10x/guia/) explica os cinco pedidos e traz o texto para copiar.
- **Onde baixar?** Não há instalador: o kit é uma pasta de programas Python em https://github.com/inematds/prompts10x

## Quanto custa

O guia, os pedidos e o kit são grátis. Você só precisa de uma IA que já usa: colar o pedido nela gasta o limite do seu plano, e pedido grande gasta mais. O kit não cobra por uso. Se for assinar uma IA, confira o preço no site oficial.

- **🧠 IA:** Responde ao pedido que você cola e faz o trabalho. Na bancada, que é opcional, o Claude Code atende três pedidos por rodada. Tudo isso gasta o limite do plano.
- **⚙️ Programa, sem IA:** Ampliar o pedido, dar a nota de 0 a 5, cronometrar e comparar o antes e o depois. Roda em Python no seu computador, sem IA e sem internet.

## O que vem no kit

Este kit serve para você pedir mais à IA, com meta grande e um limite do que não pode quebrar, e medir você mesmo se o resultado melhorou. Para isso, você recebe:

**As peças principais**

- **[Ampliador de pedidos](kit/ampliar.py)**: transforma o seu pedido em cinco versões ambiciosas, prontas para colar na IA, em português, inglês ou espanhol.
- **[Conferidor de pedidos](kit/conferir.py)**: dá nota de 0 a 5 ao seu pedido, mostra quais partes faltam e traz uma dica para completar cada uma.
- **[Régua do antes e depois](kit/medir.py)**: cronometra um programa várias vezes, guarda o tempo do meio e mostra quantas vezes ele ficou mais rápido.
- **[Bancada de teste](kit/bancada.py)**: entrega três pedidos à IA, cada um numa cópia do mesmo programa lento, e mede o tempo sem confiar no que ela diz.

**O que vem junto**

- **[Três pedidos para comparar](bancada/pedidos/)**: mostra o mesmo trabalho pedido de três jeitos: o comum, o de 100 vezes e o do amigo que já achou.
- **[Programa lento de exemplo](bancada/tarefa/)**: traz um relatório de vendas lento, um gerador de dados fictícios e testes que conferem se a saída continua igual.
- **[Resultado do nosso teste](bancada/RESULTADO.md)**: mostra os tempos medidos em cada rodada, o que aprendemos e os limites do teste.
- **[Respostas guardadas da IA](bancada/respostas/)**: reúne o que a IA respondeu e o programa que ela entregou em cada uma das seis rodadas.
- **[Playbook para construir do zero](PLAYBOOK.md)**: ensina a montar o kit numa pasta vazia, passo a passo, com uma conferência em cada etapa.
- **[Testes do kit](tests/test_kit.py)**: confere se o ampliador, a nota, a régua e o relatório da bancada funcionam como deveriam.

## O processo, do início ao fim (6 passos)

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/prompts10x && cd prompts10x` | 🧠 ou 🤖 |
| 2 | Testar | `python3 -m unittest discover -s tests` → `Ran 18 tests … OK` | ⚙️ |
| 3 | Medir o antes | `python3 -m kit medir --como antes -- <o seu comando>` | ⚙️ |
| 4 | Ampliar o pedido | `python3 -m kit ampliar "deixe meu relatório mais rápido" --regua "hoje leva 7,5 s" --freio "os testes passam com a saída idêntica"` | ⚙️ |
| 5 | Conferir e usar | `python3 -m kit conferir "<o pedido escolhido>"` → nota 5/5; cola na IA | ⚙️ + 🤖 |
| 6 | Medir o depois | `python3 -m kit medir --como depois -- <o seu comando>` e `python3 -m kit comparar` | ⚙️ |

---

## Instalação técnica

### Pré-requisitos

- Python 3.8 ou mais novo (testado com 3.12 em Linux, 18/12/2026). Só biblioteca padrão. No Windows, troque `python3` por `py`.
- Para a bancada: o Claude Code (`claude`) logado na sua assinatura.

### Comandos

```bash
python3 -m kit ampliar "melhore este texto de venda" --freio "o preço e as condições não mudam"
python3 -m kit ampliar "make my site faster" --regua "loads in 6 s" --freio "the layout does not change" --lingua en
python3 -m kit ampliar "x" --tipo velocidade --tipo amigo --json
python3 -m kit conferir "Deixe 100 vezes mais rápido. Hoje leva 7,5 s. Os testes têm de passar. Meça antes e depois. Se for impossível, diga o piso real."
python3 -m kit medir --como antes --vezes 5 -- python3 meu_script.py
python3 -m kit medir --como depois --vezes 5 -- python3 meu_script.py
python3 -m kit comparar
python3 -m kit bancada rodar --modelo claude-sonnet-5-5 --rodadas 2
python3 -m kit bancada relatorio
```

### Arquivos

| Arquivo | O que faz |
|---|---|
| `kit/ampliar.py` | os moldes dos cinco pedidos em PT, EN e ES |
| `kit/conferir.py` | a nota de 0 a 5 (meta, régua, freio, juiz, piso) e os extras (altura, profundidade, alcance), com vocabulário PT/EN/ES |
| `kit/medir.py` | a régua: mediana de N execuções, guardada em `.prompts10x/medidas.json` |
| `kit/bancada.py` | o teste real: copia `bancada/tarefa/`, entrega o pedido ao `claude -p`, devolve os testes originais e mede |
| `bancada/tarefa/` | o programa lento (`relatorio.py`), os dados (`gerar_dados.py`, semente fixa) e o freio (`test_relatorio.py`, saída idêntica byte a byte) |
| `bancada/pedidos/` | os três pedidos comparados: comum, 100 vezes e o amigo que já achou |
| `bancada/RESULTADO.md` | a tabela medida e o que aprendemos |
| `bancada/respostas/` | a resposta e o `relatorio.py` de cada rodada |

### Testes

`python3 -m unittest discover -s tests` (18 testes): nota 0 do pedido tímido; nota 5 em PT, EN e ES; número solto não conta como régua; os extras; os cinco tipos; o pedido de velocidade gerado tira 5 nas três línguas; sem régua não inventa número; língua inválida; ganho; medir e comparar; comando que falha marca `ok: false`; leitura do ganho dito pela IA; relatório da bancada; CLI em JSON.

### A bancada

O mesmo programa lento (7,5 s), três pedidos, `claude-sonnet-5-5` pela assinatura, rodadas independentes. Quem mede é o kit, não a IA: os testes originais voltam antes da medição e o tempo é a mediana de 5 execuções. Resultado e leitura: [bancada/RESULTADO.md](bancada/RESULTADO.md).

## Baseado em

- Felix Rieseberg (trabalha no Claude, na Anthropic), "How to be more ambitious: A tutorial for humans with models", 13/10/2026: https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/ — as quatro ambições (velocidade, altura, profundidade, alcance) e o juiz de fora.
- Lauren Tan, post "your prompts should feel a little delusional" (2026): https://x.com/poteto/status/2126754224843473374 — exemplos: 100 vezes mais rápido, apagar metade do código sem quebrar nada, cada bug vira teste.
- Tobi Lütke (CEO da Shopify), no podcast de David Senra com DHH; frase publicada em 13/12/2026: https://x.com/davidsenra/status/2132138745126363163 — o pedido do amigo que achou 10x.
- George Dantzig (1939): https://en.wikipedia.org/wiki/George_Dantzig

## Licença

MIT.
