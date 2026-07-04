import math

def knapsack_01(capacidad, pedidos):
    """
    Algoritmo de Programación Dinámica para el Problema de la Mochila 0/1.
    capacidad: float o int (capacidad máxima del vehículo).
    pedidos: lista de objetos Pedido (con .peso y .urgencia).
    Retorna (valor_maximo, lista_de_pedidos_seleccionados)
    """
    # Convertimos capacidad y pesos a enteros para la matriz
    W = int(capacidad)
    n = len(pedidos)
    
    pesos = [int(math.ceil(p.peso)) for p in pedidos]
    valores = [p.urgencia for p in pedidos]
    
    # Matriz K[n+1][W+1]
    K = [[0 for x in range(W + 1)] for x in range(n + 1)]
    
    # Construir tabla K[][]
    for i in range(n + 1):
        for w in range(W + 1):
            if i == 0 or w == 0:
                K[i][w] = 0
            elif pesos[i-1] <= w:
                K[i][w] = max(valores[i-1] + K[i-1][w-pesos[i-1]], K[i-1][w])
            else:
                K[i][w] = K[i-1][w]
                
    # Reconstruir la solución
    res = K[n][W]
    valor_maximo = res
    w = W
    seleccionados = []
    
    for i in range(n, 0, -1):
        if res <= 0:
            break
        # Si el valor viene de la celda de arriba, no se incluyó el elemento i-1
        if res == K[i - 1][w]:
            continue
        else:
            # Este ítem se incluyó
            seleccionados.append(pedidos[i - 1])
            res = res - valores[i - 1]
            w = w - pesos[i - 1]
            
    return valor_maximo, seleccionados
