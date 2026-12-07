"""
Curso: Fundamentos de Programación (213022) - UNAD
Fase 5 - Evaluación Final POA
Problema 3: Gestión y reabastecimiento de inventario mediante matrices y funciones.

Formato de cada fila en la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta a pedir para un artículo según su stock actual
    y el stock mínimo requerido.

    Si stock_actual < stock_minimo, retorna (stock_minimo - stock_actual).
    Si stock_actual >= stock_minimo, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def evaluar_inventario(matriz_inventario: list) -> list:
    """
    Recorre la matriz de inventario utilizando una estructura de repetición
    y calcula la cantidad a solicitar para cada artículo.
    Retorna una lista con el nombre del artículo y la cantidad a pedir.
    """
    resultados = []
    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        resultados.append([codigo, nombre, stock_actual, stock_minimo, cantidad_pedir])

    return resultados


def mostrar_reporte_reabastecimiento(resultados: list) -> None:
    """
    Muestra en pantalla la lista con el nombre de cada artículo
    y la cantidad exacta que debe ser solicitada.
    """
    print("=" * 65)
    print("      REPORTE DE REABASTECIMIENTO DE INVENTARIO (PROBLEMA 3)")
    print("=" * 65)
    print(f"{'Artículo':<35} | {'Cantidad exacta a pedir':>25}")
    print("-" * 65)

    articulos_a_reabastecer = 0
    for item in resultados:
        nombre = item[1]
        cantidad_pedir = item[4]
        print(f"{nombre:<35} | {cantidad_pedir:>25}")
        if cantidad_pedir > 0:
            articulos_a_reabastecer += 1

    print("=" * 65)
    print(f"Total de artículos evaluados: {len(resultados)}")
    print(f"Artículos que requieren reabastecimiento: {articulos_a_reabastecer}")


def main() -> None:
    """Función principal del programa."""
    # Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado mecánico USB", 8, 15],
        ["ART-002", "Mouse inalámbrico óptico", 25, 20],
        ["ART-003", "Monitor LED 24 pulgadas", 5, 10],
        ["ART-004", "Cable HDMI 2.0 (2m)", 12, 12],
        ["ART-005", "Disco duro SSD 500GB", 3, 12],
        ["ART-006", "Memoria RAM DDR4 16GB", 18, 10],
    ]

    resultados = evaluar_inventario(inventario)
    mostrar_reporte_reabastecimiento(resultados)


if __name__ == "__main__":
    main()