import random

# 1. Generamos la lista de 10 números aleatorios
numeros = random.sample(range(1, 101), 10)
print(f"Lista original: {numeros}")

# 2. Implementación del Método Burbuja
n = len(numeros)

for i in range(n):
    # El último i elementos ya están en su lugar, no hace falta revisarlos
    for j in range(0, n - i - 1):
        # Comparamos el elemento actual con el siguiente
        if numeros[j] > numeros[j + 1]:
            # Intercambio (Swap)
            numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]

print(f"Lista ordenada: {numeros}")
