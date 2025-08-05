normal = []  # List to store all numbers entered by the user
rep = []     # List to store repeated numbers
nrep = []    # List to store non-repeated numbers

while True:
    dados = int(input('Digite quantos números você quiser (Digite 0 para sair): '))  # Asks the user to enter numbers (0 to exit)
    if dados == 0:
        break  # Exits the loop if the user enters 0
    else:
        normal.append(dados)  # Adds the entered number to the list

normal.sort()  # Sorts the list of all numbers

for numero in normal:
    if normal.count(numero) >= 2:  # Checks if the number appears two or more times
        if numero not in rep: 
            rep.append(numero)  # Adds to the repeated numbers list if not already present
    else:
        nrep.append(numero)  # Adds to the non-repeated numbers list

rep.sort()   # Sorts the repeated numbers list
nrep.sort()  # Sorts the non-repeated numbers list

print(f'Sua lista ficou {normal}')  # Prints the sorted list of all numbers entered
print(f'Os números repetidos foram {rep}')  # Prints the list of repeated numbers
print(f'Os números que não repetiram foram {nrep}')  # Prints the list of non-repeated