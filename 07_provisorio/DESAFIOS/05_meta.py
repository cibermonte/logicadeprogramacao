meta = int(input(" Meta: "))

producao = 0
lotes = 0


while meta <= 0:
    print("Meta inválida! Digite um valor positivo.")
    meta = int(input("Meta: "))


while producao < meta:
    
    lote = int(input("Quantidade do lote: "))
    while lote <= 0:
        print("Lote inválido! A quantidade deve ser positiva.")
        lote = int(input("Quantidade do lote: "))

    
    producao += lote

    
    lotes += 1


print("\n--- Resultados Finais ---")
print(f"Quantidade de lotes válidos: {lotes}")
print(f"Produção acumulada: {producao}")

print("wHw")