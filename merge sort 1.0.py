import random

def merge_sort(lista):
    if len(lista) > 1:
        # 1. Encontrar el punto medio y dividir la lista
        medio = len(lista) // 2
        izquierda = lista[:medio]
        derecha = lista[medio:]

        # 2. Llamada recursiva para cada mitad
        merge_sort(izquierda)
        merge_sort(derecha)

        # 3. Proceso de mezcla (Merge)
        i = j = k = 0

        # Comparar elementos de ambas mitades
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                lista[k] = izquierda[i]
                i += 1
            else:
                lista[k] = derecha[j]
                j += 1
            k += 1

        # Verificar si quedaron elementos en la mitad izquierda
        while i < len(izquierda):
            lista[k] = izquierda[i]
            i += 1
            k += 1

        # Verificar si quedaron elementos en la mitad derecha
        while j < len(derecha):
            lista[k] = derecha[j]
            j += 1
            k += 1

numeros = random.sample(range(1, 101), 12)
print(f"Lista original: {numeros}")

merge_sort(numeros)
print(f"Lista ordenada: {numeros}")
