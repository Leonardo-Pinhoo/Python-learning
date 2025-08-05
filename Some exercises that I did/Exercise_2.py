frase = input('Digite uma frase: ').lower()
# Initialize vowel counter
cont = 0
# Loop through each character in the sentence
for i in frase:
    # Check if current character is a vowel
    if i in 'aeiou':
        cont += 1  # Increment vowel counter

# Display the total number of vowels found
print('Em sua frase tem {} vogais'.format(cont))