# Programa 1: Análisis de un gen en ADN y transcripción a ARN

def validar_adn(secuencia):
    for base in secuencia:
        if base not in "ATCG":
            return False
    return True

def buscar_gen(secuencia):
    inicio = secuencia.find("ATG")
    if inicio == -1:
        return None
    for i in range(inicio + 3, len(secuencia) - 2, 3):
        codon = secuencia[i:i + 3]
        if codon in ["TAA", "TAG", "TGA"]:
            return secuencia[inicio:i + 3]
    return None

adn = input("Ingrese una secuencia de ADN: ").upper()

if not validar_adn(adn):
    print("\nError: La secuencia contiene caracteres inválidos.")
else:
    gen = buscar_gen(adn)
    if gen is None:
        print("\nNo fue posible encontrar un gen completo.")
    else:
        arn = gen.replace("T", "U")
        cantidad_codones = len(gen) // 3
        print("\n===== RESULTADOS =====")
        print("Gen encontrado:", gen)
        print("ARN mensajero :", arn)
        print("Codón de inicio:", gen[:3])
        print("Codón de parada:", gen[-3:])
        print("Cantidad de codones:", cantidad_codones)
