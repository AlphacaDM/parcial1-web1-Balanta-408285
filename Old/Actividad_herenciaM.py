class A():
    def imprimir(self):
        print("Soy A")
class B(A):
    def imprimir(self):
        print("Soy B")
class C(A):
    def imprimir(self):
        print("Soy C")
class D(B,C):
    def imprimir(self):
        print("Soy D") 

