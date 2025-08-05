compra = [10.2, 3.35, 16.3, ['tomate', 'sabonete', 'arroz']]  # Creates a list with prices and a sublist of products
print(compra)  # Prints the entire 'compra' list
produtos = compra[3]  # Gets the sublist of products from the main list
print(produtos)  # Prints the list of products
total = compra[0] + compra[1] + compra[2]  # Sums the prices
print(total)  # Prints the total price
letra = ['a', 'b', 'c']  # Creates a list of letters
num = [2, 4, 6]  # Creates a list of numbers
tudo = [letra, num]  # Creates a nested list containing both lists
print(tudo)  # Prints the nested list
print(f'Letras: {tudo[0]}')  # Prints the list of letters from the nested list
print(f'Números: {tudo[1]}')  # Prints the list of numbers from the nested list