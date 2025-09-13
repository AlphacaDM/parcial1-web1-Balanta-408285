#Conjuntos
conjunto_a={1,2,3,4}
conjunto_b={3,4,5,6}
conjunto_c={1,2}

#subconjunto
if conjunto_c.issubset(conjunto_a):
    print("Conjunto C es un subconjunto de Conjunto A")
else:
    print("Conjunto C no es un subconjunto de Conjunto A")

#superconjunto
if conjunto_a.issuperset(conjunto_c):
    print("Conjunto A es un superconjunto de Conjunto C")
else:
    print("Conjunto A no es un superconjunto de Conjunto C")

#union
conjunto_union=conjunto_a.union(conjunto_b)
print(conjunto_union)

#intersection
conjunto_inter=conjunto_a.intersection(conjunto_b)
print(conjunto_inter)

if 7 in conjunto_a:
    print("7 esta en el conjunto")
else:
    print("7 no esta en el conjunto")

union= conjunto_a | conjunto_b
print(f"Union: {union}")

intersection= conjunto_a & conjunto_b
print(intersection)

#diferencia
dif=conjunto_a-conjunto_b
print(dif)

#diferencia simetrica
dif_sim=conjunto_a.symmetric_difference
print(dif_sim)

#funcion
def suma(a,b):
    return a+b

suma(2,3)

    #matrices
A = [[0,2,-1],[-1,3,2],[7,4,-6]]
B = [[2,4,10],[-8,-1,2]]
C = [[1,2,-1],[3,1,1]]

import numpy as np

#Convertir las listas en arreglos numpy
A = np.array(A)
B = np.array(B)
C = np.array(C)

#Multiplicacion matricial
BA = np.dot(B,A)
print(BA)

Resultado = np.dot(2,C)
print(Resultado)

#Matriz de identidad
I = np.identity(3)
print(I)

#Tanspuesta
print(A)

#Suma y resta de matrices
A = [[1,2,3],[4,5,6],[7,8,9]]
B = [[1,2,3],[4,5,6],[7,8,9]]

C = np.add(A,B)
print(C)
D = np.subtract(A,B)
print(D)
E = np.multiply(A,B)
print(E)
F = np.divide(A,B)
print(F)    

