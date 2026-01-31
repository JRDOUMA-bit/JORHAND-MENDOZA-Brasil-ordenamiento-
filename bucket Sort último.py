import random

def bucket_sort(lista):
    # 1. Crear los baldes (en este caso usamos 10 baldes)
    numero_de_baldes = 10
    baldes = [[] for _ in range(numero_de_baldes)]
    
    # 2. Distribuir los elementos en los baldes
    # Para números del 1-100, dividimos entre 10 para saber en qué balde van
    for num in lista:
        # El índice se calcula para que 1-10 vayan al balde 0, 11-20 al 1, etc.
        indice = (num - 1) // 10
        if indice == numero_de_baldes: # Para el número 100 exacto
            indice = numero_de_baldes - 1
        baldes[indice].append(num)
    
    # 3. Ordenar cada balde y unirlos
    lista_ordenada = []
    for balde in baldes:
        # Usamos el método nativo para ordenar el contenido de cada balde
        balde.sort() 
        lista_ordenada.extend(balde)
        
    return lista_ordenada

numeros = random.sample(range(1, 101), 20)
print(f"Lista original: {numeros}")

numeros_ordenados = bucket_sort(numeros)
print(f"Lista ordenada: {numeros_ordenados}")

# Bueno este es el último, debo confesar que me ayude de la ia y uno que otro tutorial e youtube
# Es muy tedioso en tlf