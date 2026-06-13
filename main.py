import random 

print("Levels:\n1.easy\n2.Medium\n3.Hard")
level = input("Enter your difficulty level:")

if (level=="easy" or level =="Easy"):
      print("You get 10 Attempts")
      i=10
elif (level=="medium" or level=="Medium"):
      i=7
      print("You get 7 attempts")
else:
      i=4
      print("You get 4 Attempts")

secret_number = random.randint(1,100)

attempts = 0

def guess():
    return int(input("Enter the number:"))

while i!=0:
    user_number = guess()
    attempts += 1
    i-=1
    if secret_number > user_number:
            print("The number is bigger")
    elif secret_number < user_number:
            print("The number is samller")
    else:
        print("You found your number")
        break

if user_number==secret_number:
    print("Attempts:", attempts)
    print("Game Over")
else:
      print("Attempts over")
      print("Try again")