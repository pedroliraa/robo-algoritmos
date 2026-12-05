"""Testes da tabela (Pessoa 1)."""

import unittest

from robo.reconstruir import reconstruir
from robo.resolver import resolver
from robo.tabulado import INF, tabela, tabulado

EXEMPLO = [[2, 1, 9, 9, 9],
           [3, None, 1, 1, 9],
           [1, 1, 1, None, 2],
           [9, 9, 1, 1, 1]]

C_EXEMPLO = [[11, 15, 14, 22, 21],
             [9, INF, 5, 13, 12],
             [6, 5, 4, INF, 3],
             [21, 12, 3, 2, 1]]

CAMINHO_EXEMPLO = [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [3, 4]]


class TestTabela(unittest.TestCase):

    def test_tabela_completa_do_exemplo(self):
        self.assertEqual(tabela(EXEMPLO), C_EXEMPLO)

    def test_tabulado_exemplo(self):
        self.assertEqual(tabulado(EXEMPLO), 11)

    def test_tabulado_uma_casa(self):
        self.assertEqual(tabulado([[7]]), 7)

    def test_tabulado_sem_rota(self):
        self.assertIsNone(tabulado([[1, None], [None, 1]]))

    def test_tabulado_partida_bloqueada(self):
        self.assertIsNone(tabulado([[None, 1], [1, 1]]))


class TestReconstruir(unittest.TestCase):

    def test_caminho_do_exemplo(self):
        self.assertEqual(reconstruir(tabela(EXEMPLO)), CAMINHO_EXEMPLO)

    def test_sem_rota_devolve_lista_vazia(self):
        self.assertEqual(reconstruir(tabela([[1, None], [None, 1]])), [])

    def test_desempate_pela_direita(self):
        self.assertEqual(reconstruir(tabela([[1, 1], [1, 1]])),
                         [[0, 0], [0, 1], [1, 1]])

    def test_resolver_exemplo_completo(self):
        entrada = '{"custos": [[2,1,9,9,9],[3,null,1,1,9],[1,1,1,null,2],[9,9,1,1,1]]}'
        self.assertEqual(resolver(entrada),
                         {"status": "ok", "custo": 11, "caminho": CAMINHO_EXEMPLO})


if __name__ == "__main__":
    unittest.main()
