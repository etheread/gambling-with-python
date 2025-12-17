#so we need a gambling machine
#we need an input with the amount of their deposit and we need to store it so we can add or decrease it leater
#we need to bet it on either 1 2 or 3

import random

#deposit thing

deposit = int(input("write the amount that you will be depositing:"))
print("your deposit is ",deposit)

deposit2 = int(deposit)



game = input("choose the game that you want to play between choosing three and coinflip")

#spining function
def coinFlip():
    oponent = random.randrange(1,3)
    oponent1 = ""
    choice = input("choose what you will be betting on etiher heads or tails")
    dep = int(input("write how much you will be betting"))
    global fullDep
    fullDep = deposit

    if oponent == 1:
        oponent1 = "heads"
    else:
        oponent1 = "tails"

    if choice == "heads" and oponent1 == "heads":
        print("you won")
        fullDep += dep
        print(fullDep)
    else:
        print("you lost")
        fullDep -= dep
        print(fullDep)

if game == "choose a three":
    choose = int(input("choose the number that you will be beating on between 1 2 and 3"))
    amount = int(input("write how much you will bet"))
    if choose == 1 or choose == 2 or choose ==3 :
        def spin():
            global options
            options = random.randrange(1,4)
            print(options)
        spin()
        if options == choose:
            global won
            won = "you won"
            print(won)
            deposit += amount
            print(deposit)
        else:
            global lost
            lost = "you lost"
            print(lost)
            deposit -= amount
            print(deposit)
elif game == "coinflip":
    coinFlip()
else:
    print("you choose the wrong number next time choose betwenn 1 2 and 3")



cont = input("would you like to continue write yes or no")

if cont == "yes" or cont == "Yes":
    while True:
        amount1 = int(input("write the amount that you will be betting"))
        choose1 = int(input("choose the number you will be betting on"))
        spin()
        if options == choose1:
            print("you won")
            deposit += amount1
            print(deposit)
        else:
            print("you lost")
            deposit -= amount1
            print(deposit)
            break
else:
    print("you decided not to continue")
