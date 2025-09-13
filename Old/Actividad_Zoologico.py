class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad} años")

    def comer(self):
        print(f"{self.nombre} está comiendo.")

    def dormir(self):
        print(f"{self.nombre} está durmiendo.")

class Leon(Animal):
    def __init__(self, nombre, edad, tamaño_melena):
        super().__init__(nombre, edad)  
        self.tamaño_melena = tamaño_melena

    def comer(self):
        print(f"{self.nombre} el león está comiendo carne.")

    def rugir(self):
        print(f"{self.nombre} el león está rugiendo: Muajajajajaja!")

class Elefante(Animal):
    def __init__(self, nombre, edad, tamaño_trompa):
        super().__init__(nombre, edad)  
        self.tamaño_trompa = tamaño_trompa

    def comer(self):
        print(f"{self.nombre} el elefante está comiendo hierba magica")

    def trompetear(self):
        print(f"{self.nombre} el elefante está haciendo un sonido: Turururu Tututututu!")


leon = Leon("Mufasa", 5, "Grande")
elefante = Elefante("Dumbo", 10, "Larga")
    
leon.mostrar_informacion()
elefante.mostrar_informacion()
    
leon.comer()
elefante.comer()
    
leon.dormir()
elefante.dormir()

leon.rugir()
elefante.trompetear()

