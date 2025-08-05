tradutor = {
    'carro' : 'car',      # 'carro' (car) translates to 'car'
    'casa' : 'house',     # 'casa' (house) translates to 'house'
    'laranja' : 'orange', # 'laranja' (orange) translates to 'orange'
    'gato' : 'cat',       # 'gato' (cat) translates to 'cat'
    'peixe' : 'fish',     # 'peixe' (fish) translates to 'fish'
}

# Asks the user to choose a word to translate, showing available keys
resp = input(f'Escolha uma dessas palavras para ver sua tradução para o inglês\n {tradutor.keys()}: ').lower()

# Checks if the chosen word is in the dictionary and prints the translation
if resp in tradutor:
    print(f'A tradução de {resp} é {tradutor[resp]}')
else:
    print('!! Palavra não encontrada !!')  # If the word is not found, prints a