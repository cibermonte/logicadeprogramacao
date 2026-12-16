nome = ["paula lins", "joao paulo", "carlos eduardo"]
idade = [20, 25, 30]
profissao = ["nutricionista", "analista de dados", "instrutor"]
linha = "=" * 60

while True:
    t = len(nome)
    print(f"Tamanho da lista: {t} posições (índices de 0 a {t - 1})")
    print(linha)
    
    # 1. Primeiro pedimos o valor ao usuário
    posicao = int(input("Digite uma posição (ou um número negativo para sair): "))
    
    # 2. Condição de parada para não ficar em loop infinito
    if posicao < t or posicao > -t:
        print("Encerrando o programa...")
        break
        
    # 3. Verificamos se a posição existe na lista antes de imprimir
    if posicao < t:
        print(linha)
        print(f"Nome: {nome[posicao]}")
        print(f"Idade: {idade[posicao]}")
        print(f"Profissão: {profissao[posicao]}")
        print(linha)
    else:
        print("Posição inválida! Digite um valor entre 0 e 2.")
