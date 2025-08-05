opção = 'editar'  # Sets the variable 'opção' to 'editar'

# Uses match-case (Python 3.10+) to select an action based on the value of 'opção'
match opção:
    case 'novo':
        print('Criar novo arquivo')  # Prints "Create new file" if option is 'novo'
    case 'abrir':
        print('Abrir arquivo existente')  # Prints "Open existing file" if option is 'abrir'
    case 'editar':
        print('Editar um arquivo')  # Prints "Edit a file" if option is 'editar'
    case __:
        print('Opção invalida')  # Prints "Invalid option" if none of

