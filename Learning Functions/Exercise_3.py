def nomeDafuncao(parametro):
    # Prints the value received as a parameter
    print(f'Esta função recebeu {parametro} como parâmetro. ')
    # Prints the type of the parameter
    print(f'O tipo deste parâmetro é: {type(parametro)}')
    # Returns a string message
    return '\nCurso de python é top!'

valor = False  # Assigns the boolean value False to the variable 'valor'

print(nomeDafuncao(valor))  # Calls the function with 'valor' and prints
