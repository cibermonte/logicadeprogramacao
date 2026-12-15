tentativas = 0 

while tentativas < 3:
    senha = input(f"{tentativas + 1}. senha?: ")
    tentativas += 1
    print(f" tentativas: { tentativas } ")

else:

    print("tentativas excedidas.")