running_number = 0
running_count = 0
while True:
    num = int(input("Enter a number: "))
    running_number += num
    running_count += 1
    print(running_number)
    average = running_number / running_count
    print(average)
    
    
