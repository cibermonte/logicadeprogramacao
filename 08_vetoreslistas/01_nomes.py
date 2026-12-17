nomes = []

# Receba e valide cinco nomes.
while len(nomes) < 5:
  nome = input(f"Digite o {len(nomes) + 1}º nome: ").strip()

  if nome == "":
    print("Nome inválido! Por favor, digite um nome não vazio.")
  else:
    # Armazene os nomes na lista.
    nomes.append(nome)

# Apresente uma listagem numerada.
print("\n--- Lista de Convidados ---")
for indice, nome in enumerate(nomes, start=1):
  print(f"{indice}. {nome}")

# Exiba a quantidade de convidados.
print(f"\nTotal de convidados: {len(nomes)}")

