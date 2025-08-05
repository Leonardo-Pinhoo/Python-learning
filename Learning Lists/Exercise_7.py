lista =[]  # Creates an empty list to store words
while True:
    dados = input('Digite quantas palavras que você quiser (Digite 0 para sair): ')  # Asks the user to enter words (0 to exit)
    if dados == '0':
        break  # Exits the loop if the user enters '0'
    else:
        lista.append(dados)  # Adds the entered word to the list
word = input('Qual palavra você deseja contar: ')  # Asks which word the user wants to count
quant = lista.count(word)  # Counts how many times the word appears in the list
print(f'Sua palavra apareceu {quant} vezes')  # Prints how many times the
