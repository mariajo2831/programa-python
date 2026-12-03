# Fase 5 - Evaluación Final POA - Problema 3: Reabastecimiento de inventario
# Fundamentos de Programación (213022) - UNAD

# Matriz de inventario
# Formato por fila: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Cuaderno",   15, 20],
    ["A002", "Lápiz",      50, 30],
    ["A003", "Borrador",    5, 10],
    ["A004", "Regla",      12, 12],
    ["A005", "Marcador",    3, 15],
]


# Función que calcula la cantidad a pedir de un artículo
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Recorrer la matriz y mostrar el informe
print("INFORME DE REABASTECIMIENTO")
print("---------------------------")
for fila in inventario:
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: pedir {cantidad} unidades")
