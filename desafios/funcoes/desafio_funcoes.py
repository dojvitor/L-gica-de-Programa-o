def limpar_vendas(lista):
    nova_lista = []
    for i in lista:
        if i > 0 and i < 10000:
            nova_lista.append(i)        
    return nova_lista

def analisar_dados(lista_limpa):
    analise = []
    analise.append(sum(lista_limpa))
    analise.append(sum(lista_limpa) / len(lista_limpa))
    return analise

def definir_status(media):
    if media > 5000:
        print("Alta Performance")
    elif media < 2000:
        print("Performance Crítica")
    else:
        print("Performance Estável")

filial = input(str("Escreva o nome da Filial: "))
valores_vendas = []

novo_valor = float(input("Insira valor da venda: "))

while novo_valor != 0:
    valores_vendas.append(novo_valor)
    novo_valor = float(input("Insira valor da venda: "))


print(f"==============\nRelatório {filial}\nCarregando status, faturamento, média...\n==============")


dados_limpos = limpar_vendas(valores_vendas)
total, media = analisar_dados(dados_limpos)
definir_status(media)
print(f"Faturamento: {total:.2f} Média: {media:.2f}")
print(f"\nLista com vendas válidas:")
ordenacao = 1
for v in dados_limpos:
        print(f"{ordenacao}. {v:.2f}")
        ordenacao += 1
print("Fim da lista")

