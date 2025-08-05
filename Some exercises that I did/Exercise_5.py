# Initialize variables for age sums and counters
id_med_mu = 0    # Sum of female ages
id_med_ho = 0    # Sum of male ages
id_med_gru = 0   # Sum of all ages
quant_ho = 0     # Count of males
quant_mu = 0     # Count of females
mu = 0           # Average age of females
hom = 0          # Average age of males

# Collect data for 5 people
for i in range(5):
    # Get age input
    idade = int(input('Digite a sua idade: '))
    # Get gender input and convert to lowercase
    sexo = input('Digite o seu sexo (M/F):  ').lower()
    
    # Process male data
    if sexo == 'm':
        id_med_ho += idade   # Add to male age sum
        quant_ho += 1        # Increment male counter

    # Process female data
    elif sexo == 'f':
        id_med_mu += idade   # Add to female age sum
        quant_mu += 1        # Increment female counter
    
    # Calculate averages (note: this logic has issues in original code)
    if quant_ho == 0:
          id_med_ho == quant_ho  # This line has no effect (should use =)
          mu = id_med_mu / quant_mu

    elif quant_mu == 0:
          id_med_mu == quant_mu  # This line has no effect (should use =)
          hom =id_med_ho / quant_ho
    
    # Calculate total age sum
    id_med_gru = id_med_ho + id_med_mu   

# Display results
print('A idade media dos homens é {}'.format(hom))
print('A idade media das mulheres é {}'.format(mu))
print('A idade media do grupo é {}'.format(id_med_gru/5))
