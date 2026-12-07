"""Medição: quantas células a tabela preenche e quanto tempo cada versão leva."""

import time

from robo.recursivo import recursivo
from robo.tabulado import tabulado


def contar_celulas(mapa):
    """Células que a tabela preenche: uma por casa da grade, m * n."""
    return len(mapa) * len(mapa[0])


def cronometrar(funcao, mapa, repeticoes=1):
    """Tempo médio, em segundos, de funcao(mapa) com time.perf_counter()."""
    inicio = time.perf_counter()
    for _ in range(repeticoes):
        funcao(mapa)
    return (time.perf_counter() - inicio) / repeticoes


def tempo_recursivo(mapa):
    return cronometrar(recursivo, mapa)


def tempo_tabulado(mapa, repeticoes=1):
    return cronometrar(tabulado, mapa, repeticoes)