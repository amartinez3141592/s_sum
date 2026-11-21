import math
import numpy as np
import sympy as sp
import random
from itertools import product

def espacio_solucion(concatenamiento_para_eliminacion, Z):
    variables = sp.symbols(' '.join([e[0] for e in Z]))
    #  Matriz aumentada en Mod 2 (indeterminada)
    M = sp.Matrix(concatenamiento_para_eliminacion)
    sp.pprint(M)
    print(' '+'  '.join([e[0] for e in Z]))
    print(' '+'  '.join([str(e[1]) for e in Z]))
    print()
    espacio = sp.linsolve(M, variables)
    return espacio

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
    bits_totales = len(bin(suma_objetivo))-2
    print(bits_totales)
    
    Z_seleccion = [(e[0], e[1]) for e in Z if e[1] <= suma_objetivo]
    print('Z_seleccion:', Z_seleccion)
    
    Z_bin = [(e[0], numero_a_binario(e[1],bits_totales)) for e in Z_seleccion]
    print('Z_bin:', Z_bin)
    
    A_0 = [e[1] for e in Z_bin]
    A = np.matrix(A_0).T
    print('A:', A)

    suma_objetivo_bin = numero_a_binario(suma_objetivo, bits_totales)
    # suma_objetivo_bin.reverse()
    print('suma_objetivo:', suma_objetivo_bin)
    print('suma_objetivo:', suma_objetivo)

    objetivo_bin = np.matrix(suma_objetivo_bin).T
    print('objetivo bin:')
    sp.pprint(objetivo_bin)

    print('suma objetivo:', suma_objetivo)
    
    concatenamiento_para_eliminacion = np.concatenate((A, objetivo_bin), axis=1)  # o np.vstack((a, b))

    espacio_sol = espacio_solucion(concatenamiento_para_eliminacion, Z_seleccion)
    print("espacio_sol: ", espacio_sol)
    variables_libres = sorted(espacio_sol.free_symbols, key=lambda s: s.name)

    # variables_libres = espacio.free_symbols
    print("variables_libres: ", variables_libres)

    f_sol = sp.lambdify(variables_libres, espacio_sol, 'numpy')
    # mapear variables_libres a su valor
    variables_libres_con_valor = [e for e in Z_seleccion if sp.Symbol(e[0]) in variables_libres]
    print("variables_libres_con_valor: ", variables_libres_con_valor)
    if len(variables_libres) > 0:
        # Generate all 2^k combinations for the k free variables
        for bits in product([0, 1], repeat=len(variables_libres)):
            free_assignment = dict(zip(variables_libres, bits))
            print(free_assignment, " -> ", list(list(f_sol(*list(bits)))[0]))
            seleccion = list(list(f_sol(*list(bits)))[0])
            print(seleccion)
            palabra = [Z_seleccion[i][0] for i in range(len(seleccion)) if seleccion[i] == 1 ]
            valor_suma = sum([Z_seleccion[i][1] for i in range(len(seleccion)) if seleccion[i] == 1 ])
            print(palabra, valor_suma)
            if valor_suma == suma_objetivo:
                return palabra
    else:
        seleccion = list(list(f_sol(*list(bits)))[0])

    return []

Z = [
    ("A", 1),
    ("B", 3),
    ("C", 4),
    ("D", 6),
    ("E", 10),
    
    # ("F", 23),
    # ("G", 25),
    # ("H", 32),
    # ("I", 42),
    # ("J", 65),
]

# ordeno primero de mas grande al mas chico para decidir primero sobre los mas grandes
Z = sorted(
    Z,
    key=lambda x: x[1],
    reverse=True
)

print('Z:',Z)

print([e[1] for e in Z])
j=1
while j < 2**len(Z): 
    suma_objetivo = obtener_suma_de_valores_en_el_indice(Z, j)
    # suma_objetivo = 75
    # suma_objetivo = 89
    # suma_objetivo = 27
    # suma_objetivo = 14
    print("==")
    print("COMIENZO")
    print("==")

    sol = main(Z, suma_objetivo)

    print("Solucion estimada: ", sol, sum([l[1] for l in Z if l[0] in sol]))

    if sum([l[1] for l in Z if l[0] in sol]) != suma_objetivo:
        print("error")
        break

    j = j + 1