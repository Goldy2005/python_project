import random

def target_generator():
    target=str(random.randrange(1000,2001))
    return target
    
count=0
count_matched=0
while True:
    try:
        message=int(input("Press 1 for play the game = "))
        if message!=1:
            print("Please Enter 1 for play the game")
        else:
            break
    except ValueError:
        print("Please Enter a valid number according instruction!!!!!!!")

while message==1:
    target=target_generator()
    while True:
        try:
            number=int(input("Guess any number between 1000 - 2000 = "))
            if number>=1000 and number<=2000:
                number=str(number)
                break
            else:
                print("Guess the number which is greater than 1000 and lower than 2000")
        except ValueError:
            print("Please Enter a valid integer number")
            
    while True:
        count+=1
        if target==number:
            print("Fantastic You play like a genius!!!!!!!!\n")
            print(f"You guess the number in {count} numbers of Guess\n")
            break
        else:
            for i in range(len(target)):
                if target[i]==number[i]:
                    count_matched+=1
        print(f"you Guess {count_matched} digit of the Target correctly\n")
        count_matched=0
        while True:
            number=input("Guess again = ")
            if len(number)==4:
                break
            else:
                print("Your number should contain 4 digits")
    
    
    while True:
        try:
            message=int(input("<----Please select an option---->\n1 -> Play Again\n2 -> Quit\n"))
            if message==1:
                target=target_generator()
                count=0
                break
            elif message==2:
                message=0
                break
            else:
                print("select only these two option\n")
                continue
        except ValueError:
            print("Select only these two option \n")






