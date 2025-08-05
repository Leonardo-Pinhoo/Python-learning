import os

# Function to calculate the first root of the quadratic equation (Bhaskara formula)
def baska1(a, b, c):
    delta = ((b**2)-(4*a*c))
    x1 = (-b + delta ** 0.5)/2*a
    return x1

# Function to calculate the second root of the quadratic equation (Bhaskara formula)
def baska2(a, b, c):
    delta = ((b**2)-(4*a*c))
    x2 = (-b - delta ** 0.5)/2*a
    return x2

# Function to calculate the area of a rectangle (or square)
def are(x, y):
    area = x * y
    return area

# Function to calculate the volume of a cuboid (or cube)
def vol(x, y, z):
    vol = x * y * z
    return vol

# Main program loop
while True:
    print('*** Bem-Vindo ao Menu ***')
    print('1- Caucular baskara')  # Option to calculate Bhaskara roots
    print('2- Caucular a área de um quadrado')  # Option to calculate area
    print('3- Caucular o volume de um cubo')    # Option to calculate volume
    print('4- Sair')                            # Option to exit
    resp = int(input())
    os.system('cls')  # Clears the terminal screen (Windows)

    if resp == 1:
        # Gets coefficients for the quadratic equation and prints the roots
        a = float(input('Qual seria o valor de a: '))
        b = float(input('Qual seria o valor de b: '))
        c = float(input('Qual seria o valor de c: '))
        print(f'Os valores de x1 e x2 sendo a = {a}, b = {b} e c = {c} é: x1 = {baska1(a,b,c)} e o x2 = {baska2(a,b,c)}')

    elif resp == 2:
        # Gets dimensions for the rectangle (or square) and prints the area
        x = float(input('Qual seria o valor de X:'))
        y = float(input('Qual seria o valor de y:'))
        print(f'A área do quadrado sendo x = {x} e Y = {y} é: {are(x,y)}')

    elif resp == 3:
        # Gets dimensions for the cuboid (or cube) and prints the volume
        x = float(input('Qual seria o valor de X:'))
        y = float(input('Qual seria o valor de Y:'))
        z = float(input('Qual seria o valor de Z:'))
        print(f'O volume do cubo sendo x = {x} e Y = {y} é: {vol(x,y,z)}')
    
    elif resp == 4:
        # Exits the program
        break

    else:
        # Handles invalid menu options
        print('!!!COMANDO INVALIDO!!!')