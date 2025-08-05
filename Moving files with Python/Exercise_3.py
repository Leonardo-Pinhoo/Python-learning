# Define the file path and name
nome_do_arquivo = '20250729\\exemplo.txt'

# Open file in read mode ('r') - reads content from file
with open(nome_do_arquivo, 'r') as arquivo:
    # Read all content from the file
    conteudo = arquivo.read()
# Print the content to console
print(conteudo)
