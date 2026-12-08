#FINAL COM MATRIZES: menu, função, matriz, tupla, dicionário, try/except, arquivo, math
import math

nomes = ["Ana", "Bia", "Caio"]
matriz = []                                       #linhas = alunos, colunas = provas

def media(valores):                               #função
    return sum(valores) / len(valores)

opcao = ""

while opcao != "0":
    print("\n1-Preencher  2-Mostrar  3-Média/aluno  4-Média/prova  5-Maior nota  6-Salvar  0-Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        try:
            nova = []
            for nome in nomes:                    #preenche a matriz linha por linha
                linha = []
                for j in range(3):
                    linha.append(float(input(f"{nome} - prova {j + 1}: ")))
                nova.append(linha)
            matriz = nova                         #só troca se não deu erro
        except ValueError:
            print("Valor inválido, nada foi alterado")

    tem_dados = len(matriz) > 0

    if opcao in ("2", "3", "4", "5", "6") and not tem_dados:
        print("Preencha as notas primeiro (opção 1)")

    if opcao == "2" and tem_dados:
        for i in range(len(matriz)):
            print(nomes[i], matriz[i])

    if opcao == "3" and tem_dados:                #soma de cada LINHA
        medias = {}                               #dicionário nome -> média
        for i in range(len(nomes)):
            medias[nomes[i]] = media(matriz[i])
            print(f"{nomes[i]}: {medias[nomes[i]]:.2f}")
        print("Turma (pra cima):", math.ceil(media(list(medias.values()))))

    if opcao == "4" and tem_dados:                #soma de cada COLUNA
        for j in range(3):
            soma = 0
            for linha in matriz:
                soma += linha[j]
            print(f"Prova {j + 1}: {soma / len(matriz):.2f}")

    if opcao == "5" and tem_dados:
        maior = (matriz[0][0], 0, 0)              #tupla (nota, linha, coluna)
        for i in range(len(matriz)):
            for j in range(3):
                if matriz[i][j] > maior[0]:
                    maior = (matriz[i][j], i, j)
        nota, i, j = maior                        #desempacota
        print(f"Maior nota: {nota} ({nomes[i]}, prova {j + 1})")

    if opcao == "6" and tem_dados:
        with open("notas.txt", "w", encoding="utf-8") as arq:
            for i in range(len(matriz)):
                n1, n2, n3 = matriz[i]
                arq.write(f"{nomes[i]};{n1};{n2};{n3}\n")
        print("Salvo em notas.txt")