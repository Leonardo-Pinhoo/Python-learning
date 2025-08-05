bancos = ['Banco do brasil', 'Caixa', 'Santander']  # Creates a list with three bank names
print(bancos)  # Prints the initial list
bancos[1] = 'Itaú'  # Changes the second item ('Caixa') to 'Itaú'
print(bancos)  # Prints the updated list
bancos[-1] = 'C6'  # Changes the last item ('Santander') to 'C6'
print(bancos)  # Prints the updated list
bancos = bancos + ['Bradesco', 'Nubanks']  # Concatenates two more banks to the list
print(bancos)  # Prints the updated list
bancos += ['Safra']  # Adds 'Safra' to the end of the list using +=
print(bancos)  # Prints the final