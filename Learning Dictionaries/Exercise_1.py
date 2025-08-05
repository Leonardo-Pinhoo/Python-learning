# This program demonstrates basic dictionary operations in Python.

aluno = {
    'nome' : 'Ronaldo',      # 'nome' (name) key with value 'Ronaldo'
    'nota' : 10,             # 'nota' (grade) key with value 10
    'situação' : 'aprovado', # 'situação' (status) key with value 'aprovado' (approved)
}

# Prints all the keys in the dictionary
print(f'Chaves em dicionarios: {aluno.keys()}')

# Prints all the values in the dictionary
print(f'Valores em dicionarios: {aluno.values()}')

# Prints all the key-value pairs (items) in the dictionary
print(f'Itens em dicionarios: {aluno.items()}')