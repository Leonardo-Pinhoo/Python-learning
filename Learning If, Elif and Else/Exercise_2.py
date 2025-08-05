nome = input('Qual o seu nome: ')  # Asks the user for their name
n1 = int(input('Quantos anos você tem: '))  # Asks the user for their age
if n1 >= 70:  # Checks if the user's age is 70 or older
    print('você tem direito a transporte publico gratuito')  # Prints a message if the user is eligible for free public transport
else:
    print('Você não tem 70 anos')  # Prints a message if the user