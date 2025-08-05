menu = {}  # Creates an empty dictionary to store fruits and their prices

# Loops 3 times to add fruits to the menu
for i in range(3):
    name = input('Qual a fruta que deseja adicionar no menu: ')  # Asks for the fruit name
    price = float(input(f'Qual o valor por quilo da {name}: '))  # Asks for the price per kilo
    menu[name] = price  # Adds the fruit and its price to the dictionary

print(menu)  # Prints the