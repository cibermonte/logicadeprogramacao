
total_km = 0
total_litros = 0


for i in range(1, 4):
    print("-------------------------")
    print("Dados da viagem", i)

    
    distancia = float(input("Digite a distância da viagem (km): "))
    while distancia <= 0:
        print("Erro! A distância precisa ser maior que zero.")
        distancia = float(input("Digite a distância novamente: "))

    
    litros = float(input("Digite os litros consumidos: "))
    while litros <= 0:
        print("Erro! Os litros precisam ser maiores que zero.")
        litros = float(input("Digite os litros novamente: "))

    
    total_km = total_km + distancia
    total_litros = total_litros + litros


consumo_global = total_km / total_litros


print("=" * 60 )
print("RELATÓRIO FINAL")
print("Distância total:", total_km, "km")
print("Total de litros:", total_litros, "L")
print("Consumo global:", round(consumo_global, 2), "km/L")
