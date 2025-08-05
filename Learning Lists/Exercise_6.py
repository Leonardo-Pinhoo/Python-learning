soma = 0  # Initializes the sum variable
menor = 9999999999999999^100  # Initializes the 'menor' (smallest) variable with a large value (note: ^ is bitwise XOR, not exponent)
maior = 0  # Initializes the 'maior' (largest) variable
multi = 1  # Initializes the multiplication variable
lista = []  # Creates an empty list to store the numbers

while True:
    dados = int(input('Digite quantos numeros você quiser (digite 0 para sair): '))  # Asks the user for numbers (0 to exit)
    
    if dados == 0 :
        break  # Exits the loop if the user enters 0
    else:
        lista.append(dados)  # Adds the number to the list
        soma += dados  # Adds the number to the sum
        multi = multi*dados  # Multiplies the number to the product
        if dados > maior :
            maior = dados  # Updates the largest number if needed
        if dados < menor:
            menor = dados  # Updates the smallest number if needed

print('----------------------------------------------')
print(f'Os numeros que você digitou foram: {lista}')  # Prints the list of numbers entered
print('----------------------------------------------')
print(f'A soma dos digitos que você digitou foi {soma}')  # Prints the sum of the numbers
print('----------------------------------------------')
print(f'A multiplicação dos numeros que você digitopu foi {multi}')  # Prints the product of the numbers
print('----------------------------------------------')
print(f'O maior numero que você digitou foi {maior} e o menor foi {menor}')  # Prints the largest and smallest numbers
print('----------------------------------------------')

