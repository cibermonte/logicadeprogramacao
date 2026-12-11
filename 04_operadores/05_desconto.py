produto = input("Produto: ")
preco = float(input("Preço unitário: "))
quantidade = int(input("Quantidade: "))
percentual = float(input("Desconto (%): "))

subtotal = preco * quantidade
desconto = subtotal * percentual / 100
total = subtotal - desconto

print(f"Produto: {produto}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Total: R$ {total:.2f}")
