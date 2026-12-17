produtos = ["mouse", "teclado", "mouse", "monitor"]

busca = input("Produto: ").strip().lower()

if busca in produtos:
    print("Primeiro índice:", produtos.index(busca))
    print("Ocorrências:", produtos.count(busca))
else:
    print("Não encontrado")
