import random

def dado():
    return random.randint(1, 10)

def exploracao(sorte):
    print("Prosseguindo com a exploração. . .")
    condicao = 1 + sorte
    if dado() < condicao:
        return area_rica()
    else:
        return obstaculo()

def obstaculo():
    cenario = dado()
    if cenario > 1 and cenario < 8:
        return montanha()
    elif cenario > 8:
        return rio()
    else:
        return precipicio()


def rio():
    print("==============================================================")
    escolha = input("Sua equipe se deparou com um rio, o que ela fará?\n1 - Nadar\n2 - Contornar\n")
    if escolha == "1":
        return nadar()
    elif escolha == "2":
        return contornar()
    elif escolha == "end":
        return resultados()
    else: 
        print("Inválido, escolha entre 1 ou 2")
        escolha = input

def precipicio():
    print("==============================================================")
    print("Sua equipe se deparou com um precipicio... Você perdeu seu tempo precioso.\n -1 Ponto!")
    conquistas.append(-1)
    return exploracao(sorte)

def montanha():
    print("==============================================================")
    escolha = input("Sua equipe se deparou com uma montanha, o que ela fará?\n1 - Escalar\n2 - Contornar\n")
    if escolha == "1":
        return escalada()
    elif escolha == "2":
        return contornar()
    elif escolha == "end":
        return resultados()
    else: 
        print("Inválido, escolha entre 1 ou 2")
        escolha = input
    
def area_rica():
    print("==============================================================")
    print(f"Você encontrou uma área de dados científicos valiosos!")
    conquistas.append(30)
    decisao = input(f"Decida se vai continuar a exploração ou retornar a nave... \n1 - Continuar\n2 - Retornar\n")
    if decisao == "1":
        return exploracao(sorte)
    elif decisao == "2":
        return resultados()
    elif decisao == "end":
        return resultados
    else:
        print("Inválido, escolha entre 1 ou 2")
        decisao = input

def resultados():
    print("==============================================================")
    print(f"Você chegou ao fim!\nCada Dado valioso coletado lhe garante +30 pontos\nCada escalada bem sucedida lhe garante +5 pontos\nCada escalada mal sucedida lhe garante -10 Pontos\nCada rio atravessado lhe garante +15 Pontos\nEncontrar um precipício é raro, mas lhe garante -1 Ponto\nCada travessia de rio fracassada lhe garante -15 Pontos\nObstáculos contornados não alteram sua pontuação...\nCarregando lista de conquistas...")
    for p in conquistas:
        print(p)
    resultado_final = sum(conquistas)
    print(f"Sua pontuanção final é de {resultado_final} pontos!")
    print("==============================================================")

    
def contornar():
    print("==============================================================")
    print("Sua equipe foi pelo caminho mais seguro.")
    return exploracao(sorte)

def escalada():
    print("==============================================================")
    print("Você está tentando escalar a montanha!")
    if dado() > 3:
        print(f"Sucesso! Você escalou a montanha e avançou na exploração. Ganha +5 Pontos.")
        conquistas.append(5)
        print("O sucesso concede um bônus aleátorio de sorte!")
        sorte = dado()
        print(f"Sua sorte é de {sorte} pontos.")
        return exploracao(sorte)
    else:
        print(f"Você falhou! Perde -10 Pontos.")
        conquistas.append(-10)
        return montanha()
    
def nadar():
    print("==============================================================")
    print("Você está tentando atravessar o rio nadando!")
    if dado() > 6:
        print(f"Sucesso! Você atravessou o rio sem problemas! Ganhou +15 Pontos.")
        conquistas.append(15)
        print("O sucesso concede um bônus aleátorio de sorte!")
        sorte = dado()
        print(f"Sua sorte é de {sorte} Pontos.")
        return exploracao(sorte)
    else:
        print(f"Você falhou! Perde -15 Pontos.")
        conquistas.append(-15)
        return obstaculo()

conquistas = []
sorte = 0

print(f"========== Bem vindo a Alphara-7! ==========")
print(f"Explore esse mundo para aumentar sua pontuação através de conquistas e pesquisas científicas.\nPara sair, digite end e o jogo será finalizado.")
exploracao(sorte)


