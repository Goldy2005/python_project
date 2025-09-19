#Guess the number game

import random

def target_num():
    target=random.randint(1,100)
    return target


count=0
message=int(input("Press 1 for play the game  "))
aim=target_num()
if message == 1:
    while message == 1 :
       
        try:
             number=int(input("Guess the  number  =  "))
        except ValueError:
            print("Please enter a valid integer")
            continue
        if number>0 and number<100 :
            if number==aim:
                count+=1
                print("\nFantastic YOU guess the right number !!!!!!!!  ")
                print(f"You guess the number in {count} number of guesses  ")
                print()
                count=0
                aim=target_num()
                print("You played this game like a genius")
                while True:
                    try:
                        message=int(input("<----Please select an option---->\n1 -> Play Again\n2 -> Quit \n "))
                        if message == 1:
                          break
                        elif message ==2:
                            message=0
                            break
                    except ValueError:
                        print("Please enter a valid integer")
            elif number>aim:
                count+=1
                print("Guess little bit more lower number  ")
            elif number<aim:
                count+=1
                print("Guess little bit more higher number ")
        else:
            print("Please guess an psitive number between 1-100 ")


    
    
