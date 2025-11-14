from funcoes import*

listaViagens= [{
    'motorista' : 'larissa','destino':'eeep','distancia':'2km','consumo':'15','valor':'30',}, 
    ]

while True:
    print("1 - registra nova viagem")
    print("2 - Exibir todas as viagens")
    print("3 - Buscar viagens por motorista")
    print("4 - Exibir viagem mais cara")
    print("5 - Mostrar média geral de consumo")
    print("0 - Sair")

    escolha = int(input("digite um numero: "))
    if escolha == 1:
        registrar_viagem(listaViagens)
