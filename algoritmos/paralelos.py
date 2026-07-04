from concurrent.futures import ThreadPoolExecutor
from algoritmos.ordenacion import merge_sort

def procesar_lote(lote):
    """
    Función trabajadora que ordenará un lote de pedidos.
    Llama al merge_sort tradicional internamente.
    """
    return merge_sort(lote, "urgencia")

def merge_sort_paralelo(pedidos, num_hilos=4):
    """
    Algoritmo de Fusión en Paralelo (Sesión 15).
    Divide la lista original en 'num_hilos' lotes.
    Lanza hilos para ordenar cada lote simultáneamente.
    Luego fusiona los resultados parciales en un solo hilo al final.
    """
    if len(pedidos) <= 1:
        return pedidos
        
    n = len(pedidos)
    tamaño_lote = n // num_hilos
    
    # Dividir la data en lotes
    lotes = []
    for i in range(num_hilos):
        inicio = i * tamaño_lote
        # El último hilo se lleva el resto
        fin = n if i == num_hilos - 1 else (i + 1) * tamaño_lote
        lotes.append(pedidos[inicio:fin])
        
    # Procesar en paralelo usando ThreadPoolExecutor
    lotes_ordenados = []
    with ThreadPoolExecutor(max_workers=num_hilos) as executor:
        # executor.map mantiene el orden original de los resultados
        resultados = executor.map(procesar_lote, lotes)
        for res in resultados:
            lotes_ordenados.append(res)
            
    # Función auxiliar para fusionar dos listas ordenadas
    def fusionar_dos(lista1, lista2):
        fusion = []
        i = j = 0
        while i < len(lista1) and j < len(lista2):
            if getattr(lista1[i], "urgencia") >= getattr(lista2[j], "urgencia"):
                fusion.append(lista1[i])
                i += 1
            else:
                fusion.append(lista2[j])
                j += 1
        fusion.extend(lista1[i:])
        fusion.extend(lista2[j:])
        return fusion
        
    # Reducción final: fusionar todos los lotes ordenados
    resultado_final = lotes_ordenados[0]
    for k in range(1, len(lotes_ordenados)):
        resultado_final = fusionar_dos(resultado_final, lotes_ordenados[k])
        
    return resultado_final
