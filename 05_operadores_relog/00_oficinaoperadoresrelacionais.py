v1 = int(input(" digite o valor1 "))
v2 = int(input(" digite o valor2 "))
res1 = v1 == v2  # guais 
res2 = v1 != v2  # diferentes
res3 = v1  > v2  # maior quê
res4 = v1 >= v2  # menor quê
res5 = v1 >= v2  # maior ou igual
res6 = v1 <= v2  # menor ou igual

print(f"{v1} é a {v2}?: {res1}")
print(f"{v1} é diferente de {v2}?: {res2}")
print(f"{v1} é maior quê {v2}?: {res3}")
print(f"{v1} é menor quê?: {v2}?:  {res4}")
print(f"maior ou igual?: {res5}")
print(f"menor ou igual?: {res6}")