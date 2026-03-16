import random

number=random.randint(1,100)
a=-1
guesses=0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")

while( a != number):
    guesses +=1
    a=int(input("Guess the number:"))
    
    if  a > number :
        print("enter a small number plz")
    
    elif  a < number:
        print("Enter a larger number plz")

    else:
        print("GOOD JOB...!")
        print("You find the correct number")
        print(f"you have guess the number {number} correctly in {guesses} guesses  ")