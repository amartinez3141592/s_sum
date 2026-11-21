import math
import numpy as np
import sympy as sp


def obtener_letras(Z, pertenece):
    L = []
    for i in range(len(Z)):
        if pertenece[i] == 1:
            L.append(Z[i][0])
    return []

def obtener_suma(Z, pertenece):
    suma = 0
    for i in range(len(Z)):
        if pertenece[i] == 1:
            suma += Z[i][1]
    return suma

def numero_a_binario(numero, bits_usados):
    l = [int(bit) for bit in f"{numero:b}"]
    l.reverse()
    while len(l) < bits_usados:
        l.append(0)
    return l

def obtener_suma_de_valores_en_el_indice(Z, indice):
    # indice = int(random.uniform(0, 2**len(tabla)))
    pertenece = numero_a_binario(indice, int(len(Z)))
    print("#SECRETO: variable local")
    print("indice", indice)
    print("pertenece", pertenece)
    L = obtener_letras(Z, pertenece)
    print('elecciones: ', L)
    suma = obtener_suma(Z, pertenece)
    print('suma: ', suma)
    print("#SECRETO")
    return suma

def main(Z, suma_objetivo):
    if suma_objetivo == 0: return []
    bits_totales = len(bin(suma_objetivo))+1
    print(bits_totales)
    
    Z_bin = [(e[0], numero_a_binario(e[1],bits_totales)) for e in Z if e[1] <= suma_objetivo]
    
    print('Z_bin:', Z_bin)
    A_0 = [e[1] for e in Z_bin]
    A = np.matrix(A_0).T
    print('A', A)

    suma_objetivo_bin = numero_a_binario(suma_objetivo, bits_totales)
    suma_objetivo_bin.reverse()
    print('suma_objetivo:', suma_objetivo_bin)
    print('suma_objetivo:', suma_objetivo)

    objetivo_bin = np.matrix(suma_objetivo_bin).T
    print('res_bin:', objetivo_bin)
    print('res_bin:', suma_objetivo)
    
    solucion, residuos, rango, s = np.linalg.lstsq(A, objetivo_bin, rcond=None)
    print(solucion, residuos, rango, s)
    A_t = A.T 
    print('At', A_t)
    
    A_t_dot_A = A_t.dot(A)
    print('A_t_dot_A', A_t_dot_A)

    # A_t_dot_A_inv = np.linalg.inv(A_t_dot_A)
    A_t_dot_A_inv = A_t_dot_A.T
    print('A_t_dot_A_inv', A_t_dot_A_inv)
    A_t_dot_A_inv__A_t = A_t_dot_A_inv.dot(A_t)
    print('A_t_dot_A_inv_A_t', A_t_dot_A_inv__A_t)

    S = A_t_dot_A_inv__A_t.dot(objetivo_bin)
    print(S.T)
    return []

Z = [
    ("A", 1),
    ("B", 3),
    ("C", 4),
    ("D", 6),
    ("E", 10),
    # ("E", 65),
    # ("F", 25),
]
print('Z:',Z)
j=1
while j < 2**len(Z): 
    suma_objetivo = obtener_suma_de_valores_en_el_indice(Z, j)
    suma_objetivo = 14
    print("==")
    print("COMIENZO")
    print("==")

    sol = main(Z, suma_objetivo)

    print("Solucion estimada: ", sol, sum([l[1] for l in sol]))

    if sum([l[1] for l in sol]) != suma_objetivo:
        print("error")
        break

    j = j + 1