# Una 'serie' en pandas es un arreglo unidimensional que contiene cualquier tipo de dato, es similar a una hoja de cálculo en Excel.
# Sus componentes son el índice y los datos en sí

import pandas as pd

dicEmpleados = {
    15379 : "hmaldonado@kinetecoinc.com",
    15419 : "czambrano@kinetecoinc.com",
    15420 : "edomínguez@kinetecoinc.com",
    46556 : "tbenítez@kinetecoinc.com",
    46555 : "sblanco@kinetecoinc.com",
    46559 : "egarcía@kinetecoinc.com",
    15428 : "rtorres@kinetecoinc.com",
    15429 : "rmolina@kinetecoinc.com",
    47130 : "nflores@kinetecoinc.com",
    32117 : "pbermúdez@kinetecoinc.com",
    32313 : "cortiz@kinetecoinc.com"
}

serieEmpleados = pd.Series(dicEmpleados)
print("SERIE Y TIPO DE SERIE DESDE UN DICCIONARIO:")
print(serieEmpleados, type(serieEmpleados))
print("")

# En caso de solo especificar los valores, el índice se pone automáticamente, de 0 en adelante

listaEmail = ["hmaldonado@kinetecoinc.com", "czambrano@kinetecoinc.com", "edomínguez@kinetecoinc.com", "tbenítez@kinetecoinc.com"]
serieEmail = pd.Series(listaEmail)

print("SERIE DE UNA LISTA DE SÓLO VALORES:")
print(serieEmail)
print(serieEmail[1]) # También se puede acceder según el índice
print("")

# Para agregarle indices a una serie hecha con una lista de sólo datos, se puede usar otra lista de índices
etiquetasID = [15379, 15419, 15420, 46556]
serieEmail = pd.Series(listaEmail, index = etiquetasID)
print("SERIE CON LISTA DE ETIQUETAS:")
print(serieEmail)
print(serieEmail[46556]) # Y para acceder según índice uso las etiquetas que indiqué