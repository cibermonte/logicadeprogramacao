saldo = float(input("Saldo inicial: "))
deposito = float(input("Depósito: "))
saque = float(input("Saque: "))

saldo += deposito
saldo -= saque

print(f"Saldo final: R$ {saldo:.2f}")
