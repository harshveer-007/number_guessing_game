# Number Guessing Game:
import random
def guessing_game():
    number = random.randint(0, 100)
    x = ""
    while True:
        try:
            x = int(input("Choose any number between 0 to 100: "))
            if x != number:
                if x > number:
                    print("Too High")
                elif x < number:
                    print("Too Low")
            else:
                print("Just Right")
        except ValueError:
            print("Please enter a valid number!")
        
guessing_game()
            
    
    
