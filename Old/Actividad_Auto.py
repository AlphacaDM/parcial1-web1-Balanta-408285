class Automovil:
    def __init__(self, marca, modelo, motor, tipo_combustible, numero_puertas, cantidad_asientos, velocidad_maxima, color):
        self.marca = marca
        self.modelo = modelo
        self.motor = motor
        self.tipo_combustible = tipo_combustible
        self.numero_puertas = numero_puertas
        self.cantidad_asientos = cantidad_asientos
        self.velocidad_maxima = velocidad_maxima
        self.color = color
        self.velocidad_actual = 0  

    # Método para imprimir los valores de los atributos
    def mostrar_atributos(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Motor: {self.motor} L")
        print(f"Tipo de Combustible: {self.tipo_combustible}")
        print(f"Número de Puertas: {self.numero_puertas}")
        print(f"Asientos: {self.cantidad_asientos}")
        print(f"Velocidad Máxima: {self.velocidad_maxima} km/h")
        print(f"Color: {self.color}")
        print(f"Velocidad Actual: {self.velocidad_actual} km/h")

    # acelerar, desacelerar y frenar
    def acelerar(self, incremento):
        if self.velocidad_actual + incremento > self.velocidad_maxima:
            print("No se puede acelerar más allá de la velocidad máxima, no sea weba")
        else:
            self.velocidad_actual = self.velocidad_actual + incremento
            print(f"La carcaza ha acelerado a {self.velocidad_actual} km/h")
    
    def desacelerar(self, decremento):
        if self.velocidad_actual - decremento < 0:
            print("¿Como vas a desacelerar hacia atras?, pendejo")
        else:
            self.velocidad_actual = self.velocidad_actual - decremento
            print(f"La carcaza ha desacelerado a {self.velocidad_actual} km/h.")
    
    def frenar(self):
        self.velocidad_actual = 0
        print("La carcaza ha frenado")

    # calcular el tiempo de llegada
    def calcular_tiempo_llegada(self, distancia):
        if self.velocidad_actual == 0:
            print("La carcaza está detenida")
            return None
        else:
            tiempo = distancia / self.velocidad_actual
            print(f"El tiempo estimado de llegada es: ")
            return tiempo

# El main
def main():
    
    auto = Automovil("Toyota", 2021, 1.8, "gasolina corriente", 4, 5, 180, "Morado")
    
    auto.mostrar_atributos()
    
    auto.acelerar(100)
    
    auto.desacelerar(20)
    
    auto.acelerar(50)
    
    auto.frenar()
    
    auto.acelerar(50)

if __name__ == "__main__":
    main()
