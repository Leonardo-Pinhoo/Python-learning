# Initialize variables to store sum of grades and count of grades
notas = 0
qnt_notas_info = 0
# Start infinite loop to collect grades
while True:
    # Ask user to input a grade (or -1 to finish)
    nota = float(input('Informe a nota (-1 para finalizar): '))
    # Check if user wants to exit
    if (nota == -1):
        break
    # Add current grade to total sum
    notas = notas + nota
    # Increment counter of grades entered
    qnt_notas_info = qnt_notas_info + 1
# Check if any grades were actually entered
if qnt_notas_info > 0:
    # Calculate average by dividing sum by count
    media = notas/qnt_notas_info
    # Display number of grades entered
    print(f'Quantidades de notas informadas: {qnt_notas_info}')
    # Display average with 2 decimal places
    print(f'Média: {media:.2f}')
else:
    # Handle case where no grades were entered
    print('Nenhuma nota informada')