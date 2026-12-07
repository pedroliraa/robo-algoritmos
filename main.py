from robo.contagem import contar_chamadas
from robo.guloso import guloso
from robo.medicao import contar_celulas, cronometrar
from robo.recursivo import recursivo
from robo.resolver import resolver
from robo.tabulado import INF, tabela, tabulado

EXEMPLO = [[2, 1, 9, 9, 9],
           [3, None, 1, 1, 9],
           [1, 1, 1, None, 2],
           [9, 9, 1, 1, 1]]

ENTRADA_EXEMPLO = '{"custos": [[2,1,9,9,9],[3,null,1,1,9],[1,1,1,null,2],[9,9,1,1,1]]}'

LIMITE_RECURSAO = 10  # acima disso a recursão levaria horas


def grade_de_uns(linhas, colunas):
    return [[1] * colunas for _ in range(linhas)]


def milhar(n):
    return f"{n:,}".replace(",", ".")


def tempo(segundos):
    return f"{segundos * 1000:.3f} ms"


def imprimir_tabela(C):
    for linha in C:
        print("  ".join(f"{'∞' if v == INF else v:>3}" for v in linha))


def main():
    print("=== Grade do exemplo ===")
    print("resolver:", resolver(ENTRADA_EXEMPLO))
    print("guloso  :", guloso(EXEMPLO), "(tabulado:", tabulado(EXEMPLO), ")")

    print("\n=== Tabela C do exemplo ===")
    imprimir_tabela(tabela(EXEMPLO))

    print("\n=== Medição: recursão x tabela ===")
    print(f"{'Grade':<10}{'Chamadas':>12}{'Células':>10}{'Tempo rec.':>14}{'Tempo tab.':>14}")
    casos = [("2x3", grade_de_uns(2, 3)), ("3x3", grade_de_uns(3, 3)),
             ("6x6", grade_de_uns(6, 6)), ("10x10", grade_de_uns(10, 10)),
             ("1x10", grade_de_uns(1, 10)), ("20x20", grade_de_uns(20, 20)),
             ("50x50", grade_de_uns(50, 50)), ("200x200", grade_de_uns(200, 200)),
             ("Exemplo", EXEMPLO)]
    for nome, mapa in casos:
        pequena = max(len(mapa), len(mapa[0])) <= LIMITE_RECURSAO
        chamadas = milhar(contar_chamadas(mapa)) if pequena else "—"
        t_rec = tempo(cronometrar(recursivo, mapa)) if pequena else "—"
        t_tab = tempo(cronometrar(tabulado, mapa, repeticoes=20))
        print(f"{nome:<10}{chamadas:>12}{milhar(contar_celulas(mapa)):>10}{t_rec:>14}{t_tab:>14}")


if __name__ == "__main__":
    main()