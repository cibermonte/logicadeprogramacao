numero = int(input("Número: "))


while numero <= 0:
    print("Número inválido! Digite um valor maior que zero.")
    numero = int(input("Número: "))


for joão in range(1, 6):
    
    multiplicar = numero * joão
    print(f"{numero} x {joão} = {multiplicar}")
