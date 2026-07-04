import time

def burbuja(pedidos, atributo="urgencia"):
    n = len(pedidos)
    for i in range(n):
        for j in range(0, n-i-1):
            val1 = getattr(pedidos[j], atributo)
            val2 = getattr(pedidos[j+1], atributo)
            # Ordenar de mayor a menor (Ej: mayor urgencia primero)
            if val1 < val2:
                pedidos[j], pedidos[j+1] = pedidos[j+1], pedidos[j]
    return pedidos

def merge_sort(pedidos, atributo="urgencia"):
    if len(pedidos) > 1:
        mid = len(pedidos) // 2
        L = pedidos[:mid]
        R = pedidos[mid:]

        merge_sort(L, atributo)
        merge_sort(R, atributo)

        i = j = k = 0
        while i < len(L) and j < len(R):
            # Mayor a menor
            if getattr(L[i], atributo) >= getattr(R[j], atributo):
                pedidos[k] = L[i]
                i += 1
            else:
                pedidos[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            pedidos[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            pedidos[k] = R[j]
            j += 1
            k += 1
    return pedidos

def quick_sort(pedidos, atributo="urgencia"):
    if len(pedidos) <= 1:
        return pedidos
    else:
        pivot = pedidos[0]
        # Mayor a menor
        less = [x for x in pedidos[1:] if getattr(x, atributo) <= getattr(pivot, atributo)]
        greater = [x for x in pedidos[1:] if getattr(x, atributo) > getattr(pivot, atributo)]
        return quick_sort(greater, atributo) + [pivot] + quick_sort(less, atributo)

def comparar_tiempos(pedidos_base, atributo="urgencia"):
    """Ejecuta los tres algoritmos y devuelve los tiempos de ejecución."""
    tiempos = {}
    
    # Copias independientes para no ordenar la misma lista 3 veces
    lista1 = pedidos_base.copy()
    lista2 = pedidos_base.copy()
    lista3 = pedidos_base.copy()
    
    start = time.perf_counter()
    burbuja(lista1, atributo)
    tiempos['Burbuja'] = (time.perf_counter() - start) * 1000 # ms
    
    start = time.perf_counter()
    merge_sort(lista2, atributo)
    tiempos['Merge Sort'] = (time.perf_counter() - start) * 1000 # ms
    
    start = time.perf_counter()
    lista3 = quick_sort(lista3, atributo)
    tiempos['Quick Sort'] = (time.perf_counter() - start) * 1000 # ms
    
    return tiempos, lista3 # lista3 está ordenada (QuickSort es rápido)
