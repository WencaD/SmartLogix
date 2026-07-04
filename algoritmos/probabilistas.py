import random

def simulacion_monte_carlo(probabilidad_falla, num_simulaciones, paquetes_por_dia=50):
    """
    Algoritmo Aleatorio / Probabilista (Monte Carlo)
    Simula la probabilidad de que al menos una entrega falle en un día, 
    dada una probabilidad base de fallo por paquete.
    """
    dias_con_falla = 0

    for _ in range(num_simulaciones):
        # Simular un día de entregas
        falla_en_dia = False
        for _ in range(paquetes_por_dia):
            # random.random() devuelve flotante entre 0.0 y 1.0
            if random.random() < probabilidad_falla:
                falla_en_dia = True
                break # Con un fallo es suficiente para marcar el día
                
        if falla_en_dia:
            dias_con_falla += 1
            
    prob_final = (dias_con_falla / num_simulaciones) * 100
    return prob_final
