precos = []

# Receba quatro preços válidos.
while len(precos) < 4:
  preco = float(input(f"Digite o {len(precos) + 1}º preço: R$ "))

  if preco > 0:
    precos.append(preco)
  else:
    print("Preço inválido! Digite um valor positivo (maior que zero).")

# Identifique os valores mínimo e máximo.
menor_preco = min(precos)
maior_preco = max(precos)

# Calcule a média.
media_preco = sum(precos) / len(precos)

# Ordene os preços.
precos.sort()

# Apresente o relatório.
print("\n--- Relatório de Preços ---")
print(f"Preços em ordem crescente: {precos}")
print(f"Menor preço: R$ {menor_preco:.2f}")
print(f"Maior preço: R$ {maior_preco:.2f}")
print(f"Preço médio: R$ {media_preco:.2f}")

