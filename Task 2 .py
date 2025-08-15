while True:
    try:
        height = float(input('Enter your height in cm: ')) #  input statement for choosing  the own no.
        if height <= 0:
            print("Height must be a positive number. Please try again.")
            continue
    except ValueError:
        print("Invalid input for height. Please enter a number.")
        continue

    height = height / 100  # convert cm to meters suitable formula for  calculating bmi

    try:
        weight = float(input('Enter your weight in kg: ')) #float and i.e for decimal 
        if weight <= 0:
            print("Weight must be a positive number. Please try again.")
            continue
    except ValueError:
        print("Invalid input for weight. Please enter a number.")
        continue # for skipping the path of the loop inside current iteration and immediate proceed to the next itteration 

    BMI = round(weight / (height ** 2), 2)
    print(f'Your Body Mass Index (BMI) is {BMI}')

    if BMI <= 18.5: #here we have used if statement 
        print('You are underweight.')
        
    elif BMI <= 24.9:#here we have used elif staement
        print('You are healthy.')
        
    elif BMI <= 29.9: # elif statement (they can be used twice for programming )
        print('You are overweight.')
        
    else:
        print('You are obese.') # here we have used else statement ( it can only used single  time )

    user_wants_to_continue = input('Do you want to continue? (yes/no): ').strip().lower() # for continung the calculator further 
    if user_wants_to_continue in ['no', 'n']:
        print('Exiting the program. Stay healthy!')
        break;