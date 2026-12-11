quantidade = int(input("Quantidade de produtos: "))

CAPACIDADE = 12

caixas = quantidade // CAPACIDADE
sobras = quantidade % CAPACIDADE

print("Caixas completas:", caixas)
print("Produtos restantes:", sobras)
print(f" total: {caixas + sobras} ")