total = 0
aprovados = 0


for v1 in range(1, 6):
    nota = float(input(f"Digite a {v1}ª nota: "))

    
    while nota < 0 or nota > 10:
        print("Nota inválida! Digite um valor entre 0 e 10.")
        nota = float(input(f"Digite a {v1}ª nota: "))

    
    total += nota

    
    if nota >= 7:
        aprovados += 1


media = total / 5


print("\n--- Relatório Final ---")
print(f"Média da turma: {media:.1f}")
print(f"Quantidade de aprovados (nota >= 7): {aprovados}")
