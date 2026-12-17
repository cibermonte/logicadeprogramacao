notas = []

# Receba e valide as notas.
while len(notas) < 5:
  nota = float(input(f"Digite a {len(notas) + 1}ª nota (0 a 10): "))

  if 0 <= nota <= 10:
    notas.append(nota)
  else:
    print("Nota inválida! Digite um valor entre 0 e 10.")

# Ordene em ordem decrescente.
notas.sort(reverse=True)

# Conte as notas maiores ou iguais a 7.
aprovadas = 0
for nota in notas:
  if nota >= 7:
    aprovadas += 1

# Apresente o resultado.
print("\n--- Classificação das Notas ---")
for posicao, nota in enumerate(notas, start=1):
  print(f"{posicao}º lugar: {nota:.1f}")

print(f"\nQuantidade de notas maiores ou iguais a 7: {aprovadas}")

