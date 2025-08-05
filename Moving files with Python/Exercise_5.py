# Initialize empty name variable (unused in the code)
nome = ''
# Define the filename
pack = 'nome.txt'
# Open file in append mode to add names
with open(pack ,'a') as arquivo:
    # Loop 3 times to collect 3 names
    for i in range(3):
        # Ask user for a name
        ask = input(f'Qual seria o {i+1}° nome: ')
        # Write the name with number to file
        arquivo.write(f'{i+1}:{ask}  \n')