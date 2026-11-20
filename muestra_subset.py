import random
import pprint


# orden n*logn siendo n la cantidad de elemntos de Z
# retorna las particiones de a n_dado de la entrada Z hasta cota_superior
def obtener_particiones(n_dado, cota_superior, Z):
    Z = sorted(
        Z,
        key=lambda x: x[1],
        reverse=False
    )
    Z_particiones = []
    i = 0
    for k in range(0,n_dado): 
        Z_aux = []
        while i < len(Z) and Z[i][1] <= ((k+1)*cota_superior/n_dado):
            # print("P: ", Z[i][0] ," distancia: ", (Z[i][1] - (suma/n_dado)))
            Z_aux.append((Z[i][0], Z[i][1], round(abs(Z[i][1] - ((k)*cota_superior/n_dado)), 2)))
            i += 1
        Z_particiones.append(Z_aux)
    return Z_particiones

def contar_en_que_particiones_estan(particiones, solucion):
    resp = []
    for p in particiones:
        cont = 0
        for letra in solucion:
            if letra[0] in [l[0] for l in p]:
                cont +=1
        resp.append(cont)
    return resp
        
nro_elementos = 4
intentos_patron = 0
posibles_patrones = set()

while intentos_patron < 400:
    Z = [random.randint(1, 170) for _ in range(10)]
    Z = [("A"+str(i+1),Z[i]) for i in range(len(Z))]

    seleccion_de_muestra = Z[0:nro_elementos]
    Z = sorted(
        Z,
        key=lambda x: x[1],
        reverse=False
    )

    print("muestra datos: ")
    pprint.pp(Z)
    print("seleccion de muestra: ", seleccion_de_muestra)
    print("suma: ", sum([e[1] for e in seleccion_de_muestra]))
    print(f'particion en {nro_elementos}: ')
    particiones = obtener_particiones(nro_elementos, sum([e[1] for e in seleccion_de_muestra]), Z)
    pprint.pp(particiones, width=30)
    patron_particiones = contar_en_que_particiones_estan(particiones,seleccion_de_muestra)
    print(patron_particiones)
    posibles_patrones.add(' '.join(map(str, patron_particiones)))
    intentos_patron += 1
print(sorted(posibles_patrones))