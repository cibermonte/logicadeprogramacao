faturamento = 0
vedidos = 0


while True:
    
    valor = float(input("Valor da venda (0 para encerrar): "))

    
    if valor == 0:
        break


    if valor < 0:
        print("Valor negativo ignorado.")
        continue

    
    faturamento += valor
    vendas += 1


print("\n--- Relatório Final ---")
print(f"Quantidade de vendas válidas: {vendas}")
print(f"Faturamento total: R$ {faturamento:.2f}")
