VALOR_HORA = 8
TAXA_FIXA = 5


horas = float(input("Horas utilizadas: "))

valorhoras = VALOR_HORA * horas
# Calcule o valor referente às horas.
valortaxa = valorhoras * TAXA_FIXA / 100
# Acrescente a taxa fixa
print(f"total horas permanencia: {horas}horas")
print(f"valor da hora: {VALOR_HORA}")
print(f"Valor das horas parcial: {valorhoras}")
print(f"valor da taxa sobre horas: {valortaxa}")
print(f"total acumulado: {valorhoras + valortaxa}")


# Apresente o relatório da cobrança.
