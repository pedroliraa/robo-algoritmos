"""Programação dinâmica com tabela (bottom-up), sem recursão."""

INF = float('inf')


def tabela(mapa):
    """Matriz C do mesmo tamanho do mapa, preenchida de baixo para cima
    e da direita para a esquerda, SEM recursão.
    C[i][j] = menor custo de (i, j) até a chegada; INF se não há rota
    ou se (i, j) é obstáculo."""
    linhas, colunas = len(mapa), len(mapa[0])
    C = [[INF] * colunas for _ in range(linhas)]

    for i in range(linhas - 1, -1, -1):          # de baixo para cima
        for j in range(colunas - 1, -1, -1):     # da direita para a esquerda
            if mapa[i][j] is None:               # obstáculo: fica INF
                continue
            if i == linhas - 1 and j == colunas - 1:   # chegada
                C[i][j] = mapa[i][j]
                continue
            direita = C[i][j + 1] if j + 1 < colunas else INF
            baixo = C[i + 1][j] if i + 1 < linhas else INF
            melhor = min(direita, baixo)
            if melhor != INF:                    # só tem custo se existe saída
                C[i][j] = mapa[i][j] + melhor

    return C


def tabulado(mapa):
    """Usa tabela(mapa) e devolve C[0][0], ou None se for INF."""
    C = tabela(mapa)
    return None if C[0][0] == INF else C[0][0]
