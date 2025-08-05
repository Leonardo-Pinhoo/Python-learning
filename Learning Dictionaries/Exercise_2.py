supermercado = {
    'café' : 15.00,           # 'café' (coffee) with price 15.00
    'achocolatado' : 10.00,   # 'achocolatado' (chocolate drink) with price 10.00
    'pao' : 4.00,             # 'pao' (bread) with price 4.00
    'arroz' : 10.00,          # 'arroz' (rice) with price 10.00
}

print('**'*30)  # Prints a separator line

# Loops through each item in the dictionary and prints the product and its price
for chave,valor in supermercado.items():
    print(f'O {chave} custa R$ {valor}')

print('**'*30)  # Prints another separator line

# Starts an infinite loop to search for products by user input
while True:
    produto = input('Informe o produto a ser pesquisado (escreva "fim" para sair): ')
    if produto == 'fim':  # If user types 'fim', exit the loop
        break
    if produto in supermercado:  # If the product exists in the dictionary
        print(f'O produto {produto} custa R$ {supermercado[produto]}')
    else:  # If the product is not found
        print(f'O produto {produto} não foi encontrado')