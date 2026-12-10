produto = input("Produto: ")
estoque = int(input("Estoque inicial: "))
entrada = int(input("Entrada: "))
saida = int(input("Saída por venda: "))
custo = float(input("Custo unitário: "))
preco = float(input("Preço de venda: "))

estoque += entrada
estoque -= saida

receita = saida * preco
lucro_bruto = saida * (preco - custo)
valor_estoque = estoque * custo

print(f"Produto: {produto}")
print(f"Estoque final: {estoque}")
print(f"Receita: R$ {receita:.2f}")
print(f"Lucro bruto: R$ {lucro_bruto:.2f}")
print(f"Estoque a custo: R$ {valor_estoque:.2f}")

