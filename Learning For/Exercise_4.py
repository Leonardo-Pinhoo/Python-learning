inicio = int(input('Informe o primeiro numero: '))      # Asks the user for the starting number
fim = int(input('Informe o numero final: '))            # Asks the user for the ending number
salto = int(input('Informe o salto: '))                 # Asks the user for the step value
texto = 'Cálculo :'                                     # Initializes the calculation text
soma = 0                                                # Initializes the sum variable

for numero in range(inicio, fim, salto):                # Loops from 'inicio' to 'fim' with step 'salto'
    soma = soma + numero                                # Adds the current number to the sum
    texto = texto + str(numero)                         # Appends the current number to the calculation text
    if numero > 50:                                     # If the current number is greater than 50
        texto = texto + '\nPassou de 50'                # Adds a message to the text
        break                                           # Exits the loop
    if numero != fim-1:                                 # If it's not the last number in the range
        texto = texto + ' + '                           # Adds a plus sign to the text

print(f'{texto}')                                       # Prints the calculation text
print(f'soma : {soma}')                                 # Prints the