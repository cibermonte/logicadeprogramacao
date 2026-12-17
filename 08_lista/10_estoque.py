produtos = []
quantidades = []

while True:
    print("\n1-Cadastrar | 2-Listar | 3-Alterar nome | 4-Excluir | 5-Entrada | 6-Saída | 0-Sair")
    opcao = input("Opção: ").strip()

    if opcao == "0":
        break

    elif opcao == "1":
        nome = input("Produto: ").strip().lower()

        if not nome or nome in produtos:
            print("Nome inválido ou duplicado.")
            continue

        qtd = int(input("Estoque inicial: "))

        if qtd < 0:
            print("Quantidade inválida.")
            continue

        produtos.append(nome)
        quantidades.append(qtd)
        print(f"Produto '{nome}' cadastrado com sucesso!")

    elif opcao == "2":
        if not produtos:
            print("Nenhum produto cadastrado.")
        else:
            for i in range(len(produtos)):
                print(f"{i+1}. {produtos[i]}: {quantidades[i]} unidades")

    elif opcao in ("3", "4", "5", "6"):
        nome = input("Produto: ").strip().lower()

        if nome not in produtos:
            print("Produto não encontrado.")
            continue

        i = produtos.index(nome)

        if opcao == "3":
            novo = input("Novo nome: ").strip().lower()

            if novo and (novo == nome or novo not in produtos):
                produtos[i] = novo
                print("Nome alterado com sucesso!")
            else:
                print("Nome inválido ou duplicado.")

        elif opcao == "4":
            produtos.pop(i)
            quantidades.pop(i)
            print(f"Produto '{nome}' excluído com sucesso!")

        else:
            qtd = int(input("Quantidade: "))

            if qtd <= 0:
                print("Quantidade inválida.")
            elif opcao == "5":
                quantidades[i] += qtd
                print(f"Entrada registrada. Novo estoque: {quantidades[i]}")
            elif qtd <= quantidades[i]:
                quantidades[i] -= qtd
                print(f"Saída registrada. Novo estoque: {quantidades[i]}")
            else:
                print("Estoque insuficiente.")

    else:
        print("Opção inválida.")

print("\n--- Relatório Final ---")
print("Produtos cadastrados:", len(produtos))
print("Total de unidades:", sum(quantidades))

