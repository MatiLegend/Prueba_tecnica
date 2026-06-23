def eliminar_duplicados_y_ordenar(numeros):
    resultado = []

    # Eliminar duplicados
    for numero in numeros:
        if numero not in resultado:
            resultado.append(numero)

    # Ordenar la lista resultante
    for i in range(len(resultado)):
        for j in range(i + 1, len(resultado)):
            if resultado[i] > resultado[j]:
                resultado[i], resultado[j] = resultado[j], resultado[i]

    return resultado

entrada = [6, 2, 8, 2, 4, 199, 1, -5, 50, -5]
print(eliminar_duplicados_y_ordenar(entrada))