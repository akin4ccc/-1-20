# Игра "Угадай число"
import random

print("Угадай число от 1 до 20!")
secret = random.randint(1, 20)
attempts = 0

while True:
    guess = input("Твой вариант: ")
    if not guess.isdigit():
        print("Введи число!")
        continue
    
    guess = int(guess)
    attempts += 1
    
    if guess < secret:
        print("Больше 👆")
    elif guess > secret:
        print("Меньше 👇")
    else:
        print(f"Угадал за {attempts} попыток!")
        break
