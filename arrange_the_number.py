import random

def target_generator():
    target=str(random.randrange(1000,2001))
    return target


def start_game():

    while True:
        try:
            message=int(input("Press 1 for play the game = "))
            if message!=1:
                print("Please Enter 1 for play the game")
            else:
                break
        except ValueError:
            print("Please Enter a valid number according instruction!!!!!!!")
    
    user_input()

def user_input():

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
    target=target_generator()
    game(number,target)
    

def game(n,target):
    count_matched=0
    count=0
    while True:
        count+=1
        if target==n:
            print("Fantastic You play like a genius!!!!!!!!\n")
            print(f"You guess the number in {count} numbers of Guess\n")
            break
        else:
            for i in range(len(target)):
                if target[i]==n[i]:
                    count_matched+=1
        print(f"you Guess {count_matched} digit of the Target correctly\n")
        count_matched=0
        while True:
            n=input("Guess again = ")
            if len(n)==4 and n.isdigit():
                break
            else:
                print("Your number should contain 4 digits")

    play_again()

def play_again():

    while True:
        try:
            message=int(input("<----Please select an option---->\n1 -> Play Again\n2 -> Quit\n"))
            if message==1:
                user_input()
                break
            elif message==2:
                break
            else:
                print("select only these two option\n")
                continue
        except ValueError:
            print("Select only these two option \n")
    return

start_game()
