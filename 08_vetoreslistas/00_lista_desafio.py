# 1.Criação das listas
produtos = ["computador", "monitor", "teclado", "mouse"]
precos = [2500.90, 350.00, 123.00, 50.10]
estoque = [4, 5, 8, 12]

# 2. Organizando os dados
print("--- CONTROLE DE ESTOQUE ---")

for l1r1 in range(4):
    # Posição atual (l1r1)
    nome = produtos[l1r1]
    valor = precos[l1r1]
    qtd = estoque[l1r1]
    
    # valor total
    total = valor * qtd
    
    # Trocar ponto por vírgula
    print(f"Produto: {nome}")
    print(f"Preço: R$ {valor:.2f}".replace(".", ","))
    print(f"Estoque: {qtd} unidades")
    print(f"Total em estoque: R$ {total:.2f}".replace(".", ","))
    print("-" * 27) # Linha para separar um produto do outro
