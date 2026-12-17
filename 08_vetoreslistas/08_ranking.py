pontos = []

# Receba as cinco pontuações.
while len(pontos) < 5:
  pontuacao = int(input(f"Digite a {len(pontos) + 1}ª pontuação: "))

  if pontuacao >= 0:
    pontos.append(pontuacao)
  else:
    print("Pontuação inválida! Digite um número inteiro não negativo.")

# Crie uma nova lista em ordem decrescente.
ranking = sorted(pontos, reverse=True)

# Apresente o ranking numerado.
print("\n--- Ranking de Pontuações ---")
for posicao, valor in enumerate(ranking, start=1):
  print(f"{posicao}º lugar: {valor} pontos")

# Apresente a lista original.
print(f"\nLista original: {pontos}")
