#LISTAS: guardam vários valores e podem ser alteradas
numeros = [10, 5, 8]

print(numeros[0], numeros[-1])                    #primeiro e último
numeros.append(3)                                 #adiciona no final
numeros.remove(5)                                 #remove pelo valor
numeros[0] = 99                                   #altera um item
print(len(numeros), sum(numeros), min(numeros), max(numeros))
print("Média:", sum(numeros) / len(numeros))

numeros.sort()                                    #ordena a própria lista

for n in numeros:                                 #percorre
    print(n)

if 8 in numeros:                                  #verifica se existe
    print("tem 8")

pares = []                                        #filtra com if
for n in range(1, 11):
    if n % 2 == 0:
        pares.append(n)
print(pares)
