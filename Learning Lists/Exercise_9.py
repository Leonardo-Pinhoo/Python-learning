import random 
lista = []      # Creates an empty list to store participant names
sorteio = []    # Creates an empty list to store the draw results

while True:
    name = input('Digite quais nomes irão participar do sorteio (Digite 0 para sair:) ')  # Asks the user to enter participant names (0 to exit)
    if name == '0':
        break  # Exits the loop if the user enters '0'
    else:
        lista.append(name)  # Adds the entered name to the list

while lista:
    win = random.choice(lista)  # Randomly selects a name from the list
    sorteio.append(win)         # Adds the selected name to the draw results
    lista.remove(win)           # Removes the selected name from the list to avoid repetition

print('os sorteados foram',sorteio)  # Prints the list of drawn names in the