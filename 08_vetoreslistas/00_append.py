nomes = [ "maria" ,
         "paulo" ,
         "jose" ,
         
         ]
idade = [45,
         28,
         18
         ]
nm = input("digite novo nome:")
id = int(input("digite sua idade ") )

nomes.append(nm)
idade.append(id)

for i in range (len(nomes)):
    ordem = i+1
    print(f"{i} NOME: {nomes[i]} IDADE: {idade[i]}")

print("-" * 100)
