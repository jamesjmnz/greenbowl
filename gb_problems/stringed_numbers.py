result = 0



while True:
    numbers = input("Enter numbers: ") #25 10
    operation = int(input("[1.Addition\n2.Subtraction\n3.Multiplication\4.Division]"))
    splitted_numbers = numbers.split(" ")

   
    for num in splitted_numbers:
        num = int(num)
       

        if operation == 1:
            result += num
            
        elif operation == 2:
            result -= num
            
    
        elif operation == 3:
            result *= num
            

        elif operation == 4:
            result /= num
            

        else:
            print("Please choose 1-4 operations.")
            continue
        
        
    print(result)


    choose = input("Do you want to play again? y/n: ")

    if choose.lower() == "y":
        continue
    elif choose.lower() == "n":
        break




