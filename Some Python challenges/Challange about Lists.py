# Initialize empty lists and sum variable
lista = []  # Main list to store all numbers
soma = 0    # Sum of all numbers
par = []    # List to store even numbers
impar = []  # List to store odd numbers

# Collect numbers from user
while True:
    num = int(input('Digite quantos numeros quiser (Digite 0 para sair): '))
    # Check if user wants to exit
    if num ==0:
        break
    else:
        # Add number to main list
        lista.append(num)
        # Add to running sum
        soma += num

# Separate numbers into even and odd lists
for i in lista:
    # Check if number is even
    if i%2 == 0:
        par.append(i)  # Add to even numbers list
    else:
        impar.append(i)  # Add to odd numbers list

# Sort both lists in ascending order
impar.sort()  # Sort odd numbers
par.sort()    # Sort even numbers

# Display results
print(f'OS numeros pares foram: {par}')
print(f'Os numeros impares foram: {impar}')
print(f'A soma dos numeros da primeira lista foram: {soma}')
