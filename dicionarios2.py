#DICIONÁRIOS: pares chave -> valor
aluno = {"nome": "Ana", "nota": 8.5}

print(aluno["nome"])                              #acessa pela chave
print(aluno.get("curso", "sem curso"))            #se não existe, devolve o padrão
aluno["idade"] = 17                               #adiciona (ou altera se já existir)
del aluno["idade"]                                #remove

if "nome" in aluno:                               #verifica a chave
    print("tem nome")

for chave, valor in aluno.items():                #percorre os pares
    print(chave, valor)

#contador (muito usado)
contagem = {}
for palavra in ["sol", "lua", "sol"]:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1
print(contagem)

#lista de dicionários (vários registros)
alunos = [{"nome": "Ana", "nota": 8}, {"nome": "Bia", "nota": 6}]
for a in alunos:
    print(a["nome"], a["nota"])
