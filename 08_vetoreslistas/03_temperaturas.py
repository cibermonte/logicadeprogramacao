temperaturas = []

# Receba as sete temperaturas.
for i in range(7):
  temp = float(input(f"Digite a {i + 1}ª temperatura (°C): "))
  temperaturas.append(temp)

# Calcule a média.
media = sum(temperaturas) / len(temperaturas)

# Identifique maior e menor temperatura.
maior = max(temperaturas)
menor = min(temperaturas)

# Percorra a lista para contar os valores acima da média.
acima_da_media = 0
for temp in temperaturas:
  if temp > media:
    acima_da_media += 1

# Apresente os indicadores.
print("\n--- Indicadores de Temperatura ---")
print(f"Temperatura média: {media:.2f}°C")
print(f"Maior temperatura: {maior:.2f}°C")
print(f"Menor temperatura: {menor:.2f}°C")
print(f"Quantidade acima da média: {acima_da_media}")

