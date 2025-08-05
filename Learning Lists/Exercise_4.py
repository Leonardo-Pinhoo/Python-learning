nova = []  # Creates an empty list to store numbers
while True:
    num = int(input('Digite um numero inteiro (0 para sair): '))  # Asks the user for an integer (0 to exit)
    if num == 0:  # If the user enters 0, exit the loop
        break
    nova.append(num)  # Adds the entered number to the list
print(nova)  # Prints the final list of numbers entered by