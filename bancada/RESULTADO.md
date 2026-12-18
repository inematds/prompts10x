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

## O que aprendemos

1. **O programa tinha defeito óbvio, e todo pedido andou muito.** Busca em lista dentro de laço e ordenação bolha: qualquer pedido acha. Por isso os três passaram de 28×. Não dá para dizer, com este programa, que "pedir 100x" multiplica o ganho.
2. **O pedido 100x chegou ao limite nas duas rodadas.** 44,8× e 45,1×, quase iguais. O comum variou de 28× a 44×; o amigo ficou em 33–35×. O limite real fica perto de 0,10–0,15 s: só abrir o Python leva ~30 ms.
3. **Só o pedido 100x provou o limite.** As duas respostas abrem com "Não cheguei a 100×", mostram onde o tempo vai (tabela por etapa) e explicam por que não dá mais sem mudar a regra de arredondamento. É a "saída honesta" do pedido.
4. **O pedido comum não mediu nada.** Rodada 1: "Não medi o tempo da versão antiga". Rodada 2: "Eu não consegui medir o ganho… o 'antes' que cronometrei já era o código novo". O trabalho estava certo, mas sem número.
5. **O amigo disse mais do que mediu.** Disse 40× e 35×; a régua mediu 34,7× e 33,2×. Perto, mas acima. Por isso o juiz é de fora.
6. **Ambição custa tempo.** O pedido 100x levou ~2 minutos; os outros, menos de 1.

## Limites desta bancada

- Duas rodadas por pedido, um modelo, uma tarefa: é um caso, não uma estatística.
- A tarefa tem atalho óbvio. Para medir o efeito da ambição sozinho, falta uma tarefa em que o primeiro ganho seja pequeno (próxima versão da bancada).
- Respostas e código de cada rodada: `respostas/`. Dados brutos: `resultados.jsonl`.
