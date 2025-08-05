# Initialize variables
soma = 0         # Sum of all numbers
maior= 0         # Largest number found
menor = 99999999 # Smallest number found (initialized to large value)

# Collect 7 numbers from user
for i in range(7):
    num = int(input('Digite um valor: '))
    # Check if current number is larger than current maximum
    if num > maior :
        maior = num 
    # Check if current number is smaller than current minimum
    if num < menor:
        menor = num 
    # Add current number to sum
    soma  += num

# Display results
print('O maior valor foi {}'.format(maior))
print('O menor numero foi {}'.format(menor))
print('A media dos valores foi {}'.format(soma/7))