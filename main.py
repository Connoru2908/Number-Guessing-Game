import time
import random

def main():
    intro()
    chanceSection()
    attemptsSection()
    tryAgainSection()


def intro():
    print("\nWelcome to the Number Guessing Game")
    time.sleep(2)
    print("I'm thinking of a number between 1-100")
    time.sleep(2)
    print("Guess my number\n")
    time.sleep(2)


def chanceSection():
    global chances
    print("Please select your difficulty level:")
    time.sleep(2)
    print("1. Easy - 10 Chances")
    print("2. Medium - 5 Chances")
    print("3. Hard - 3 Chances\n")

    while True:
        chancesInput = input().capitalize()
        if chancesInput == "1" or chancesInput == "Easy":
            chances = 10
            break
        elif chancesInput == "2" or chancesInput == "Medium":
            chances = 5
            break
        elif chancesInput == "3" or chancesInput == "Hard":
            chances = 3
            break
        else:
            print("Invalid input! Please enter 1, 2 or 3.\n")
            

def attemptsSection():
    global chances
    time.sleep(2)
    randomNumber = random.randrange(0, 100) 
    print("\nPlease give your first guess:\n")
    attempts = 0
    
    while True:
        attemptsInput = int(input())
        attempts += 1
        chances -= 1
        print(f"\nYou have {chances} left.")
        if attemptsInput == randomNumber:
            print(f"\nWell done, you have guessed correctly in {attempts} attempts")
            break
        elif attemptsInput > randomNumber:
            print(f"\nClose! The number is less than {attemptsInput}. Take another guess!\n")
        elif attemptsInput < randomNumber:
            print(f"\nClose! The number is more than {attemptsInput}. Take another guess!\n")
        if chances == 0:
            print("You have ran out of attempts.")
            break
            
def tryAgainSection():
    print("Would you like to try again?\n")  
    
    while True:
        tryAgainInput = input().capitalize()
        if tryAgainInput == "Yes" or tryAgainInput == "Y":
            main()
        elif tryAgainInput == "No" or tryAgainInput == "N":
            print("Thanks for playing!")
            break 
        else:
            print("Invalid input! Please try again!")
main()