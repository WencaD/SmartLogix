import math

def calcular_distancia(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def ruta_vecino_mas_cercano(almacen, puntos_entrega):
    """
    Algoritmo Voraz (Greedy): Vecino más cercano.
    almacen: tuple (x, y)
    puntos_entrega: dict {id_pedido: (x, y)}
    Retorna la ruta y la distancia total.
    """
    ruta = []
    distancia_total = 0.0
    
    punto_actual = almacen
    pendientes = dict(puntos_entrega) # Copia
    
    while pendientes:
        id_mas_cercano = None
        dist_minima = float('inf')
        
        # Voraz: tomar siempre el punto disponible más cercano
        for pid, coord in pendientes.items():
            d = calcular_distancia(punto_actual, coord)
            if d < dist_minima:
                dist_minima = d
                id_mas_cercano = pid
                
        # Movemos al punto encontrado
        ruta.append(id_mas_cercano)
        distancia_total += dist_minima
        punto_actual = pendientes.pop(id_mas_cercano)
        
    # Volver al almacén
    distancia_total += calcular_distancia(punto_actual, almacen)
    
    return ruta, distancia_total
