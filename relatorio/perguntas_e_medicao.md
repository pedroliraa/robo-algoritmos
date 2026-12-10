# Tarefas 1 e 5 — Cinco perguntas, custo O(m · n) e medição

## Duas condições da programação dinâmica no robô

Para usar programação dinâmica, o problema precisa ter duas características. O
problema do robô tem as duas.

1. **Subproblemas que se repetem.** Na Entrega 1, a recursão pura calculava de novo
   a mesma casa toda vez que chegava a ela por um caminho diferente. A contagem de
   chamadas mostrou isso: na grade 10 × 10 foram 184.755 chamadas para apenas 100
   casas. Ou seja, a mesma casa foi recalculada milhares de vezes, sempre com o
   mesmo resultado.
2. **Subestrutura ótima.** A melhor rota de (i, j) até a chegada é formada pela
   melhor rota a partir do vizinho que escolhemos (direita ou baixo). Se usássemos
   uma rota pior a partir desse vizinho, bastaria trocá-la pela melhor e o custo
   total diminuiria. Então a solução de uma casa pode ser montada com as soluções
   das casas seguintes.

## Cinco perguntas

1. **Qual é o estado?** C[i][j] é o menor custo para ir da casa (i, j) até a
   chegada (m-1, n-1). A tabela C tem o mesmo tamanho do mapa, com uma resposta
   guardada para cada casa.
2. **Qual é a recorrência?** C[i][j] = mapa[i][j] + min(C[i][j+1], C[i+1][j]).
   O custo de uma casa é o custo dela mesma mais o custo do melhor vizinho,
   direita ou baixo. É a mesma regra da recursão da Entrega 1, mas em vez de
   chamar a função, lemos o valor que já está pronto na tabela.
3. **Quais são os casos base?**
   - Chegada: C[m-1][n-1] = mapa[m-1][n-1], porque não há mais nada a percorrer.
   - Obstáculo: a casa fica com INF, porque o robô não pode pisar nela.
   - Fora da grade: o vizinho conta como INF, então nunca é escolhido.
   - Se os dois vizinhos são INF, a casa também fica INF, porque dela não há
     saída até a chegada.
4. **Em que ordem a tabela é preenchida?** De baixo para cima e da direita para a
   esquerda. Como C[i][j] depende da casa da direita e da casa de baixo, essas
   duas já precisam estar prontas quando chegamos em (i, j). Começando pela
   chegada, essa condição vale para todas as casas, e cada uma é calculada uma
   única vez.
5. **Como a rota é reconstruída?** Começamos em [0, 0] e, a cada passo, comparamos
   o C da casa da direita com o C da casa de baixo (fora da grade conta como INF).
   Andamos para o menor valor e repetimos até chegar em [m-1, n-1]. Usamos `<=`
   na comparação, então, quando os dois valores são iguais, o robô vai para a
   direita. É isso que garante o desempate pela direita. Se C[0][0] é INF, não há
   rota e devolvemos lista vazia.

## Custo

A tabela tem m · n células, e cada uma faz um trabalho constante: dois acessos à
tabela, um `min` e uma soma. Logo, o custo é **O(m · n) em tempo** e **O(m · n) em
memória**, porque guardamos uma tabela do tamanho do mapa. A reconstrução anda no
máximo m + n - 1 casas, o que é menor que m · n e não muda a ordem de grandeza.
Comparando com a recursão pura, que cresce com o número de rotas possíveis, a
tabela cresce só com o tamanho da grade.

## Tabela de medição

Tempos medidos com `time.perf_counter()` ao rodar `python main.py`. Os tempos
variam um pouco a cada execução. "—" significa que a recursão levaria horas, então
não foi executada.

| Grade | Chamadas (recursão) | Células (tabela) | Tempo recursão | Tempo tabela |
|-------|--------------------:|-----------------:|---------------:|-------------:|
| 2 × 3 | 9 | 6 | 0,011 ms | 0,003 ms |
| 3 × 3 | 19 | 9 | 0,010 ms | 0,004 ms |
| 6 × 6 | 923 | 36 | 0,274 ms | 0,012 ms |
| 10 × 10 | 184.755 | 100 | 62,257 ms | 0,035 ms |
| 1 × 10 | 10 | 10 | 0,013 ms | 0,006 ms |
| 20 × 20 | — | 400 | — | 0,125 ms |
| 50 × 50 | — | 2.500 | — | 0,997 ms |
| 200 × 200 | — | 40.000 | — | 14,172 ms |
| Exemplo 4 × 5 | 43 | 20 | 0,027 ms | 0,010 ms |

Nas grades quadradas, o número de rotas (e, com ele, o de chamadas) explode: vai de
9 chamadas na 2 × 3 para 184.755 na 10 × 10. Já a tabela cresce só com m · n, de
6 para 100 células. Na prática, na grade 10 × 10 a recursão leva 62,257 ms e a
tabela 0,035 ms, cerca de 1.800 vezes mais rápida. Para grades a partir de
20 × 20 a recursão não é viável, mas a tabela resolve até a 200 × 200
(40.000 células) em cerca de 14 ms.

Na linha 1 × 10 a diferença some: só existe uma rota possível, então as 10 chamadas
da recursão são as mesmas 10 células da tabela, e os tempos ficam parecidos.