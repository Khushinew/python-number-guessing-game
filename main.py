import random 

secret_number = random.randint(1,100)

def guess():
    return int(input("Enter the number:"))

while True:
    user_number = guess()

    if secret_number > user_number:
        print("The number is bigger")
    elif secret_number < user_number:
        print("The number is samller")
    else:
        print("You found your number")
        break

print("Game Over")