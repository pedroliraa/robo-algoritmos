"""Validação cruzada: tabela (bottom-up) contra recursão pura, em grades aleatórias."""

import json
import random
import unittest

from robo.recursivo import recursivo
from robo.resolver import resolver
from robo.tabulado import tabulado

QUANTIDADE = 60
SEMENTE = 2026


def grade_aleatoria(rng):
    linhas, colunas = rng.randint(1, 5), rng.randint(1, 5)
    return [[None if rng.random() < 0.25 else rng.randint(1, 9)
             for _ in range(colunas)] for _ in range(linhas)]


class TestValidacaoCruzada(unittest.TestCase):

    def test_tabulado_igual_ao_recursivo_e_caminho_valido(self):
        rng = random.Random(SEMENTE)
        com_rota = sem_rota = 0

        for _ in range(QUANTIDADE):
            mapa = grade_aleatoria(rng)
            m, n = len(mapa), len(mapa[0])
            with self.subTest(mapa=mapa):
                esperado = recursivo(mapa)
                self.assertEqual(tabulado(mapa), esperado)

                r = resolver(json.dumps({"custos": mapa}))

                if esperado is None:
                    sem_rota += 1
                    self.assertEqual(r["status"], "sem_caminho")
                    self.assertIsNone(r["custo"])
                    self.assertEqual(r["caminho"], [])
                    continue

                com_rota += 1
                self.assertEqual(r["status"], "ok")
                self.assertEqual(r["custo"], esperado)
                caminho = r["caminho"]

                self.assertEqual(caminho[0], [0, 0])
                self.assertEqual(caminho[-1], [m - 1, n - 1])
                for (i, j), (i2, j2) in zip(caminho, caminho[1:]):
                    self.assertIn((i2 - i, j2 - j), [(0, 1), (1, 0)])
                for i, j in caminho:
                    self.assertIsNotNone(mapa[i][j])
                self.assertEqual(sum(mapa[i][j] for i, j in caminho), esperado)

        # garante que o teste não é vazio: tem grades dos dois tipos
        self.assertGreater(com_rota, 10)
        self.assertGreater(sem_rota, 5)


if __name__ == "__main__":
    unittest.main()