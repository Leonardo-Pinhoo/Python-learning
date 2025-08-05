alt = float(input('Qual seria sua altura: '))  # Asks the user to enter their height
peso = float(input('Qual seria seu peso: '))  # Asks the user to enter their weight
print('Seu IMC seria de {:.1f}'.format(peso/(alt**2)))  # Calculates and prints the BMI (Body Mass Index) with one