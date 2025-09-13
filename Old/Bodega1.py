import heapq

class Cosa:  # Clase genérica para el producto
    def __init__(self, nom, dias, turno):
        self.nom = nom          # Nombre corto
        self.dias = dias        # Días hasta vencer
        self.turno = turno      # Orden de llegada

    def __lt__(self, otro):
        # Compara por días, si empatan, por turno
        if self.dias == otro.dias:
            return self.turno < otro.turno
        return self.dias < otro.dias

# Lista para guardar cosas
monton = []
contador = 0  # Para saber quién llegó primero

def meter(nom, dias):
    global contador
    contador += 1
    heapq.heappush(monton, Cosa(nom, dias, contador))

# --- Ejemplo de uso ---
meter("Leche A", 2)
meter("Yogur B", 1)
meter("Carne C", 3)
meter("Leche D", 2)
meter("Yogur E", 1)

print("Sacando cosas del montón:")
salieron = []
while monton:
    cosa = heapq.heappop(monton)
    salieron.append(cosa.nom)
    print(f"- {cosa.nom} (vence en {cosa.dias} días)")

print("\nTotal salido:", salieron)