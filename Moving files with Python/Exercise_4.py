nome_do_arquivo = '20250729\\exemplo4.txt'

# First, create a file with three lines
with open(nome_do_arquivo, 'w') as arquivo:
    arquivo.write('Primeira \n')
    arquivo.write('Segunda \n')
    arquivo.write('Terceira \n')

# Then read the file using different readline() methods
with open(nome_do_arquivo, 'r') as arquivo:
    # Read entire first line
    linha = arquivo.readline()
    print(f'1: {linha}')

    # Read only 5 characters from current position
    linha = arquivo.readline(5)
    print(f'2: {linha}')

    # Read up to 10 characters from current position
    linha = arquivo.readline(10)
    print(f'3: {linha}')

    # Read up to 10 characters from current position
    linha = arquivo.readline(10)
    print(f'4: {linha}')