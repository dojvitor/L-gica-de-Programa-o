#id_produto, nome, qtd, preco_unit
vendas_brutas = [(101, "Monitor", 5, 1200.0), (102, "Mouse", 50, 80.0), (103, "Teclado", 8, 150.0), (104, "Case", 3, 50.0)]

print("\nProdutos com menos de 10 em estoque e sua quantia.\n")

for p in vendas_brutas:
    if p[2] < 10:
        print("Para", p[1] + ", há", p[2], "em estoque.")

print("\nCalculando total...")
total_produto = 0
total_inventario = 0

for p in vendas_brutas:

    total_produto = p[3] * p[2]
    total_inventario += total_produto 

print("R$", + total_inventario)

reajuste_precos = [(101, "Monitor", 5, 1500.0), (102, "Mouse", 50, 90.0), (103, "Teclado", 8, 175.0), (104, "Case", 3, 65.0)]
print("Lista com preços reajustados:\n", reajuste_precos)