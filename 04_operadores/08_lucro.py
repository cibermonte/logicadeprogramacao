receita = float(input("Faturamento positivo: "))
custos = float(input("Custos: "))
despesas = float(input("Despesas: "))

lucro = receita - custos - despesas

margem = lucro / receita * 100

print(f"Resultado: R$ {lucro:.2f}")
print(f"Margem: {margem:.2f}%")