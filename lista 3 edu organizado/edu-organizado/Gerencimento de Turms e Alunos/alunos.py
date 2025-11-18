import random

def cadastrar_aluno(alunos):
    aluno = input('digite o nome do aluno: ')
    dict = {
        "id": random.randint(1,10), 
        "nome": aluno
        }
    alunos.append(dict)

alunos = []

def listar_alunos(alunos):
    print(alunos)
    # alunos= int(input('digite o nome do aluno: '))
    # for i in alunos:
    #     if id == i['nome']:
    #         print(alunos)
    #     else:
    #         print('ID não encontrado')

def buscar_aluno_por_id(alunos):
    numero = int(input("Digite o ID "))
    for id in alunos:
        if numero == id ["id"]:
            print(alunos)
        else:
            print("id não incontrado ")
    


cadastrar_aluno(alunos)
listar_alunos(alunos)
buscar_aluno_por_id(alunos)
