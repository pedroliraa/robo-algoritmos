# Tarefas 2 e 3 — Tabela e reconstrução da rota

## Tabela C da grade do exemplo

A função tabela(mapa) preenche a matriz C de baixo para cima e da direita
para a esquerda, sem recursão. Cada célula C(i, j) guarda o menor custo para
sair de (i, j) e chegar ao canto inferior direito. Obstáculos e casas sem
saída ficam com infinito (∞).

| i \ j | 0  | 1  | 2  | 3  | 4  |
|-------|----|----|----|----|----|
| 0     | 11 | 15 | 14 | 22 | 21 |
| 1     | 9  | ∞  | 5  | 13 | 12 |
| 2     | 6  | 5  | 4  | ∞  | 3  |
| 3     | 21 | 12 | 3  | 2  | 1  |

O valor em C(0, 0) é 11, o mesmo custo encontrado pela recursão da Entrega 1.
A diferença é que cada uma das 20 células foi calculada uma única vez, contra
43 chamadas da recursão pura nessa mesma grade.

## O que a tabela enxerga na casa (1, 2) e o guloso ignorava

Na casa (1, 2), os dois vizinhos têm custo 1: a casa da direita (1, 3) e a
casa de baixo (2, 2). A regra gulosa da Entrega 1 olha apenas o custo do
próximo passo, vê um empate e, pela regra de desempate, vai para a direita.
Esse caminho leva o robô para a casa (1, 4), de custo 9, e a rota gulosa
termina com custo total 26.

A tabela não olha só o próximo passo, e sim o custo total até a chegada.
Pela direita, C(1, 3) = 13; por baixo, C(2, 2) = 4. Por isso a rota ótima
desce. A tabela "enxerga o futuro" que o guloso não vê.

## Reconstrução da rota

A função reconstruir(C) começa em [0, 0] e, a cada passo, compara o valor da
tabela na casa da direita com o da casa de baixo, indo para a de menor valor.
Casas fora da grade contam como infinito. A comparação usa direita <= baixo,
então em caso de empate o robô vai para a direita, como pede a regra do
enunciado. Se C(0, 0) é infinito, não existe rota e a função devolve uma
lista vazia.

No exemplo, a rota reconstruída é:
[[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [3, 4]],
com custo 2 + 3 + 1 + 1 + 1 + 1 + 1 + 1 = 11.
