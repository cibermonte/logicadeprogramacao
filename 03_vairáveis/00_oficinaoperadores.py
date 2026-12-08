linhas = ("="*30)
cabecalho = linhas +  "\nCONTROLE DE ESTOQUE\n"+linhas
produto = "\ncomputador i8 18Gb Ram, ssd 500Gb\n"
valor = 1880.90
quantidade = 3

exibir = cabecalho + produto
valortotal = valor * quantidade

print(exibir)
print(f"valor:{valor}")
print(f"quantidade:{quantidade}")
print(f"valor total: {valortotal:.2f}")