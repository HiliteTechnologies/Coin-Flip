import random
def guess_number():
    number = random.randint(1,100)
    guess = None 
    attempts = 0
    print("Im thinkg if a number between 1 and 100. Can you guess45 it?")

    while guess != number:
        guess = int(input("Your guess?"))
        attempts +=1
        if guess < number:
            print("Too Low")
        elif guess > number: 
            print("Too High")    
        else:
            print(f"congrats you got it in {attempts} tries!")    

if __name__ == "__main__": 
    guess_number()