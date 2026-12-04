# Programa 2: Simulación de una mutación en una secuencia de ADN

def validar_adn(secuencia):
    for base in secuencia:
        if base not in "ATCG":
            return False
    return True

adn = input("Ingrese una secuencia de ADN: ").upper()

if validar_adn(adn):
    print("\nSecuencia original:", adn)
    posicion = int(input("Ingrese la posición donde desea realizar la mutación: "))
    if 1 <= posicion <= len(adn):
        nueva_base = input("Ingrese la nueva base (A, T, C o G): ").upper()
        if nueva_base in "ATCG":
            base_original = adn[posicion-1]
            adn_mutado = adn[:posicion-1] + nueva_base + adn[posicion:]
            print("\n===== RESULTADOS =====")
            print("Secuencia original:", adn)
            print("Secuencia mutada  :", adn_mutado)
            print("Posición mutada   :", posicion)
            print("Base original     :", base_original)
            print("Nueva base        :", nueva_base)
        else:
            print("Error: La base ingresada no es válida.")
    else:
        print("Error: La posición está fuera del rango de la secuencia.")
else:
    print("Error: La secuencia de ADN contiene caracteres inválidos.")
