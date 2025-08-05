# Define the filename
pack = 'nome.txt'
print('Esses são os nomes que estão no arquivo nomes.txt:  \n')
# Open file in read mode
with open(pack ,'r') as arquivo:
    # Read all content from file
    conteudo = arquivo.read()
    # Display the content
    print(conteudo)

print("\n" + "="*50 + "\n")

# Exercise_7.py
# This program copies content from one file to another
# Define source filename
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