import random 



while True:

    flips = int(input("How many times to flip a coin "))
    heads = 0 
    tails = 0 


    for _ in range(flips):
        if random.randint(0,1) == 0:
            heads += 1
        else: 
            tails += 1

    print("Heads:", heads)
    print("Tails:", tails)


    try_again = input("Try again (y/n): ").lower()
    if try_again != "y":
        break

