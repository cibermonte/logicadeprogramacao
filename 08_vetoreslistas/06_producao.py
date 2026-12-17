producao = []

META = 100

# Receba e valide as cinco quantidades.
while len(producao) < 5:
  qtd = int(input(f"Digite a produção do {len(producao) + 1}º dia: "))

  if qtd >= 0:
    producao.append(qtd)
  else:
    print("Quantidade inválida! Digite um valor não negativo (maior ou igual a zero).")

# Calcule a produção total.
total_producao = sum(producao)

# Calcule a média diária.
media_diaria = total_producao / len(producao)

# Conte os dias com meta atingida.
dias_meta = 0
for qtd in producao:
  if qtd >= META:
    dias_meta += 1

# Apresente o relatório.
print("\n--- Relatório de Produção ---")
print(f"Produção total: {total_producao} unidades")
print(f"Média diária: {media_diaria:.2f} unidades")
print(f"Dias em que a meta ({META}) foi atingida ou superada: {dias_meta}")

