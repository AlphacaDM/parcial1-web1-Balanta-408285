#Clase  (Animal)
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    
    def emitir_sonido(self):
        pass  
    
    def moverse(self):
        pass  

#Clase Volador 
class Volador:
    def volar(self):
        print("Este animal puede volar")

#clase Nadador
class Nadador:
    def nadar(self):
        print("Este animal puede nadar")


#Clase Pajaro (Aqui esta heredado de Animal y Volador)
class Pajaro(Animal, Volador):
    def emitir_sonido(self):
        print("dice: pío pío")
    
    def moverse(self):
        print("se mueve volando.")

#Clase Pato (Este hereda las 3 clases bases)
class Pato(Animal, Volador, Nadador):
    def emitir_sonido(self):
        print("dice: cuac cuac")
    
    def moverse(self):
        print("se mueve volando y nadando.")

# Clase Perro (Aqui hereda de Animal y Nadador)
class Perro(Animal, Nadador):
    def emitir_sonido(self):
        print("dice: guau guau")
    
    def moverse(self):
        print("se mueve corriendo.")

#Main
perro = Perro("Scooby")
perro.emitir_sonido()   
perro.moverse()         
perro.nadar()        

pajaro = Pajaro("Piolin")
pajaro.emitir_sonido()  
pajaro.moverse()        
pajaro.volar()          

pato = Pato("Tio_Rico")
pato.emitir_sonido()   
pato.moverse()         
pato.volar()            
pato.nadar()           

print(Pato.__mro__)
#El MRO de Python en este caso va buscar primero a Pato, luego a Animal y luego a Volador y finalmente a Nadador