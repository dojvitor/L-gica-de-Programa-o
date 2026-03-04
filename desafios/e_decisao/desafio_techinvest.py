nome_cliente = input("Digite seu nome: ")
renda_cliente = float(input("Digite sua renda: "))
gasto_mensal = float(input("Digite seu gasto mensal: "))
coragem_cliente = float(input("Digite seu nível de coragem (de 1 a 10): "))

if gasto_mensal > renda_cliente:
    print(f"Emergência Financeira")
else:
    reserva_seguranca = gasto_mensal * 6
    faltante_reserva = reserva_seguranca - renda_cliente
    print(f"Falta R${faltante_reserva:.2f} para ter uma reserva de segurança")

if coragem_cliente < 4:
    print("Você deveria investir no Tesouro Direto!")
elif coragem_cliente > 4 and coragem_cliente < 7:
    print("Você deveria investir em Fundos Imobiliários!")
else:
    print("Você deveria investir em Ações de Tecnologia!")

tempo_investindo = input("Quantos anos você pretende investir? ")