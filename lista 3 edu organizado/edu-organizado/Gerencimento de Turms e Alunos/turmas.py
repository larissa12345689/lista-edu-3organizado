import random

# def criar_turma(turmas):
#     turma = input('qual o nome da turma? ')
#     dict = {
#         "id": 1,
#         "nome": "1o Ano A"
#     }
#     numero = random.randint(1)
#     print(f"Número gerado: {numero}")

def criar_turma(turmas):
    nome = input("Digite o nome da turma: ")
    dict = {
    "id": random.randint(1,10),  # ID aleatório
    "nome": nome
    }
    turmas.append(dict)
    print(f"Turma adicionada: {dict}")

turmas = []
criar_turma(turmas)
print(turmas)

# def listar_turmas(turmas):


def buscar_turma_por_id(turmas):
    id = int(input('digite o ID da sala: '))
    for i in turmas:
        if id == i['id']:
            print(turmas)
        else:
            print('ID não encontrado')

buscar_turma_por_id(turmas)

