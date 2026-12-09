valor = float(input("digite um valor"))
porcentagem = float(input("digite um valor %: "))
calcular = valor * porcentagem/100

print("=" * 40)
print("  CÁLCULO DE PROCENTAGEM  ")
print("=" * 40)
print(f"  VALOR DA COMPRA: R$ {valor:.2f}  ")
print(f" porcentagem: R$ {porcentagem:.2f}%  ")
print(f" valor da multa: R$ {calcular:.2f}  ")


