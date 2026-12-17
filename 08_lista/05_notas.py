notas = []

for i in range(4):
    nota = float(input(f"Nota {i+1}: "))

    while not 0 <= nota <= 10:
        nota = float(input("Nota inválida! Digite uma nota entre 0 e 10: "))

    notas.append(nota)

print(f"Média: {sum(notas)/len(notas):.2f}")
print("Maior:", max(notas))
print("Menor:", min(notas))

