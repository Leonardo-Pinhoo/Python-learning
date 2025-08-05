lista = [4,5,3,5]  # Creates a list with initial values
print(f'Lista inicial:  {lista}')
lista.append(2)  # Adds the value 2 to the end of the list
print(f'Acrescenta um item na lista: {lista}')
lista.insert(2,-3)  # Inserts the value -3 at index 2
print(f'Ele acrescenta o -3 na posição 2 da lista: {lista}')
lista.remove(4)  # Removes the first occurrence of the value 4
print(f'Ele remove o 4 da lista: {lista}')          
lista.sort()  # Sorts the list in ascending order
print(f'Ordena a lista de forma crescente: {lista}')
lista.reverse()  # Reverses the list (descending order)
print(f'Ordena a lista de forma decrescente: {lista}')
qnt = lista.count(5)  # Counts how many times 5 appears in the list
print(f'Conta quantas vezes aparece na lista: {qnt}')
exc = lista.pop()  # Removes and returns the last item of the list
print(f'Pop remove o ultimno item da lista: {lista}')
print(f'Item removido da lista: {exc}')
del lista[2]  # Deletes the item at index 2
print(f'Ele exclui o item da lista na posição indicada: {lista}')
del lista[2:5]  # Deletes a specific range of items (from index 2 to 4)
print(F'Apaga uma faixa especifica: {lista}')
lista.clear()  # Removes all items from the list
print(f'Limpa a lista: {lista}')