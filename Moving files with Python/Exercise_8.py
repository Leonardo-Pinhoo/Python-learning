import os
from datetime import date
# Get current date
data = date.today()
# Initialize counter for students
soma = 0
# Define filename
arq = 'arquivo.txt'
# Create file and write header with current date
with open(arq, 'w') as arquivo:
    arquivo.write(f'                  {data}\n' )
    arquivo.write('*** Lista feita para o nome e nota dos alunos ***\n')
    # Loop to collect student names and grades
    while True:
        print('Digite "sair" no campo de nome para sair')
        # Get student name
        nome = input('Qual seria o nome do aluno(a)?  ')
        # Check if user wants to exit
        if nome == 'sair' or nome == 'SAIR':
            arquivo.close()
            os.system('cls')  # Clear console screen
            break
        else:
            # Increment student counter
            soma += 1
            # Get student grade
            nota = int(input(f'Qual seria a nota de(a) {nome}? '))  
            # Write student info to file
            arquivo.write(f'{soma}: {nome}')
            arquivo.write(f' = {nota} \n' )
            os.system('cls')  # Clear console screen
       
# Read and display the final file content
with open(arq ,'r') as arquivo:
    conteudo = arquivo.read()
    print(f'O conteudo do seu arquivo .txt foi:\n{conteudo}')