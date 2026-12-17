numeros = [3, 1, 4, 2]

trocas = 0
tamanho = len(numeros)

# Crie o laço externo.
for i in range(tamanho):
  # Crie o laço interno.
  for j in range(0, tamanho - i - 1):
    # Compare os elementos vizinhos.
    if numeros[j] < numeros[j + 1]:
      # Realize as trocas necessárias.
      numeros[j], numeros[j + 1] = numeros[j + 1], numeros[j]
      # Atualize o contador de trocas.
      trocas += 1

# Apresente o resultado.
print("Lista ordenada (decrescente):", numeros)
print("Total de trocas realizadas:", trocas)
