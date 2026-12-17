produtos = []

# Crie uma repetição contínua.
while True:
  # Receba o nome do produto.
  produto = input("Digite o nome do produto (ou 0 para encerrar): ").strip().lower()

  # Verifique a opção de encerramento.
  if produto == "0":
    break

  # Valide o nome.
  if produto == "":
    print("Nome inválido! Por favor, digite um nome não vazio.")
    continue

  # Verifique se o produto já existe.
  if produto in produtos:
    print(f"O produto '{produto}' já está cadastrado!")
    continue

  # Cadastre somente produtos válidos.
  produtos.append(produto)
  print(f"Produto '{produto}' cadastrado com sucesso!")

# Apresente a lista final.
print("\n--- Produtos Cadastrados ---")
print(produtos)
