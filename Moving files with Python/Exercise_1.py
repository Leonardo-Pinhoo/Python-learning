# Define the file path and name
nome_do_arquivo = '20250729\\exemplo.txt'

# Open file in write mode ('w') - creates new file or overwrites existing one
with open(nome_do_arquivo, 'w') as arquivo:
    # Write first line to the file
    arquivo.write('Hello word! \n')
    # Write second line to the file
    arquivo.write('Segunda linhda de texto. \n')
