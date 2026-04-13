def warshall(matriz_adyacencia):
    n = len(matriz_adyacencia)
    alcance = [fila[:] for fila in matriz_adyacencia]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                alcance[i][j] = alcance[i][j] or (alcance[i][k] and alcance[k][j])
    return alcance

# Ejemplo (1 = conectado, 0 = no conectado)
matriz_bool = [
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 0, 0],
    [1, 0, 1, 0]
]

print("Matriz de transitividad (Warshall):")
for fila in warshall(matriz_bool):
    print(fila)