compras = []

# Cadastre três itens.
for i in range(3):
  item = input(f"Digite o {i + 1}º item da lista de compras: ").strip()
  compras.append(item)

# Apresente os itens cadastrados.
print("\nItens cadastrados:", compras)

# Solicite o item a remover.
item_remover = input("\nDigite o nome do item que deseja remover: ").strip()

# Verifique se existe.
if item_remover in compras:
  # Realize a exclusão.
  compras.remove(item_remover)
  print(f"Item '{item_remover}' removido com sucesso!")
else:
  print(f"O item '{item_remover}' não foi encontrado na lista.")

# Exiba a lista atualizada.
print("\nLista de compras atualizada:", compras)
