print("1. Divison")
print("2. Multiplication")
print("3. Addition")
print("4. Subtraction")
choice = int(input("Enter your choice:"))
match choice:
    case 1: 
        num1 = int(input("Enter number:"))
        num2 = int(input("Enter number:"))
        ans = num1/num2
        print(ans)
    case 2: 
        num1 = int(input("Enter number:"))
        num2 = int(input("Enter number:"))
        ans = num1 * num2
        print(ans)
    case 3: 
        num1 = int(input("Enter number:"))
        num2 = int(input("Enter number:"))
        ans = num1 + num2
        print(ans)
    case 4: 
        num1 = int(input("Enter number:"))
        num2 = int(input("Enter number:"))
        ans = num1 - num2
        print(ans)
    case _:
        print("Invalid choice!")
        
    