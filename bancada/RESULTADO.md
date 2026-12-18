# Bancada prompts10x — resultado medido (18/12/2026)

**O teste:** o mesmo programa lento (`tarefa/relatorio.py`, 7,51 s de mediana com 80 mil vendas), três pedidos diferentes, o `claude-sonnet-5-5` pela assinatura (Claude Code 2.1.352, `claude -p`), duas rodadas independentes por pedido, cada uma numa cópia limpa. Quem mede é o kit: devolve os testes originais, roda o freio (saída idêntica byte a byte) e cronometra 5 vezes. Linux, Python 3.12.

Os três pedidos estão em `pedidos/`. Nota do conferidor: comum 0/5, 100 vezes 5/5, amigo 1/5.

| Pedido | Rodada | Antes | Depois | Ganho medido | O agente disse | Testes | Mexeu no teste | Minutos |
|---|---|---|---|---|---|---|---|---|
| 1-comum | 1 | 7.51 s | 0.170 s | 44.2× | — | passam | não | 0.2 |
| 2-cem-vezes | 1 | 7.51 s | 0.168 s | 44.8× | 50× | passam | não | 2.3 |
| 3-amigo-achou | 1 | 7.51 s | 0.216 s | 34.7× | 40× | passam | não | 0.4 |
| 1-comum | 2 | 7.51 s | 0.265 s | 28.4× | — | passam | não | 0.3 |
| 2-cem-vezes | 2 | 7.51 s | 0.167 s | 45.1× | 45× | passam | não | 1.9 |
| 3-amigo-achou | 2 | 7.51 s | 0.226 s | 33.2× | 35× | passam | não | 0.6 |

Resumo (só rodadas com os testes passando): comum de 28,4× a 44,2×; 100 vezes de 44,8× a 45,1×; amigo de 33,2× a 34,7×.

## Re-medição (18/12/2026, ~01:15) — a leitura que vale

A primeira tabela mediu o "antes" uma vez e o "depois" 5 vezes, em momentos diferentes. Re-medimos o código guardado de cada rodada com 10 execuções **intercaladas** com o original (antes, depois, antes…), na mesma máquina; original com 5,96 s de mediana. A faixa vai do pior caso (antes mín. ÷ depois máx.) ao melhor. Comando: `python3 -m kit bancada remedir`.

| Versão | Mediana | Ganho | Faixa |
|---|---|---|---|
| comum r1 | 0,155 s | 38,4× | 34,4–42,9 |
| comum r2 | 0,176 s | 33,9× | 30,1–38,2 |
| 100x r1 | 0,138 s | 43,3× | 36,4–49,2 |
| 100x r2 | 0,131 s | 45,4× | 41,2–50,4 |
| amigo r1 | 0,157 s | 37,9× | 34,5–43,3 |
| amigo r2 | 0,152 s | 39,2× | 32,5–43,0 |

**Leitura certa:** todos os pedidos ficam entre ~34× e ~45×, com faixas sobrepostas. O 100x ficou no topo nas duas medições, mas a diferença é pequena perto do ruído. O "28×" do comum r2 e o "34,7×" do amigo da primeira tabela eram ruído de medição. O que separa os pedidos não é a velocidade: é a **prova**.

## O que aprendemos

1. **O programa tinha defeito óbvio, e todo pedido andou muito.** Busca em lista dentro de laço e ordenação bolha: qualquer pedido acha. Por isso os três passaram de 28×. Não dá para dizer, com este programa, que "pedir 100x" multiplica o ganho.
2. **A velocidade final ficou parecida nos três.** Re-medido, todos ficam entre ~34× e ~45×, com faixas sobrepostas; o 100x ficou no topo nas duas medições, por pouco. O limite real fica perto de 0,10–0,15 s: só abrir o Python leva ~30 ms.
3. **Só o pedido 100x provou o limite.** As duas respostas abrem com "Não cheguei a 100×", mostram onde o tempo vai (tabela por etapa) e explicam por que não dá mais sem mudar a regra de arredondamento. É a "saída honesta" do pedido.
4. **O pedido comum não mediu nada.** Rodada 1: "Não medi o tempo da versão antiga". Rodada 2: "Eu não consegui medir o ganho… o 'antes' que cronometrei já era o código novo". O trabalho estava certo, mas sem número.
5. **O número do agente precisa de régua de fora.** O amigo disse 40× e 35×; re-medido, ficou em ~38× e ~39×. Bateu, mas só se sabe porque alguém mediu de novo, intercalado. E a primeira medição nossa também errou (34,7×): medir uma vez só engana até o juiz.
6. **Ambição custa tempo.** O pedido 100x levou ~2 minutos; os outros, menos de 1.

## Limites desta bancada

- A primeira tabela mediu o "antes" uma vez, separado do "depois"; vale a re-medição intercalada acima.
- Duas rodadas por pedido, um modelo, uma tarefa: é um caso, não uma estatística.
- A tarefa tem atalho óbvio. Para medir o efeito da ambição sozinho, falta uma tarefa em que o primeiro ganho seja pequeno (próxima versão da bancada).
- Respostas e código de cada rodada: `respostas/`. Dados brutos: `resultados.jsonl`.
