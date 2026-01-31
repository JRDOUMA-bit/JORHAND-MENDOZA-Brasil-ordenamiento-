import random

def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    else:
        # Elegimos el pivote (en este caso, el último elemento)
        pivote = lista.pop()
        
        # Elementos mayores y menores al pivote
        mayores = [x for x in lista if x > pivote]
        menores = [x for x in lista if x <= pivote]
        
        # Llamada recursiva y concatenación
        return quick_sort(menores) + [pivote] + quick_sort(mayores)

# --- Ejecución ---
numeros = random.sample(range(1, 101), 15)
print(f"Lista original: {numeros}")

numeros_ordenados = quick_sort(numeros)
print(f"Lista ordenada: {numeros_ordenados}")
