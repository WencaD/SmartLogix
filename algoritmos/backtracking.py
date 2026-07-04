import math

def calcular_distancia(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def tsp_backtracking(almacen, puntos_dict):
    """
    Resuelve el Problema del Viajante de Comercio (TSP) usando Backtracking.
    Retorna la mejor ruta y la distancia mínima.
    ¡Advertencia! O(N!) - Usar solo para N pequeño (ej. <= 10)
    """
    nodos = list(puntos_dict.keys())
    mejor_distancia = float('inf')
    mejor_ruta = []
    
    # Memoización simple de distancias para no recalcular
    dist_matrix = {}
    todos_los_nodos = ['ALMACEN'] + nodos
    puntos_completos = {'ALMACEN': almacen}
    puntos_completos.update(puntos_dict)
    
    for n1 in todos_los_nodos:
        dist_matrix[n1] = {}
        for n2 in todos_los_nodos:
            dist_matrix[n1][n2] = calcular_distancia(puntos_completos[n1], puntos_completos[n2])

    def resolver(nodo_actual, visitados, distancia_actual, ruta_actual):
        nonlocal mejor_distancia, mejor_ruta
        
        # Poda (Pruning): Si la distancia actual ya es peor que la mejor encontrada, abortamos esta rama
        if distancia_actual >= mejor_distancia:
            return
            
        # Caso base: todos los nodos visitados
        if len(visitados) == len(nodos):
            # Sumar distancia de regreso al almacén
            dist_final = distancia_actual + dist_matrix[nodo_actual]['ALMACEN']
            if dist_final < mejor_distancia:
                mejor_distancia = dist_final
                mejor_ruta = list(ruta_actual)
            return
            
        # Explorar vecinos no visitados
        for vecino in nodos:
            if vecino not in visitados:
                visitados.add(vecino)
                ruta_actual.append(vecino)
                dist = dist_matrix[nodo_actual][vecino]
                
                resolver(vecino, visitados, distancia_actual + dist, ruta_actual)
                
                # Backtrack
                ruta_actual.pop()
                visitados.remove(vecino)

    resolver('ALMACEN', set(), 0.0, [])
    
    return mejor_ruta, mejor_distancia
