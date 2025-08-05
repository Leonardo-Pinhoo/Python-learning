# Get user input and convert to lowercase for consistent checking
word = input('Digite uma letra: ').lower()

# Check if the character is a vowel
if word in 'aeiou':
    print('Sua letra é uma vogal')
# Check if the character is a consonant
elif word in 'bcdfghjklmnpqrstvwxyz':
    print('Sua letra é uma consoante')
# If neither vowel nor consonant, it's a symbol
else:
    print('Sua letra é um simbolo')
