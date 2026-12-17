nomes = []
estoques = []
precos = []

faturamento = 0

# Crie um menu contínuo.
while True:
  print("\n==================================")
  print("SISTEMA DA DISTRIBUIDORA")
  print("==================================\n")
  print("1 - Cadastrar produto ")
  print("2 - Listar produtos ")
  print("3 - Consultar produto ")
  print("4 - Registrar entrada ")
  print("5 - Registrar venda ")
  print("6 - Relatório financeiro ")
  print("0 - Encerrar\n ")
  print("==================================")

  opcao = input("Escolha uma opção: ").strip()

  # Implemente o cadastro.
  if opcao == "1":
    nome = input("Nome do produto: ").strip()

    if nome == "":
      print("Erro: O nome do produto não pode ser vazio. ")
      continue

    # Verifica duplicidade ignorando maiúsculas/minúsculas
    nomes_lower = [n.lower() for n in nomes]
    if nome.lower() in nomes_lower:
      print("Erro: Produto já cadastrado! ")
      continue

    estoque = int(input("Estoque inicial: "))
    if estoque < 0:
      print("Erro: O estoque inicial não pode ser negativo.")
      continue

    preco = float(input("Preço unitário: R$ "))
    if preco <= 0:
      print("Erro: O preço deve ser maior que zero.")
      continue

    nomes.append(nome)
    estoques.append(estoque)
    precos.append(preco)
    print(f"Produto '{nome}' cadastrado com sucesso!")

  # Implemente a listagem.
  elif opcao == "2":
    if len(nomes) == 0:
      print("Nenhum produto cadastrado.")
    else:
      print("\n--- Produtos Cadastrados ---")
      for i in range(len(nomes)):
        print(f"{nomes[i]} | Estoque: {estoques[i]} un. | Preço: R$ {precos[i]:.2f}")

  # Implemente a consulta.
  elif opcao == "3":
    busca = input("Digite o nome do produto para consultar: ").strip()
    if busca in nomes:
      indice = nomes.index(busca)
      print(f"\nProduto: {nomes[indice]}")
      print(f"Estoque atual: {estoques[indice]} unidades")
      print(f"Preço unitário: R$ {precos[indice]:.2f}")
    else:
      print("Produto não encontrado.")

  # Implemente as entradas.
  elif opcao == "4":
    busca = input("Digite o nome do produto para entrada: ").strip()
    if busca in nomes:
      indice = nomes.index(busca)
      qtd_entrada = int(input("Quantidade de entrada: "))

      if qtd_entrada <= 0:
        print("Erro: A quantidade de entrada deve ser maior que zero.")
      else:
        estoques[indice] += qtd_entrada
        print(f"Entrada registrada! Novo estoque de {nomes[indice]}: {estoques[indice]} unidades.")
    else:
      print("Produto não encontrado.")

  # Implemente as vendas.
  elif opcao == "5":
    busca = input("Digite o nome do produto para venda: ").strip()
    if busca in nomes:
      indice = nomes.index(busca)
      qtd_venda = int(input("Quantidade vendida: "))

      # Valide as quantidades disponíveis.
      if qtd_venda <= 0:
        print("Erro: A quantidade de venda deve ser maior que zero.")
      elif qtd_venda > estoques[indice]:
        print(f"Erro: Estoque insuficiente! Disponível: {estoques[indice]} unidades.")
      else:
        # Calcule o valor de cada venda.
        valor_venda = qtd_venda * precos[indice]
        # Atualize os estoques e o faturamento.
        estoques[indice] -= qtd_venda
        faturamento += valor_venda
        print(f"Venda autorizada! Total da venda: R$ {valor_venda:.2f}")
    else:
      print("Produto não encontrado.")

  # Implemente o relatório.
  elif opcao == "6":
    print("\n==================================")
    print("RELATÓRIO DA DISTRIBUIDORA")
    print("==================================\n")

    for i in range(len(nomes)):
      print(f"{nomes[i]}: {estoques[i]} unidades")

    print(f"\nProdutos cadastrados: {len(nomes)}")
    print(f"Total de unidades: {sum(estoques)}")
    print(f"Faturamento: R$ {faturamento:.2f}\n")
    print("==================================")

  # Implemente a saída.
  elif opcao == "0":
    print("Encerrando o sistema...")
    break

  else:
    print("Opção inválida! Tente novamente.")
