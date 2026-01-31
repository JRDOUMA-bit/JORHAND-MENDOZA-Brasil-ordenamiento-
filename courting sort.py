import random

def counting_sort(lista):
    if not lista:
        return []

    # 1. Encontrar el valor máximo para saber qué tan grande será nuestro array de conteo
    max_val = max(lista)
    min_val = min(lista)
    rango = max_val - min_val + 1
    
    # 2. Crear el array de conteo lleno de ceros
    conteo = [0] * rango
    salida = [0] * len(lista)

    # 3. Almacenar el conteo de cada elemento
    for num in lista:
        conteo[num - min_val] += 1

    # 4. Modificar el array de conteo para que contenga las posiciones reales
    for i in range(1, len(conteo)):
        conteo[i] += conteo[i - 1]

    # 5. Construir el array de salida
    for num in reversed(lista):
        salida[conteo[num - min_val] - 1] = num
        conteo[num - min_val] -= 1
    
    return salida

numeros = [random.randint(1, 100) for _ in range(15)]
print(f"Lista original: {numeros}")

numeros_ordenados = counting_sort(numeros)
print(f"Lista ordenada: {numeros_ordenados}")
