"""Desempate pela direita: quando C da direita == C de baixo, a rota vai para a direita."""

import json
import unittest

from robo.resolver import resolver


def entrada(mapa):
    return json.dumps({"custos": mapa})


class TestDesempate(unittest.TestCase):

    def assertOk(self, mapa, custo, caminho):
        self.assertEqual(
            resolver(entrada(mapa)),
            {"status": "ok", "custo": custo, "caminho": caminho}
        )

    # --- Obrigatórios do enunciado ---

    def test_2x2_de_uns(self):
        self.assertOk([[1, 1], [1, 1]], 3, [[0, 0], [0, 1], [1, 1]])

    def test_2x3_de_uns(self):
        self.assertOk([[1, 1, 1], [1, 1, 1]], 4,
                      [[0, 0], [0, 1], [0, 2], [1, 2]])

    # --- Criados pela dupla ---

    def test_3x3_de_uns_vai_toda_pela_direita_primeiro(self):
        # empata em (0,0) e (0,1): vai à direita até a borda, depois desce
        self.assertOk([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 5,
                      [[0, 0], [0, 1], [0, 2], [1, 2], [2, 2]])

    def test_empate_com_obstaculos(self):
        mapa = [[1, 1, 1],
                [1, 1, None],
                [None, 1, 1]]
        # C[0][1] = 4 e C[1][0] = 4: empate em (0,0), vai para a direita.
        # Depois (0,2) não tem saída, então (0,1) desce: custo 1+1+1+1+1 = 5.
        self.assertOk(mapa, 5, [[0, 0], [0, 1], [1, 1], [2, 1], [2, 2]])


if __name__ == "__main__":
    unittest.main()