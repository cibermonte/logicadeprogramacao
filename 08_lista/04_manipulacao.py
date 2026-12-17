produtos = ["Mouse", "Monitor"]

produtos.append("Impressora")

produtos.insert(1, "Teclado")

produtos[0] = "Mouse USB"

produtos.remove("Monitor")

removido = produtos.pop()

print("Removido:", removido)
print(produtos)

