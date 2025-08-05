numero = 2  # Sets the variable 'numero' to 2

# Uses match-case (Python 3.10+) to check the value of 'numero'
match numero:
    case 1:
        print('Um')      # Prints "Um" (One) if numero is 1
    case 2:
        print('Dois')    # Prints "Dois" (Two) if numero is 2
    case 3:
        print('Tres')    # Prints "Tres" (Three) if numero is 3
    case __:
        print('Outro numero')  # Prints "Outro numero" (Other number) if none of the above
