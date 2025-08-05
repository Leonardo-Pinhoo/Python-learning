nota = float(input('Qual foi a sua nota: '))  # Asks the user for their grade
if nota == 10:  # Checks if the grade is exactly 10
    print('Sua nossa foi exelente')  # Prints "excellent" message
elif nota <= 10 and nota > 7:  # Checks if the grade is between 8 and 10 (not including 10)
    print('Sua nota foi boa')  # Prints "good" message
elif nota == 7:  # Checks if the grade is exactly 7
    print('Sua nota foi satisfatoria')   # Prints "satisfactory" message
elif nota >= 6 and nota <= 7:  # Checks if the grade is between 6 and 7 (including 6 and 7)
    print('Pua nota foi ruim')  # Prints "bad" message
else:
    print('Sua nota foi pessima')  # Prints "very bad" message for grades