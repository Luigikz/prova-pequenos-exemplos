#TUPLAS: igual lista, mas NÃO muda depois de criada
pessoa = ("Luigi", 18)

print(pessoa[0])                                  #acessa igual lista
#pessoa[0] = "Joao"                               #dá TypeError

nome, idade = pessoa                              #desempacotar
print(nome, idade)

#lista de tuplas: cada tupla é um registro
registros = [("07-01", 20.5), ("07-02", 18.1)]
for data, temp in registros:
    print(data, temp)

#função que devolve tupla (vários valores)
def min_max(lista):
    return min(lista), max(lista)

menor, maior = min_max([4, 9, 2])
print(menor, maior)

lista = list(pessoa)                              #pra "alterar": vira lista
lista[1] = 19
pessoa = tuple(lista)                             #e volta pra tupla
