import pandas as pd

dicEmpleados = {
    15379 : "Hernan Maldonado",
    15419 : "Carlos Zambrano",
    15420 : "Elena Domínguez",
    46556 : "Teresa Benítez",
    46555 : "Sonia Blanco",
    46559 : "Ernesto García",
    15428 : "Rodrigo Torres",
    15429 : "Roberto Molina",
    47130 : "Nuria Flores",
    32117 : "Patricia Bermúdez",
    32313 : "Clara Ortiz"
}

serieEmpleados = pd.Series(dicEmpleados)

# Hay dos opciones de ordenamiento: Por índices/etiquetas o por el valor
serieSortValues = serieEmpleados.sort_values(ascending=False) # Por defecto es de manera ascendente, para que no lo sea mandamos ascending=False
print("SERIE ORDENADA POR VALORES (DESCENDENTE):")
print(serieSortValues)
print("")

serieSortIndex = serieEmpleados.sort_index()
print("SERIE ORDENADA POR INDICES (ASCENDENTE):")
print(serieSortIndex)