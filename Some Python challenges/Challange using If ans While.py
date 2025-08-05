# Loop until user gives correct answer
while True:
    # Ask geography question and convert to uppercase for case-insensitive comparison
    quest = input('Qual é a capital da Italia: ').upper()
    # Check if answer is correct
    if quest == 'ROMA':
         print(('Você acertou'))
         break  # Exit loop when correct
    else:
        print('resposta incorreta')  # Continue loop if wrong