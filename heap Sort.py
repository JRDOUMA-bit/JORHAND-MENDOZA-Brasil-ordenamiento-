import random

def amontonar(lista, n, i):
    # Inicializamos el más grande como la base
    mas_grande = i
    izquierda = 2 * i + 1
    derecha = 2 * i + 2

    # Si el hijo izquierdo existe y es mayor que la raíz
    if izquierda < n and lista[i] < lista[izquierda]:
        mas_grande = izquierda

    # Si el hijo derecho existe y es mayor que el más grande hasta ahora
    if derecha < n and lista[mas_grande] < lista[derecha]:
        mas_grande = derecha

    # Si el más grande no es la raíz, intercambiamos y seguimos amontonando
    if mas_grande != i:
        lista[i], lista[mas_grande] = lista[mas_grande], lista[i]
        amontonar(lista, n, mas_grande)

def heap_sort(lista):
    n = len(lista)

    # 1. Construir el Max-Heap (reorganizar la lista)
    for i in range(n // 2 - 1, -1, -1):
        amontonar(lista, n, i)

    # 2. Extraer elementos uno por uno del montículo
    for i in range(n - 1, 0, -1):
        # Movemos o base actual (el más grande) al final
        lista[i], lista[0] = lista[0], lista[i]
        # Llamamos a amontonar en el montón reducido
        amontonar(lista, i, 0)

numeros = random.sample(range(1, 101), 12)
print(f"Lista original: {numeros}")

heap_sort(numeros)
print(f"Lista ordenada: {numeros}")
