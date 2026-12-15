estoque = 50

PRECO = 20

faturamento = 0
unidades_vendidas = 0


while True:
   
    print("\n===================================")
    print("SISTEMA DE GESTÃO DA DISTRIBUIDORA")
    print("===================================")
    print("1 - Registrar entrada")
    print("2 - Registrar venda")
    print("3 - Consultar relatório")
    print("0 - Encerrar")
    print("===================================")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        quantidade = int(input("Quantidade de entrada: "))
        
        if quantidade <= 0:
            print("Erro! Não são aceitas quantidades negativas ou iguais a zero.")
        else:
            estoque = estoque + quantidade
            print("Entrada registrada com sucesso!")

    
    elif opcao == "2":
        quantidade = int(input("Quantidade de venda: "))
        
        
        if quantidade <= 0:
            print("Erro! Não são aceitas quantidades negativas ou iguais a zero.")
        elif quantidade > estoque:
            print("Erro! Estoque insuficiente para realizar esta venda.")
        else:
            valor_venda = quantidade * PRECO
            estoque = estoque - quantidade
            
            
            faturamento = faturamento + valor_venda
            
           
            unidades_vendidas = unidades_vendidas + quantidade
            
            print(f"Venda autorizada! Valor da venda: R$ {valor_venda:.2f}")

    
    elif opcao == "3":
        print("\n--- RELATÓRIO PARCIAL ---")
        print("Estoque atual:", estoque, "unidades")
        print("Unidades vendidas:", unidades_vendidas, "unidades")
        print(f"Faturamento acumulado: R$ {faturamento:.2f}")

    
    elif opcao == "0":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Digite 1, 2, 3 ou 0.")


print("\n=== RELATÓRIO FINAL ===")
print("Estoque final:", estoque, "unidades")
print("Total de unidades vendidas:", unidades_vendidas, "unidades")
print(f"Faturamento total: R$ {faturamento:.2f}")
