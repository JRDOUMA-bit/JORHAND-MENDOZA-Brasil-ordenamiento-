import random

def insertion_sort(lista):
    # Recorremos desde el segundo elemento (índice 1) hasta el final
    for i in range(1, len(lista)):
        valor_actual = lista[i]
        j = i - 1
        
        # Desplazamos los elementos de la parte ordenada que son mayores
        # que nuestro valor_actual hacia la derecha
        while j >= 0 and valor_actual < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        
        # Insertamos el valor en su posición correcta
        lista[j + 1] = valor_actual

numeros = random.sample(range(1, 101), 10)
print(f"Lista original: {numeros}")

insertion_sort(numeros)
print(f"Lista ordenada: {numeros}")
