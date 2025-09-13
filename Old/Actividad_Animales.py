class Mascota():
    def _init_(self,nombre,edad,color):
        self.nombre= nombre
        self.edad=edad
        self.color=color
    
    def saludar():
        print("La mascota está sacando la lengua")

class Perro(Mascota):
    def _init_(self, nombre, edad, color, peso, muerde):
        super()._init_(nombre, edad, color)
        self.peso= peso
        self.muerde = muerde
    
    def sonido(self):
        print("Guau Guau!!")

class Gato(Mascota):
    def _init_(self, nombre, edad, color, altura_salto, longitud_salto):
        super()._init_(nombre, edad, color)
        self.altura_salto= altura_salto
        self.longitud_salto = longitud_salto
    
    def sonido(self):
        print('Miau Miau!!')

class Perro_Grande(Perro):
    pass

class Perro_Mediano(Perro):
    pass

class Perro_Pequeño(Perro):
    pass

class Pastor_Alemán(Perro_Grande):
    pass

class Doberman(Perro_Grande):
    pass

class Rotweiller(Perro_Grande):
    pass

class Collie(Perro_Mediano):
    pass

class Dalmata(Perro_Mediano):
    pass

class Bulldog(Perro_Mediano):
    pass

class Galgo(Perro_Mediano):
    pass

class Sabueso(Perro_Mediano):
    pass

class Caniche(Perro_Pequeño):
    pass

class Yorkshire_terrier(Perro_Pequeño):
    pass

class Schnauzer(Perro_Pequeño):
    pass

class Chihuahua(Perro_Pequeño):
    pass

class Gato_sin_pelo(Gato):
    pass

class Gato_pelo_largo(Gato):
    pass

class Gato_pelo_corto(Gato):
    pass

class Esfinge(Gato_sin_pelo):
    pass

class Elfo(Gato_sin_pelo):
    pass

class Donskoy(Gato_sin_pelo):
    pass

class Angora(Gato_pelo_largo):
    pass

class Himalayo(Gato_pelo_largo):
    pass

class Balinés(Gato_pelo_largo):
    pass

class Somalí(Gato_pelo_largo):
    pass

class Azul_ruso(Gato_pelo_corto):
    pass

class Británico(Gato_pelo_corto):
    pass

class Manx(Gato_pelo_corto):
    pass

class Devon_rex(Gato_pelo_corto):
    pass

#funcion
def sonido(animal):
    animal.sonido()

gato1=Esfinge("Michi",2,"gris",50,80)
perro1=Pastor_Alemán("Toby",2,"verde",12,True)

gato1.sonido()