#1
while True:
    age_input = input("Enter your age (or type 'stop' to quit): ")

    if age_input.lower() == "stop":
        print("Program stopped.")
        break

    age = int(age_input)

    if age < 18:
        print("You are a minor.")
    elif age <= 60:
        print("You are an adult.")
    else:
        print("You are a senior citizen.")

#2
while True:
    vehicle = input("Enter the name of a vehicle: ")

    if vehicle.lower() == "bus":
        print("Finally, the wait is over.")
        break
    else:
        print("Waiting...")

#3
Ratings=['4+', '9+', '12+', '17+', '4+', '12+', '4+', '9+', '17+', '12+', '4+', '17+'] 
content_ratings={}

for rating in Ratings:
    if rating in content_ratings:
        content_ratings[rating] += 1
    else:
        content_ratings[rating] = 1

print(content_ratings)



#4
import random
secret_number = random.randint(1, 10)
attempts = 0

print("Guess a number between 1 and 10")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Guess higher!")
    elif guess > secret_number:
        print("Guess lower!")
    else:
        print(f"Congratulations! You guessed the correct number: {secret_number}")
        print(f"It took you {attempts} attempt(s) to guess the number.")
        break

#5
username_ = "admin"
password_ = "1234"

attempts = 0

while attempts < 3:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == username_ and password == password_:
        print("Login successful")
        break
    else:
        attempts += 1
        print("Invalid credentials, try again")

if attempts == 3:
    print("Too many failed attempts")


#6
import random
while True:
    num1 = random.randint(1, 30)
    num2 = random.randint(1, 30)

    while True:
        answer = input(f"What is {num1} × {num2}? (or type 'exit' to quit): ")

        if answer.lower() == "exit":
            print("Quiz ended.")
            exit()

        if int(answer) == num1 * num2:
            print("Correct!")
            break  
        else:
            print("Incorrect, try again.")



#7.
count = 0

while count < 3:
    name = input("Enter a name: ")

    if name.lower() == "good luck":
        count += 1

        if count < 3:
            print(f"You typed the same word {count} time(s).")
        else:
            print("You typed good luck three times.")



#8
import random
secret_number = random.randint(1, 50)

attempts = 7

while attempts > 0:
    guess = int(input(f"Guess the number (1-50). Attempts left: {attempts}: "))

    if guess == secret_number:
        print("Congratulations! You guessed the number correctly.")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    attempts -= 1

if attempts == 0:
    print(f"Out of attempts! The number was {secret_number}.")



#9

current_floor = 1

print("Elevator starts on Floor 1.")

while True:
    try:
        destination = int(input("\nEnter destination floor (0 to exit): "))

        if destination == 0:
            print("Goodbye! Elevator system shutting down.")
            break

        if destination > current_floor:
            print(f"Going up from Floor {current_floor} to Floor {destination}.")
        elif destination < current_floor:
            print(f"Going down from Floor {current_floor} to Floor {destination}.")
        else:
            print(f"You are already on Floor {current_floor}.")

        current_floor = destination
    except ValueError:
        print("Invalid input. Please enter a valid floor number.")



#10
player1_score = 0
player2_score = 0

while True:
    print("\n--- New Round ---")

    player1 = input("Player 1 (rock/paper/scissor): ").lower()
    player2 = input("Player 2 (rock/paper/scissor): ").lower()

    if player1 == player2:
        print("It's a tie!")

    elif ((player1 == "rock" and player2 == "scissor") or
          (player1 == "paper" and player2 == "rock") or
          (player1 == "scissor" and player2 == "paper")):
        player1_score += 1
        print("Player 1 wins this round!")

    else:
        player2_score += 1
        print("Player 2 wins this round!")

    print(f"Score -> Player 1: {player1_score} | Player 2: {player2_score}")

    if player1_score == 5:
        print("\nPlayer 1 won the game!")
        break

    if player2_score == 5:
        print("\nPlayer 2 won the game!")
        break



#11
i = 1
j = 49

while i <= 49:
    print(i, "-", j)
    i += 1
    j -= 1



#12
num = int(input("Enter a number: "))

total = 0
i = 1

while i <= num:
    total += i
    i += 1

print("Sum =", total)



#13
i = 65  
while i <= 90:  
    print(chr(i), end=" ")
    i += 1


#14
number = [2, 40, 21, 31, 10, 7, 5]

print("Numbers below 20 are:")

for num in number:
    if num < 20:
        print(num)







