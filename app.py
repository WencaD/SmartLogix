import sys
import os
import time
import random
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

# Importar modelos y algoritmos
from modelos.entidades import Pedido
from algoritmos.ordenacion import comparar_tiempos, merge_sort
from algoritmos.voraces import ruta_vecino_mas_cercano
from algoritmos.backtracking import tsp_backtracking
from algoritmos.dinamica import knapsack_01
from algoritmos.grafos import generar_grafo_ciudad, dijkstra_ruta
from algoritmos.probabilistas import simulacion_monte_carlo
from algoritmos.paralelos import merge_sort_paralelo

app = Flask(__name__)

# Simulación de base de datos en memoria
pedidos_db = [
    {"id": 1, "cliente": "Empresa Alfa", "peso": 45.5, "urgencia": 8},
    {"id": 2, "cliente": "Distribuidora Beta", "peso": 12.0, "urgencia": 4},
    {"id": 3, "cliente": "Logística Gamma", "peso": 150.0, "urgencia": 10},
    {"id": 4, "cliente": "Tienda Delta", "peso": 5.5, "urgencia": 2},
    {"id": 5, "cliente": "Supermercado Epsilon", "peso": 25.0, "urgencia": 6}
]
siguiente_id = 6

@app.route('/')
def index():
    total = len(pedidos_db)
    
    if total > 0:
        peso_total = sum(p['peso'] for p in pedidos_db)
        urgencia_prom = sum(p['urgencia'] for p in pedidos_db) / total
        alta = sum(1 for p in pedidos_db if p['urgencia'] >= 8)
        media = sum(1 for p in pedidos_db if 4 <= p['urgencia'] < 8)
        baja = sum(1 for p in pedidos_db if p['urgencia'] < 4)
    else:
        peso_total = 0
        urgencia_prom = 0
        alta = 0
        media = 0
        baja = 0
        
    stats = {
        'total': total,
        'peso_total': round(peso_total, 2) if peso_total else 0,
        'urgencia_prom': round(urgencia_prom, 1) if urgencia_prom else 0,
        'alta': alta,
        'media': media,
        'baja': baja,
        'pct_alta': int((alta/total)*100) if total > 0 else 0,
        'pct_media': int((media/total)*100) if total > 0 else 0,
        'pct_baja': int((baja/total)*100) if total > 0 else 0,
    }
    return render_template('index.html', stats=stats)

# Rutas CRUD de pedidos
@app.route('/crud')
def crud_index():
    return render_template('crud.html', pedidos=pedidos_db)

@app.route('/crud/crear', methods=['POST'])
def crud_crear():
    global siguiente_id
    cliente = request.form['cliente']
    peso = float(request.form['peso'])
    urgencia = int(request.form['urgencia'])
    
    pedidos_db.append({
        "id": siguiente_id,
        "cliente": cliente,
        "peso": peso,
        "urgencia": urgencia
    })
    siguiente_id += 1
    
    return redirect(url_for('crud_index'))

@app.route('/crud/eliminar/<int:id>', methods=['POST'])
def crud_eliminar(id):
    global pedidos_db
    pedidos_db = [p for p in pedidos_db if p['id'] != id]
    return redirect(url_for('crud_index'))

@app.route('/crud/editar/<int:id>', methods=['POST'])
def crud_editar(id):
    cliente = request.form['cliente']
    peso = float(request.form['peso'])
    urgencia = int(request.form['urgencia'])
    
    for p in pedidos_db:
        if p['id'] == id:
            p['cliente'] = cliente
            p['peso'] = peso
            p['urgencia'] = urgencia
            break
            
    return redirect(url_for('crud_index'))

# Rutas de algoritmos
@app.route('/ordenacion', methods=['GET', 'POST'])
def ordenacion():
    resultado = None
    if request.method == 'POST':
        atributo = request.form.get('atributo', 'urgencia')
        
        # Cargar pedidos desde la BD
        pedidos = [Pedido(p['id'], p['cliente'], p['peso'], p['urgencia']) for p in pedidos_db]
        if len(pedidos) == 0:
            pedidos = [Pedido(1, "Vacio", 1.0, 1)] 
            
        tiempos, ordenados = comparar_tiempos(pedidos, atributo)
        resultado = {
            'cantidad': len(pedidos),
            'atributo': atributo,
            'tiempos': tiempos,
            'top5': ordenados[:5]
        }
    return render_template('ordenacion.html', resultado=resultado)

@app.route('/voraces', methods=['GET', 'POST'])
def voraces():
    resultado = None
    if request.method == 'POST':
        almacen = (0, 0)
        
        # Obtener clientes desde la BD
        puntos = {}
        for p in pedidos_db:
            random.seed(p['id']) 
            puntos[p['cliente']] = (random.randint(-100, 100), random.randint(-100, 100))
        random.seed()
            
        if len(puntos) == 0:
            puntos = {"Sin pedidos": (10, 10)}
            
        start = time.perf_counter()
        ruta, distancia = ruta_vecino_mas_cercano(almacen, puntos)
        tiempo_ms = (time.perf_counter() - start) * 1000
        
        ruta_lista = ["Almacén"] + ruta + ["Almacén"]
        resultado = {
            'cantidad': len(puntos),
            'tiempo': tiempo_ms,
            'distancia': distancia,
            'ruta': " ➔ ".join(ruta_lista),
            'ruta_lista': ruta_lista
        }
    return render_template('voraces.html', resultado=resultado)

