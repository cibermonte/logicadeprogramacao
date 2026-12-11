v1 = float(input("valor da venda mês atual "))
v2 = float(input("valor da venda mês anterior "))
meta = 15000

res1 = (v1>=meta) and (v2>= meta) # and duas verdadeiras
res2 = (v1>=meta) or  (v2>= meta) # pelo menos uma true
res3 = not (v1>=meta) # negativa
res4 = not (v2>=meta) # negativa
res5 = not ((v1>=meta) or (v2>=meta) )
print(f"{v1} e {v2} são >= a {meta} ?:")
print(f"{v1} e {v2} são >= a {meta} ?:")
print(f"{v1} não é >= {meta}?: {res3} ")
print(f"{v2} não é >= {meta}?: {res4} ")
print(f"{v1} ou {v2} não atingiram a meta de {meta}?: {res5} ")
