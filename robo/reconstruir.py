"""Reconstrução da rota ótima a partir da tabela C."""

INF = float('inf')


def reconstruir(C):
    """Rota ótima como lista de [linha, coluna], de [0, 0] até [m-1, n-1].
    No empate entre direita e baixo, vai para a DIREITA.
    Lista vazia se C[0][0] é INF."""
    linhas, colunas = len(C), len(C[0])
    if C[0][0] == INF:
        return []

    i, j = 0, 0
    caminho = [[0, 0]]
    while (i, j) != (linhas - 1, colunas - 1):
        direita = C[i][j + 1] if j + 1 < colunas else INF
        baixo = C[i + 1][j] if i + 1 < linhas else INF
        if direita <= baixo:      # <= : no empate, prefere a direita
            j += 1
        else:
            i += 1
        caminho.append([i, j])
    return caminho
