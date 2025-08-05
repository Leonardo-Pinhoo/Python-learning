# Get reservoir dimensions from user
alt = float(input('Qual a altura do seu reservatório (em cm): '))
lar = float(input('Qual a largura do seu reservatório (em cm): '))
comp =  float(input('Qual comprimento do seu reservatório (em cm): '))
# Get daily water consumption
cons = float(input('Qual o seu consumo medio de agua diario: '))

# Calculate reservoir capacity in liters (convert from cm³ to liters)
capacidade = (alt*lar*comp)/1000
# Calculate how many days the reservoir will last
autonomia = ((alt*lar*comp)/1000)/cons

# Display calculated values
print('O seu reservatório tem uma capacidade de {} litros '.format(capacidade))
print('A autonomia do seu reservatório é de {} dias'.format(autonomia))

# Classify consumption level based on reservoir autonomy
if autonomia < 2 :
    print('Seu consumo foi classificado como elevado')      # High consumption (less than 2 days)
elif autonomia >=2 and autonomia <=7:
    print('Seu consumo foi classificado como moderado')     # Moderate consumption (2-7 days)
elif autonomia >7:
    print('Seu consumo foi classificado como reduzido')     # Low consumption (more than 7 days)