# Initialize empty dictionary to store customer information
person = {}

# Main loop to collect customer data
while True:
    print('Se desejar sair digite "fim"')
    # Get customer name
    nome = input('Qual o nome do cliente: ') 

    # Check if user wants to exit
    if nome == 'fim':
        break
    else:
        # Get customer phone number
        numero = int(input('Qual o numero do cliente: '))
        # Get customer email
        email = input('Qual o email do cliente: ')
        # Store customer data in dictionary (name as key, list of number and email as value)
        person[nome] = [numero, email]

# Display all stored customer information
for nome,(numero,email) in person.items():
        print(f'Nome: {nome}| Numero: {numero}| Email: {email}')
