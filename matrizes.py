#MATRIZES: lista dentro de lista (linhas e colunas)
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(matriz[0])                                  #linha 0 inteira: [1, 2, 3]
print(matriz[1][2])                               #linha 1, coluna 2: 6
matriz[0][0] = 10                                 #altera um valor
print(len(matriz), len(matriz[0]))                #quantidade de linhas e de colunas

for linha in matriz:                              #percorre linha por linha
    print(linha)

for i in range(len(matriz)):                      #percorre todos os valores
    for j in range(len(matriz[0])):
        print(matriz[i][j], end=" ")
    print()                                       #pula linha no fim de cada linha

soma_linha = sum(matriz[0])                       #soma da linha 0
soma_coluna = 0
for linha in matriz:                              #soma da coluna 1
    soma_coluna += linha[1]
print(soma_linha, soma_coluna)

diagonal = 0                                      #diagonal principal (i == j)
for i in range(len(matriz)):
    diagonal += matriz[i][i]
print(diagonal)

nova = []                                         #criar matriz 2x3 de zeros
for i in range(2):
    nova.append([0] * 3)
print(nova)

#ler os valores do usuário (2x2)
#m = []
#for i in range(2):
#    linha = []
#    for j in range(2):
#        linha.append(int(input(f"Valor [{i}][{j}]: ")))
#    m.append(linha)
