vendas = [100, 250, 150, 300]

i = 0

while i < len(vendas):
    print(f"Venda {i+1}: R$ {vendas[i]:.2f}")
    i += 1

print(f"Total: R$ {sum(vendas):.2f}")

