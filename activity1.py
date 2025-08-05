import random
number=str(random.randint(10,20))
print("i will generate a number between 10 to 20. and you have to guess the number!")
print("the game ends when you get 1 hero!")
while True:
    guess= input("give me your best guess \ n")
    if number==guess:
        print("you win the game")
        print("The number was", number)
        break
    else: print("Your guess isn't quite right, try again. \n")
