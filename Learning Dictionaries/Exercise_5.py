classe = {}  # Creates an empty dictionary to store student names and their grades
media  = 0   # Initializes the variable to calculate the sum of grades

# Loops 3 times to get student names and grades
for i in range(3):
    name = input('Qual o nome do aluno: ')  # Asks for the student's name
    nota = float(input(f'Qual a nota de {name}: '))  # Asks for the student's grade
    media += nota  # Adds the grade to the total
    classe[name] = nota  # Stores the student's name and grade in the dictionary

print(f'A media da turma foi {media/3}')  # Prints the class average
print(classe)  # Prints the dictionary with all students and their
