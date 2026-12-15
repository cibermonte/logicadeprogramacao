tentativas = 0


while tentativas < 3:
   
    usuario = input("Usuário: ")
    senha = input("Senha: ")

   
    tentativas = tentativas + 1

    
    if usuario == "adm" and senha == "1234":
        
        break
    else:
        print("Usuário ou senha inválidos.")


if tentativas == 3 and (usuario != "admin" or senha != "1234"):
    print("Tentativas encerradas. Acesso bloqueado.")
