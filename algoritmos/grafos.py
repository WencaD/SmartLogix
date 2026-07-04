import heapq

import random

def generar_grafo_ciudad(pedidos_db):
    """
    Genera un grafo (red de distribución) usando los clientes actuales 
    de la Base de Datos y el Almacén Principal.
    """
    if not pedidos_db:
        return {'Almacén Principal': {}}
        
    # Nodos de la red
    nodos = ['Almacén Principal'] + [p['cliente'] for p in pedidos_db]
    grafo = {nodo: {} for nodo in nodos}
    
    # Generar conexiones pseudo-aleatorias consistentes basadas en los nombres
    for i, nodo in enumerate(nodos):
        random.seed(nodo) # Semilla para que el grafo sea igual mientras no cambien los clientes
        
        # Conectamos con hasta 3 otros puntos para hacer una red realista
        num_conexiones = min(3, len(nodos) - 1)
        if num_conexiones <= 0:
            continue
            
        posibles = [n for n in nodos if n != nodo]
        vecinos = random.sample(posibles, num_conexiones)
        
        for v in vecinos:
            # Añadir conexión bi-direccional si no existe
            if v not in grafo[nodo]:
                peso = random.randint(3, 25) # minutos de viaje
                grafo[nodo][v] = peso
                grafo[v][nodo] = peso
                
    random.seed() # Restaurar semilla
    return grafo

def dijkstra_ruta(grafo, origen, destino):
    """
    Implementación del algoritmo de Dijkstra para encontrar la ruta más corta.
    """
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[origen] = 0
    
    # Diccionario para reconstruir el camino
    previos = {nodo: None for nodo in grafo}
    
    # Cola de prioridad: (distancia_acumulada, nodo)
    pq = [(0, origen)]
    
    while pq:
        dist_actual, nodo_actual = heapq.heappop(pq)
        
        # Si encontramos una ruta más larga en la cola, la ignoramos
        if dist_actual > distancias[nodo_actual]:
            continue
            
        # Si llegamos al destino, podemos terminar prematuramente
        if nodo_actual == destino:
            break
            
        for vecino, peso in grafo[nodo_actual].items():
            dist_vecino = dist_actual + peso
            
            if dist_vecino < distancias[vecino]:
                distancias[vecino] = dist_vecino
                previos[vecino] = nodo_actual
                heapq.heappush(pq, (dist_vecino, vecino))
                
    # Reconstruir ruta
    ruta = []
    actual = destino
    while actual is not None:
        ruta.insert(0, actual)
        actual = previos[actual]
        
    if distancias[destino] == float('inf'):
        return [], float('inf')
        
    return ruta, distancias[destino]
