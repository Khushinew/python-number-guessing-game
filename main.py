import random

secret_number = random.randint(1,100)

flag = 0

def guess():
    global flag
    global user_number
    user_number=int(input("Enter the number:"))
    

def logic():
    
    if secret_number<user_number:
        print("The number is samller")
        
    elif secret_number>user_number:
        print("The number is bigger")
        
        
    else: 
        global flag
        print("You found your number")
        flag = 1
        


while flag==0:
    guess()
    logic()

print("Game Over")