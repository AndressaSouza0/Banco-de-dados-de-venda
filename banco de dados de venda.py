vendas = [("produto A", 10),("produto B", 20),("produto C", 15),("produto D", 25)]

total = {}
contagem = {}

# Processamento de dados
for produto, venda in vendas:
    if produto in total:
        total[produto] += venda
        contagem[produto] += 1  
    else:
        total[produto] = venda
        contagem[produto] = 1 

# Relatório de vendas
print("Relatório de vendas:")
for produto in total: 
    media = total[produto] / contagem[produto]
    print(f"{produto}: total vendido = {total[produto]}, Média diária = {media:.2f}")