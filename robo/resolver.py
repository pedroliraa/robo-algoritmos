"""Junta as peças: valida a entrada, monta a tabela e reconstrói a rota."""

from robo.reconstruir import reconstruir
from robo.tabulado import INF, tabela
from robo.validacao import validar


def resolver(entrada: str) -> dict:
    """{"status": "ok", "custo": 11, "caminho": [[0, 0], [1, 0], ...]}
    {"status": "sem_caminho", "custo": None, "caminho": []}
    {"status": "entrada_invalida", "erro": "mensagem"}
    """
    mapa, erro = validar(entrada)
    if erro is not None:
        return {"status": "entrada_invalida", "erro": erro}

    C = tabela(mapa)
    if C[0][0] == INF:
        return {"status": "sem_caminho", "custo": None, "caminho": []}

    return {"status": "ok", "custo": C[0][0], "caminho": reconstruir(C)}
