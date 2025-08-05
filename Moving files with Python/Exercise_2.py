# Define the file path and name (same file as Exercise 1)
nome_do_arquivo = '20250729\\exemplo.txt'

# Open file in append mode ('a') - adds content to end of existing file
with open(nome_do_arquivo, 'a') as arquivo:
    # Add a new line at the end of the file
    arquivo.write('Linha adicionada no final do arquivo \n')