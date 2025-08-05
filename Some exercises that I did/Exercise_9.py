# Initialize counters for each temperature category
quant_nor = 0     # Count of normal temperatures
quant_febri = 0   # Count of febrile temperatures
quant_febre = 0   # Count of fever temperatures
quant_alta = 0    # Count of high fever temperatures
quant_morto = 0   # Count of lethal temperatures

# Initialize sum variables for calculating averages
temp_med_nor = 0    # Sum of normal temperatures
temp_med_febril = 0 # Sum of febrile temperatures
temp_med_febre = 0  # Sum of fever temperatures
temp_med_alta = 0   # Sum of high fever temperatures
temp_med_morto = 0  # Sum of lethal temperatures

# Initialize average variables
nomal = 0   # Average normal temperature
febril = 0  # Average febrile temperature
febre = 0   # Average fever temperature
alta = 0    # Average high fever temperature
morto  = 0  # Average lethal temperature

# Main loop to collect temperature data
while True:
    # Get temperature input (000 to exit)
    temp = int(input("Qual sau temperatura atual (Digite sair para 000): "))
    # Check for exit condition
    if temp == 000: 
        break
    else:       
        # Categorize temperature and update counters/sums
        # Normal temperature range (35-37.2°C)
        if temp <= 37.2 and temp > 35:
            print('Sua temperatura está normal')
            quant_nor +=1
            temp_med_nor += temp

        # Febrile state (37.3-38°C)
        elif temp >= 37.3 and temp <= 38:
             print('Você etsá em estado febril')
             quant_febri +=1
             temp_med_febril += temp

        # Fever (38.1-39°C)
        elif temp > 38 and temp <= 39:
            print('Você esta com febre ')
            quant_febre +=1
            temp_med_febre += temp

        # High fever (39.1-43.4°C)
        elif temp > 39 and temp < 43.5:
            print('Você está com febre alta ')
            quant_alta +=1
            temp_med_alta += temp

        # Lethal temperature (below 30°C or 43.5°C and above)
        elif temp <30 or temp >= 43.5:
            print('!!!!Você está morto!!!!')
            quant_morto +=1
            temp_med_morto += temp

        # Calculate averages for each category (if count > 0)
        if quant_nor > 0:
            normal = temp_med_nor/quant_nor
        
        if quant_febri > 0:
            febril = temp_med_febril/quant_febri
        
        if quant_febre > 0:
            febre = temp_med_febre/quant_febre
        
        if quant_alta > 0:
            alta = temp_med_alta/quant_alta
        
        if quant_morto > 0:
            morto = temp_med_morto/quant_morto

# Display final statistics for all temperature categories
print(f'A quantidade de pessoas com temperatura normal é: {quant_nor} e a media foi {normal}')
print(f'A quantidade de pessoas com feril é: {quant_febri} e a media foi {febril}')
print(f'A quantidade de pessoas com febre é: {quant_febre} e a media foi {febre}')
print(f'A quantidade de pessoas com febre alta é: {quant_alta} e a media foi {alta}')
print(f'A quantidade de pessoas que estão mortas é: {quant_morto} e a media foi {morto}')