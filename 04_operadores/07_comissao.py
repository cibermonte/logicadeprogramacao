nome = input("Vendedor: ")
salario = float(input("Salário fixo: "))
vendas = float(input("Total de vendas: "))

TAXA_COMISSAO = 5

comissao = vendas * TAXA_COMISSAO / 100
remuneracao = salario + comissao

print(f"Vendedor: {nome}")
print(f"Comissão: R$ {comissao:.2f}")
print(f"Remuneração: R$ {remuneracao:.2f}")
