import random
num = random.randint(1,50)

guess= int(input("GUESS THE NUMBER : "))
count  = 1

while guess !=num:
    if guess < num:
       print("GUESS HIGHER")
    else :
        print("GUESS LOWER")
    guess = int(input("GUESS THE NUMBER : "))
    count+=1
print("CORRECT NUMBER")            
