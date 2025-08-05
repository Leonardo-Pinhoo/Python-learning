import os
from datetime import date
import datetime
# Define attendance file name
pack = 'presenca.txt'
# Get current date and time
data_ame = datetime.datetime.now()
data_certa = data_ame.strftime('%d-%m-%y')  # Format date as DD-MM-YY
time = data_ame.strftime('%H:%M-%S')  # Format time as HH:MM-SS

# Main menu function
def painel():
    while True:
        os.system('cls')  # Clear console
        print('=== Sistema de presença ===')
        print(' [1] Registrar presença')
        print(' [2] Ver lista de presença')
        print(' [0] Sair')
        # Get user menu choice
        avulso = int(input('Resposta -> '))
        if avulso == 1:
            registro()  # Call registration function
        elif avulso == 2:
            lista()  # Call list viewing function
        else:
            os._exit(0)  # Exit program

# Function to register student attendance
def registro():
         # Open file in append mode to add attendance records
         with open(pack, 'a') as arquivo:  
            arquivo.write('***Lista de alunos presentes***\n')
            os.system('cls')
            print('***Digite "sair" para voltar ao menu inicial***')
            # Loop to collect student names for attendance
            while True:
                nome = input('Nome do aluno presente -> ')
                # Check if user wants to return to main menu
                if nome == 'sair' or nome == 'SAIR':
                    return
                else:
                    # Write student name with date and time to file
                    arquivo.write(f'{nome} - {data_certa} - {time}\n')
                    print('Aluno adicionado')

# Function to display attendance list
def lista():
    os.system('cls')  # Clear console
    # Read and display attendance file content
    with open(pack, 'r') as arquivo:
        lista_pre = arquivo.read()
        print(f'Os alunos que estao presentes na data de {data_certa} são:\n {lista_pre}')
        # Wait for user input to return to menu
        sair = int(input('Caso queira voltar para o menu inicial digite "0" '))
        if sair == 0:
            return

# Start the program by calling main menu
painel()