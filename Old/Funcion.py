class Persona():
    
    #Constructor
    def _init_(self, nombre, edad, altura):
        self.nombre = nombre
        self.edad = edad
        self.altura = altura
    
    #Métodos
    def saludar(self):
        print(f"{self.nombre} está saludando")

    def mostrarInformacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Altura: {self.altura} m")  

#Main

nombre= input("Digite su nombre: ")
edad=input("Digite su edad: ")
altura= input("Digite su altura en m: ")

Persona1 = Persona(nombre,edad,altura)
Persona2 = Persona("Sebastian",18,1.65)

print(Persona1.nombre)
print(Persona2.nombre)
Persona1.mostrarInformacion()
Persona2.saludar()