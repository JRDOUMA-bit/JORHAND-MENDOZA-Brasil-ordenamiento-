import random

def counting_sort_for_radix(lista, exp):
    n = len(lista)
    salida = [0] * n
    conteo = [0] * 10  # Solo necesitamos 10 espacios (dígitos del 0 al 9)

    # 1. Contar las ocurrencias del dígito actual (unidad, decena, etc.)
    for i in range(n):
        indice = lista[i] // exp
        conteo[indice % 10] += 1

    # 2. Cambiar conteo[i] para que contenga la posición real en la salida
    for i in range(1, 10):
        conteo[i] += conteo[i - 1]

    # 3. Construir el arreglo de salida
    i = n - 1
    while i >= 0:
        indice = lista[i] // exp
        salida[conteo[indice % 10] - 1] = lista[i]
        conteo[indice % 10] -= 1
        i -= 1

    # 4. Copiar la salida a la lista original
    for i in range(n):
        lista[i] = salida[i]

def radix_sort(lista):
    if not lista:
        return
    
    # Encontrar el máximo para saber cuántos dígitos procesar
    maximo = max(lista)

    # Hacer counting sort para cada dígito: 1 (unidades), 10 (decenas), 100...
    exp = 1
    while maximo // exp > 0:
        counting_sort_for_radix(lista, exp)
        exp *= 10
        
numeros = random.sample(range(1, 101), 15)
print(f"Lista original: {numeros}")

radix_sort(numeros)
print(f"Lista ordenada: {numeros}")
