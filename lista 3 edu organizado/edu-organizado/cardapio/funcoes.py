listaCardapio = []
from tabulate import tabulate

def carregar_cardapio(listaCardapio):
    cardapio = [
    {"id": 1, "nome": "Hambúrguer", "preco": 12.5},
    {"id": 2, "nome": "Pizza", "preco": 30},
    {"id": 3, "nome": "Refrigerante", "preco": 5}
    ]


def exibir_cardapio(listaCardapio):
    print
    
    
def dicionar_pedido(cardapio, pedido):
    id_item = input("Digite o ID do item: ")
    quantidade= int(input("quantos deseja: "))
    nome = cardapio['item']["nome"]
    preco = cardapio[id_item]["preco"]

    pedido[id_item] = [nome, quantidade, preco]
    
def exibir_pedido(pedido):
    
