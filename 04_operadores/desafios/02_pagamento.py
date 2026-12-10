print(" = "*40)
print("  loja sky diving ")
print(" = "*40)

DESCONTO_AVISTA = 10
TAXA_PARCELAMENTO = 6

txdesc = 10 # desc pagamento á vista 
txparc = 6 # taxa de 6% quando parcelado

valorcompra1 = float(input(" digite o valor da compra: "))
parcelas = int(input(" digite a quantidae de parcelas: "))
valordesconto = valorcompra1 * txdesc / 100
valordataxa = valorcompra1 * txparc / 100

valorcompradesc = valorcompra1 - valordesconto
valorcomprataxa = valorcompra1 + valordataxa
valordaparcela = valorcomprataxa / parcelas

print(f"valor da compra: R$ {valorcompra1:.2f}".replace("",""))
print(f"quantidade de parcelas: {parcelas}")
print(f"(detalhamento com desconto)")
print("="*40)
print(f" simulado compra parcelada ")
print(f" valor com taxa: R$ {valorcomprataxa:.2f}".replace(".","."))
print(f"valor da parcela: {parcelas} x de {valordaparcela}")

print(f"(valor com desconto: {valordesconto}" )
            
print(" = " *40)