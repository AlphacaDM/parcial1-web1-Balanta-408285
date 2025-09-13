import random
from typing import List
from tabulate import tabulate

def generar_matriz(filas: int, columnas: int) -> List[List[int]]:
    
    # Aqui se genera una matriz random del 1 al 10
    
    return [[random.randint(1, 10) for _ in range(columnas)] for _ in range(filas)]

def multiplicar_matrices(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    
    # Aqui se multiplica la matriz A por la matriz B
    
    filas_A = len(A)
    columnas_A = len(A[0]) if A else 0
    filas_B = len(B)
    columnas_B = len(B[0]) if B else 0
    
    if columnas_A != filas_B:
        raise ValueError("El número de columnas de la primera matriz debe ser igual al número de filas de la segunda matriz.")
    
    # Aqui se inicializa la matriz resultado con ceros
    
    resultado = [[0 for _ in range(columnas_B)] for _ in range(filas_A)]
    
    # Aqui se multiplican las matrices, donde el usuario esta limitado a la condicion de que la matriz A tenga filas iguales a columnas de B

    for i in range(filas_A):
        for j in range(columnas_B):
            for k in range(columnas_A):
                resultado[i][j] += A[i][k] * B[k][j]
    
    return resultado

def main():
   
    # Aqui se solicitan los datos de las matrices al usuario
    
    filas_A = int(input("Ingrese el número de filas de la primera matriz: "))
    columnas_A = int(input("Ingrese el número de columnas de la primera matriz: "))
    filas_B = columnas_A  
    columnas_B = int(input("Ingrese el número de columnas de la segunda matriz: "))
    
    # Genera matrices aleatorias
   
    A = generar_matriz(filas_A, columnas_A)
    B = generar_matriz(filas_B, columnas_B)
    
    # Multiplica las matrices
    
    resultado = multiplicar_matrices(A, B)
    
    # Aqui se imprime las matrices
    
    print("\nMatriz A:")
    print(tabulate(A, tablefmt="grid"))
    print("\nMatriz B:")
    print(tabulate(B, tablefmt="grid"))
    print("\nMatriz Resultado:")
    print(tabulate(resultado, tablefmt="grid"))

if __name__ == "__main__":
    main()
