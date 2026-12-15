saldo = 1000.0
total_depositos = 0
total_pagamentos = 0


while True:
    print("\n--- MENU BANCO ONLINE ---")
    print("1 - Depositar")
    print("2 - Pagar / Sacar")
    print("3 - Consultar Saldo")
    print("4 - Sair")
    
    opcao = input("Escolha uma opção: ")

    
    if opcao == "1":
        valor = float(input("Valor do depósito: R$ "))
        
        
        if valor <= 0:
            print("Erro! O valor do depósito deve ser maior que zero.")
        else:
            saldo = saldo + valor
            total_depositos = total_depositos + valor
            print("Depósito realizado com sucesso!")

    
    elif opcao == "2":
        valor = float(input("Valor do pagamento: R$ "))
        
        
        if valor <= 0:
            print("Erro! O valor do pagamento deve ser maior que zero.")
        elif valor > saldo:
            print("Erro! Saldo insuficiente para realizar este pagamento.")
        else:
            saldo = saldo - valor
            total_pagamentos = total_pagamentos + valor
            print("Pagamento autorizado com sucesso!")

    
    elif opcao == "3":
        print(f"Saldo atual: R$ {saldo:.2f}")

    
    elif opcao == "4":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Escolha de 1 a 4.")


print("\n=== RELATÓRIO FINANCEIRO ===")
print(f"Total depositado: R$ {total_depositos:.2f}")
print(f"Total de pagamentos autorizados: R$ {total_pagamentos:.2f}")
print(f"Saldo final: R$ {saldo:.2f}")