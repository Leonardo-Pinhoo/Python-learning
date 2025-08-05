# Loop until valid password is entered
while True:
    # Get username
    nome = input('Qual é o seu nome: ')
    # Get password
    senha = input('Digite suas senha: ')
    # Check if password equals username (security violation)
    if senha == nome:
        print('!!!SUA SENHA NÃO PODE IGUAL AO SEU NOME!!!')
    else:
        # Password is valid, exit loop
        print('Sua senha está correta')
        break