frase = " reino da luz "
pesquisa = input ("digite uma pesquisa: ")
result1 = frase.find(pesquisa)
result2 = pesquisa in frase

print(f"Frase {frase} ")
print(f"encontrou ({pesquisa} ) na frase?: {result1} ")
print(f"encontrou ({pesquisa}) na frase?: {result2}")
print(" MUITO BEM ")
