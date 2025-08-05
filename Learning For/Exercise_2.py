numeros = [1,2,3,10,12]  # List of numbers to iterate through
for numero in numeros:
    if numero == 10:     # If the current number is 10, exit the loop
       break
    print('Número: {}'.format(numero))  # Prints the current number
else:
    print('Acabou')  # This will only print if the loop