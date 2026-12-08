#FUNÇÕES e IMPORT
#from NOME_DO_ARQUIVO import NOME_DA_FUNÇÃO (arquivo sem .py, na mesma pasta)
from funcoes_aux import eh_par, potencia

def somar(a, b):                                  #def nome(parametros):
    return a + b                                  #return devolve o resultado

def saudacao(nome):                               #sem return: só faz algo (print)
    print("Olá,", nome)

saudacao("Luigi")
print(somar(2, 3))                                #5

if eh_par(4):                                     #função que devolve True/False
    print("4 é par")

print(potencia(3))                                #expoente padrão: 9
print(potencia(2, 5))                             #32
print(potencia(expoente=3, base=2))               #pelo nome: 8
