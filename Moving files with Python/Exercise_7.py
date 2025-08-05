pack = 'nome.txt'
# Define destination filename
copy = 'copia.txt'
print('Os nomes escritos no arquivo nome.txt para o arquivo copia.txt')
# Read content from source file
with open(pack ,'r') as arquivo:
    conteudo = arquivo.read()

# Write content to destination file
with open(copy ,'w') as arquivo:
    arquivo.write(conteudo)