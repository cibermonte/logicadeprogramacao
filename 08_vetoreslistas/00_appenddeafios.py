print("-"*50)
print(" SEJA BEM VINDO ")

print("="*50)

print(" escolha seus produtos sempre em nossa loja ")

while True:
    op = input("\n1-Laranja | 2-Uva | 3-Melancia | 4-Goiaba | 0-Sair: ")
   
    if op == "0": break
    elif op == "1": preco, estoque = 10.5, 200
   
    elif op == "2": preco, estoque = 5.5, 150
   
    elif op == "3": preco, estoque = 3.2, 300
   
    elif op == "4": preco, estoque = 2.6, 400
   
    else: print("Inválido!")

   
    print(f"Resultado final: {preco * estoque:.2f} | Estoque: {estoque}")