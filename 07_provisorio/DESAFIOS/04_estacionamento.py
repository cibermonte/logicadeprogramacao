VALOR_HORA = 8
receita = 0


for i in range(1, 4):
    
    horas = int(input(f"Digite as horas do {i} veículo: "))
    while horas <= 0:
        print("Tempo inválido! Digite um número inteiro positivo.")
        horas = int(input(f"Digite as horas do {i} veículo: "))

    
    cobranca = horas * VALOR_HORA
    print(f"Valor a pagar pelo {i} veículo: R$ {cobranca:.2f}\n")

    
    receita += cobranca


print("--- Relatório Final ---")
print(f"Receita total dos três veículos: R$ {receita:.2f}")



print(" F B I ")