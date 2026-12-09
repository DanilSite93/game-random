import random

print('Ты зашел в игру "Угадай число!"')
print("Твоя задача угадать число от 1 до 100")
r = random.randint(1, 100)
attempts = 7

while attempts > 0:
    attempts = attempts - 1
    user = int(input("Введи число:"))
    if user == r:
        print("Ты угадал!")
    else:
        print("Ты не утгадал!")
        if r > user:
            print("Загаданное число больше")
            break
        else:
            print("Загаданное число меньше")
print("Загаданное число", r)