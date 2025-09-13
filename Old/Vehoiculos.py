class Motor:
    def __init__(self, potencia):
        self._potencia = potencia

    @property
    def potencia(self):
        return self._potencia

    @potencia.setter
    def potencia(self, nueva_potencia):
            self._potencia = nueva_potencia

class Chasis:
    def __init__(self, tipo_chasis):
        self._tipo_chasis = tipo_chasis

    @property
    def tipo_chasis(self):
        return self._tipo_chasis

    @tipo_chasis.setter
    def tipo_chasis(self, nuevo_tipo):
        self._tipo_chasis = nuevo_tipo

class Vehiculo(Motor, Chasis):
    def __init__(self, potencia, tipo_chasis, marca):
        Motor.__init__(self, potencia)
        Chasis.__init__(self, tipo_chasis)
        self._marca = marca

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, nueva_marca):
        self._marca = nueva_marca
        
   
    
    
potencia = int(input("Ingrese la potencia del vehículo (en HP): "))  
tipo_chasis = input("Ingrese el tipo de chasis (ejemplo: sedán, SUV): ")
marca = input("Ingrese la marca del vehículo: ")



v = Vehiculo(potencia, tipo_chasis, marca)

print(f"La marca del vehículo es {v.marca}")
print(f"El tipo de chasis es {v.tipo_chasis}")
print(f"La potencia del vehículo es {v.potencia}")

v._marca = "toyota8"
print(f"La marca del vehículo es {v.marca}")
print(f"El tipo de chasis es {v.tipo_chasis}")
print(f"La potencia del vehículo es {v.potencia}")

