import random
random = random.randint(0,50)
while 1:
    number = int(input("Guess the number: "))
    try:
        if number == random:
            print("Correct guess")
            break
        else:
            print("Incorrect guess!")
    except:
        print("Inalid number! Choose number betweeen 0 and 50.")
print("The number was",random)