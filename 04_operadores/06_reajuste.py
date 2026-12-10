salario = float(input("Salário atual: "))
percentual = float(input("Reajuste (%): "))

aumento = salario * percentual / 100
novo_salario = salario + aumento

print(f"Aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")
