import math
import numpy as np
import sympy as sp
import random

def ecuaciones_del_sistema(concatenamiento_para_eliminacion, Z):
    variables = sp.symbols(' '.join([e[0] for e in Z]))
    #  Matriz aumentada en Mod 2 (indeterminada)
    M = sp.Matrix(concatenamiento_para_eliminacion)
    sp.pprint(M)
    print(' '+'  '.join([e[0] for e in Z]))
    print(' '+'  '.join([str(e[1]) for e in Z]))
    print()
    print(sp.linsolve(M, variables))
    # Calcula Gauss-Jordan (RREF) directamente
    matriz_rref, pivotes = M.rref()
    # sp.pprint(pivotes)
    sp.pprint(matriz_rref)
    print(' '+'  '.join([e[0] for e in Z]))
    print(' '+'  '.join([str(e[1]) for e in Z]))

    # Obtener las ecuaciones simbólicas limpias (objetos Eq de sympy)
    vars_vec = sp.Matrix(variables)
    ecuaciones = [
        sp.Eq((matriz_rref[:, :-1] * vars_vec)[i], matriz_rref[i, -1])
        for i in range(matriz_rref.rows)
        if not matriz_rref.row(i).is_zero_matrix
    ]
    # Resultado ecuaciones: [Eq(x + y, 0), Eq(z, 1)]

    # 3. Obtener todas las soluciones exactas como lista de diccionarios {x: 0/1, ...}
    # Identificamos las columnas libres (las que no son pivotes)
    num_vars = len(variables)
    indices_libres = [i for i in range(num_vars) if i not in pivotes]

    # Despejamos cada variable pivote en función de las libres (en Mod 2, restar es igual a sumar)
    sol_general = {v: v for v in variables}
    for fila, col_pivote in enumerate(pivotes):
        var_pivote = variables[col_pivote]
        # En GF(2): var_pivote = b[fila] + suma(coef * var_libre)
        expr = matriz_rref[fila, -1]
        for col_libre in indices_libres:
            if matriz_rref[fila, col_libre] != 0:
                expr += variables[col_libre]
        sol_general[var_pivote] = expr

    print("Ecuaciones reducidas:", ecuaciones)
    return ecuaciones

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

    ecuaciones = ecuaciones_del_sistema(concatenamiento_para_eliminacion, Z_seleccion)
    # for e in ecuaciones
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