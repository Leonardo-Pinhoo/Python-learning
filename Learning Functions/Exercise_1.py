import os

# Function to multiply two numbers
def multi(n1, n2):
    multi = n1 * n2
    return multi

# Function to divide two numbers
def divi(n1, n2):
    divi = n1 / n2
    return divi

# Function to get the remainder of division
def rest(n1, n2):
    rest = n1 % n2
    return rest

# Function to get the integer division result
def valor(n1, n2):
    valor = n1 // n2
    return valor

# Function to calculate the square root of the sum of two numbers
def raiz(n1, n2):
    raiz = (n1 + n2) ** 0.5
    return raiz

# Function to calculate the exponentiation
def expo(n1, n2):
    expo = n1 ** n2
    return expo

print('Bem vindo a cauculadora')  # Welcome message
num1 = int(input('Digite o primeiro numero: '))  # Asks for the first number
num2 = int(input('Digite o segundo numero: '))   # Asks for the second number
os.system('cls')  # Clears the terminal screen (Windows)

# Shows the menu of operations
print('*** Digite o Numero de qual operação você deseja ***')
print('1- Multiplicação')
print('2- Divisão')
print('3- Resto da divisão')
print('4- Valor inteiro da divisão')
print('5- Raiz quadrada')
print('6- Exponencial')
op = int(input())  # Reads the user's choice
os.system('cls')   # Clears the terminal screen again

# Executes the selected operation and prints the result
if op == 1:
    print(f'O valor da multiplicação de {num1} e {num2} = {multi(num1,num2)}')
elif op == 2: 
    print(f'O valor da divisão de {num1} e {num2} = {divi(num1,num2)}')
elif op == 3: 
    print(f'O valor do resto da  divisão de {num1} e {num2} = {rest(num1,num2)}')
elif op == 4: 
    print(f'O valor inteiro da divisão de {num1} e {num2} = {valor(num1,num2)}')
elif op == 5: 
    print(f'O valor da raiz quadrada de {num1} e {num2} = {raiz(num1,num2)}')
elif op == 6: 
    print(f'O valor exponencial de {num1} e {num2} = {expo(num1,num2)}')
else:
    print('!! Comando Invalido !!')  # Prints if the user enters an invalid option