tupla = 'azul', 'verde', 'vermelho', 'roxo', 'laranja', 'preto'  # Creates a tuple with six color names
cor_1, cor_2, *cores = tupla  # Unpacks the first two colors into 'cor_1' and 'cor_2', and the rest into the list 'cores'
print(cor_1)   # Prints the first color
print(cor_2)   # Prints the second color
print(cores)   # Prints the