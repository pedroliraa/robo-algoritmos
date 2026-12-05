# Robô na grade: rota de menor custo

Projeto de Algoritmos. Calcula a rota mais barata de um robô numa grade
(só anda para a direita ou para baixo, desviando de obstáculos).

- **Entrega 1:** recursão pura (sem memoização), contagem de chamadas e regra gulosa.
- **Entrega 2:** programação dinâmica com tabela (bottom-up), reconstrução da rota
  (campo `caminho`), validação cruzada com a recursão e comparação de desempenho.

## Integrantes

| Pessoa | Parte na Entrega 2 | Nome |
|---|---|---|
| 1 | `tabela`, `tabulado`, `reconstruir`, `resolver` com `caminho`, tabela C do exemplo e casa (1, 2) | |
| 2 | Cinco perguntas, testes de `caminho` e desempate, validação cruzada, medição e montagem do PDF | |

## Requisitos

- Python 3.10 ou mais novo. Só biblioteca padrão (`json`, `unittest`, `random`, `time`):
  **nada para instalar**, não precisa de venv.

## Como rodar

No Windows, se `python` não funcionar, use `py` no lugar.

```bash
python -m unittest discover -v   # roda todos os testes
python main.py                   # exemplo do enunciado, rota, tabela C e medição
```

## Contrato do `resolver`

```python
{"status": "ok", "custo": 11, "caminho": [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [3, 4]]}
{"status": "sem_caminho", "custo": None, "caminho": []}
{"status": "entrada_invalida", "erro": "mensagem"}
```

Desempate: quando duas rotas têm o mesmo custo mínimo, vale a que vai para a
**direita** no primeiro ponto em que elas diferem.

## Estrutura

```
robo/
├── validacao.py     validar(texto)                  (Entrega 1)
├── recursivo.py     recursivo(mapa)                 (Entrega 1, usado na validação cruzada)
├── contagem.py      contar_chamadas(mapa)           (Entrega 1)
├── guloso.py        guloso(mapa)                    (Entrega 1)
├── tabulado.py      tabela(mapa), tabulado(mapa)    (Entrega 2, Pessoa 1)
├── reconstruir.py   reconstruir(C)                  (Entrega 2, Pessoa 1)
├── resolver.py      resolver(entrada) com caminho   (Entrega 2, Pessoa 1)
└── medicao.py       contagem de células e tempos    (Entrega 2, Pessoa 2)
tests/
├── test_validacao.py, test_guloso.py, test_contagem.py   (Entrega 1)
├── test_tabulado.py            tabela C do exemplo e reconstrução   (Pessoa 1)
├── test_resolver.py            casos ok/sem_caminho com caminho     (Pessoa 2)
├── test_desempate.py           empates obrigatórios e próprios      (Pessoa 2)
└── test_validacao_cruzada.py   50 grades aleatórias, semente fixa   (Pessoa 2)
main.py              exemplo, rota, tabela C e tabela de medição
relatorio/           rascunhos de cada um + entrega2_grupo06.pdf
```

## Regras da dupla

- **Não mudar nomes nem assinaturas** do contrato (`validar`, `tabela`, `tabulado`,
  `reconstruir`, `resolver`, `recursivo` e os campos `status`, `custo`, `caminho`, `erro`)
  sem avisar a dupla.
- `tabela`, `tabulado` e `reconstruir` **não usam recursão**: só laços.
- Dentro do código, "sem rota" = `float('inf')`. Na saída do `resolver`, isso vira
  `None` (custo) e `[]` (caminho), **nunca** infinito.
- Os pares do `caminho` são listas (`[1, 0]`), não tuplas.
- `main` = versão de entrega. `develop` = integração. Cada pessoa cria a sua branch
  **a partir da `develop`** e abre Pull Request **para a `develop`**:
  `feature/tabela` (Pessoa 1) e `feature/testes-medicao` (Pessoa 2).
- Antes de começar: `git checkout develop` e `git pull`.
- A versão da Entrega 1 fica guardada na tag `entrega1`.
- As duas pessoas precisam entender o código inteiro: o professor usa a apresentação
  como evidência.
