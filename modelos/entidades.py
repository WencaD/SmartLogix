# Sesión 2: Tipos, Registros, Cadenas de caracteres

class Cliente:
    def __init__(self, id_cliente: int, nombre: str, direccion: str, zona: int):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.direccion = direccion
        self.zona = zona # 0 a N para el mapa de grafos

    def __str__(self):
        return f"{self.nombre} - Zona {self.zona}"

class Pedido:
    def __init__(self, id_pedido: int, id_cliente: int, peso: float, urgencia: int):
        """
        urgencia: 1 (Baja) a 5 (Crítica)
        peso: en kg (para el problema de la mochila)
        """
        self.id_pedido = id_pedido
        self.id_cliente = id_cliente
        self.peso = peso
        self.urgencia = urgencia
        self.estado = "Pendiente" # Pendiente, En Ruta, Entregado

    def __str__(self):
        return f"Pedido {self.id_pedido}: Peso={self.peso}kg, Urgencia={self.urgencia}, Estado={self.estado}"

class Vehiculo:
    def __init__(self, id_vehiculo: int, capacidad_maxima: float):
        self.id_vehiculo = id_vehiculo
        self.capacidad_maxima = capacidad_maxima # Para problema de mochila
        self.carga_actual = 0.0
        self.pedidos_asignados = []

    def puede_cargar(self, pedido: Pedido) -> bool:
        return (self.carga_actual + pedido.peso) <= self.capacidad_maxima

    def asignar_pedido(self, pedido: Pedido):
        if self.puede_cargar(pedido):
            self.pedidos_asignados.append(pedido)
            self.carga_actual += pedido.peso
            pedido.estado = "En Ruta"
            return True
        return False
