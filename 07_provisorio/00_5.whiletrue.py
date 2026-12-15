while True:
    print(" linhas ")
    opcao = int(input(" digite um codigo (1,2,3,0): "))

    if opcao == 1:
        print(f" você digitou a opcao: {opcao}")
    elif opcao == 2:
        print(f" você digitou a opcao: {opcao}")
    elif opcao == 3:
        print(f" você digitou a opcao: {opcao}")
    elif opcao == 0:
        sair = input(" deseja realmente sair? s/n ")
        if sair == "s":
            print(f" você digitou a opcao: {opcao}")
            break
    else:
        print(f" você digitou a opcao: {opcao} ")
        print(f" você digitou a opcao: {opcao} ")

    print(" dentro do laço ")
