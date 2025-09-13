import heapq

class Producto:
    def __init__(self, nombre, vencimiento, O_llegada):
        self.nombre = nombre
        self.vencimiento = vencimiento
        self.O_llegada = O_llegada

    def __lt__(self, otro):
        if self.vencimiento == otro.vencimiento:
            return self.O_llegada < otro.O_llegada
        return self.vencimiento < otro.vencimiento

bodega = []
O_contador = 0 


def agregar_producto(nombre, vencimiento):
    global O_contador 
    O_contador += 1
    producto = Producto(nombre, vencimiento, O_contador)
    heapq.heappush(bodega, producto) 

agregar_producto("Leche A", 2)
agregar_producto("Yogur B", 1)
agregar_producto("Carne C", 3)
agregar_producto("Leche D", 2) 
agregar_producto("Yogur E", 1) 

print("Productos en la bodega:")
for producto in bodega:
    print(f"- {producto.nombre} (Vence: {producto.vencimiento}, Llegó: {producto.O_llegada})")
print("-" * 30)

productos_salientes = []

while bodega:
    producto_a_sacar = heapq.heappop(bodega)
    print(f"Sacando de la bodega: {producto_a_sacar.nombre} (Vence: {producto_a_sacar.vencimiento})")
    productos_salientes.append(producto_a_sacar.nombre) 

print("-" * 30)
print("Productos que salieron de la bodega:")
print(productos_salientes)