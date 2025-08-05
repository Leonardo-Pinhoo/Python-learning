nome = input('Qual o seu nome (sim/nao): ')  # Asks the user for their name
idade = int(input('Qual a sua idadae (sim/nao): '))  # Asks the user for their age
car = input('Você tem carro (sim/nao): ')  # Asks if the user has a car
cnh = input('Você tem cnh (sim/nao): ')    # Asks if the user has a driver's license

if idade >= 18:  # Checks if the user is 18 or older
    if cnh == 'sim':  # Checks if the user has a driver's license
        if car == 'sim':  # Checks if the user has a car
            print('Você pode dirigir')  # User can drive
        else:
            print('Precisa comprar um carro')  # User needs to buy a car
    else:
        print('Precisa tirar a cnh')  # User needs to get a driver's license
else:
    print('Precisa ser mais velho')  # User needs to be older


