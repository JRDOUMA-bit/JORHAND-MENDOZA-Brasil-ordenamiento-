import random

def selection_sort(lista):
    n = len(lista)
    
    for i in range(n):
        # Suponemos que el primero de la parte no ordenada es el mínimo
        indice_minimo = i
        
        # Buscamos el mínimo real en el resto de la lista
        for j in range(i + 1, n):
            if lista[j] < lista[indice_minimo]:
                indice_minimo = j
        
        # Intercambiamos el mínimo encontrado con el primer elemento no ordenado
        lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]

numeros = random.sample(range(1, 101), 10)
print(f"Lista original: {numeros}")

selection_sort(numeros)
print(f"Lista ordenada: {numeros}")
