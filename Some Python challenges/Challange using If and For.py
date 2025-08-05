# Initialize counters for correct and incorrect answers
acertos=0  # Count of correct answers
erros=0    # Count of wrong answers

# Get the multiplication table number to practice
num = int(input('Qual numero você gostaria de treinar a tabuada: '))

# Quiz loop - ask 11 questions (0 to 10)
for i in range (11):
    # Ask multiplication question
    resp = int(input(f'Vamos lá: quanto é {num} X {i}: '))
    # Check if answer is correct
    if resp == num*i:
        print('Correto')
        acertos+=1  # Increment correct answers
    else:
        # Show correct answer and increment wrong answers
        print(f'Que pena, você errou, a resposta certa seria {num*i}')
        erros+=1

# Display final score
print(f'Você teve {acertos} acertos e {erros} erros')