@app.route('/backtracking', methods=['GET', 'POST'])
def backtracking():
    resultado = None
    if request.method == 'POST':
        almacen = (0, 0)
        
        # Obtener clientes desde la BD
        puntos = {}
        for p in pedidos_db:
            random.seed(p['id'])
            puntos[p['cliente']] = (random.randint(-50, 50), random.randint(-50, 50))
        random.seed()
        
        if len(puntos) == 0:
            puntos = {"Sin pedidos": (10, 10)}
            
        # Límite de seguridad para evitar colapso (O(n!))
        puntos_procesar = {k: puntos[k] for k in list(puntos.keys())[:10]}
        
        start = time.perf_counter()
        ruta, distancia = tsp_backtracking(almacen, puntos_procesar)
        tiempo_ms = (time.perf_counter() - start) * 1000
        
        ruta_lista = ["Almacén"] + ruta + ["Almacén"]
        resultado = {
            'cantidad': len(puntos_procesar),
            'tiempo': tiempo_ms,
            'distancia': distancia,
            'ruta': " ➔ ".join(ruta_lista),
            'ruta_lista': ruta_lista
        }
    return render_template('backtracking.html', resultado=resultado)

@app.route('/mochila', methods=['GET', 'POST'])
def mochila():
    resultado = None
    if request.method == 'POST':
        capacidad = int(request.form.get('capacidad', 150))
        
        # Cargar pedidos desde la BD
        pedidos = [Pedido(p['id'], p['cliente'], p['peso'], p['urgencia']) for p in pedidos_db]
        if len(pedidos) == 0:
            pedidos = [Pedido(1, "Vacio", 1.0, 1)]
            
        start = time.perf_counter()
        valor_max, seleccionados = knapsack_01(capacidad, pedidos)
        tiempo_ms = (time.perf_counter() - start) * 1000
        peso_usado = sum(int(p.peso) for p in seleccionados)
        
        resultado = {
            'capacidad': capacidad,
            'tiempo': tiempo_ms,
            'valor_max': valor_max,
            'peso_usado': peso_usado,
            'seleccionados': seleccionados
        }
    return render_template('mochila.html', resultado=resultado)

@app.route('/grafos', methods=['GET', 'POST'])
def grafos():
    grafo = generar_grafo_ciudad(pedidos_db)
    nodos = list(grafo.keys())
    resultado = None
    if request.method == 'POST':
        origen = request.form.get('origen')
        destino = request.form.get('destino')
        
        start = time.perf_counter()
        ruta, costo = dijkstra_ruta(grafo, origen, destino)
        tiempo_ms = (time.perf_counter() - start) * 1000
        
        resultado = {
            'origen': origen,
            'destino': destino,
            'tiempo': tiempo_ms,
            'costo': costo,
            'ruta': " ➔ ".join(ruta) if ruta else "No hay ruta",
            'ruta_lista': ruta
        }
    return render_template('grafos.html', nodos=nodos, grafo=grafo, resultado=resultado)

@app.route('/probabilistas', methods=['GET', 'POST'])
def probabilistas():
    resultado = None
    if request.method == 'POST':
        prob = float(request.form.get('prob', 2.0))
        
        start = time.perf_counter()
        
        # Usar el volumen actual de pedidos como tamaño de muestra
        paquetes_diarios = len(pedidos_db)
        if paquetes_diarios == 0:
            paquetes_diarios = 1
            
        riesgo = simulacion_monte_carlo(prob / 100.0, 10000, paquetes_diarios)
        tiempo_ms = (time.perf_counter() - start) * 1000
        
        resultado = {
            'prob_ingresada': prob,
            'tiempo': tiempo_ms,
            'riesgo': riesgo,
            'paquetes': paquetes_diarios
        }
    return render_template('probabilistas.html', resultado=resultado)

@app.route('/paralelos', methods=['GET', 'POST'])
def paralelos():
    resultado = None
    if request.method == 'POST':
        cantidad = int(request.form.get('cantidad', 50000))
        
        # Cargar pedidos base para la simulación
        pedidos_base = [Pedido(p['id'], p['cliente'], p['peso'], p['urgencia']) for p in pedidos_db]
        if len(pedidos_base) == 0:
            pedidos_base = [Pedido(1, "Vacio", 1.0, 1)]
            
        if cantidad > len(pedidos_base):
            ratio = (cantidad // len(pedidos_base)) + 1
            pedidos_test = (pedidos_base * ratio)[:cantidad]
        else:
            pedidos_test = pedidos_base[:cantidad]
        
        c1 = pedidos_test.copy()
        c2 = pedidos_test.copy()
        
        start = time.perf_counter()
        merge_sort(c1, "urgencia")
        t_sec = (time.perf_counter() - start) * 1000
        
        start = time.perf_counter()
        merge_sort_paralelo(c2, num_hilos=4)
        t_par = (time.perf_counter() - start) * 1000
        
        mejora = 0
        if t_par < t_sec and t_sec > 0:
            mejora = ((t_sec - t_par) / t_sec) * 100
            
        resultado = {
            'cantidad': cantidad,
            't_sec': t_sec,
            't_par': t_par,
            'mejora': mejora
        }
    return render_template('paralelos.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
