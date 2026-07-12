import random

rolldice = input("Do you want to roll the dice? (Y/N): ")

while rolldice.lower() == 'y':

    print("Your number is", str(random.randint(1, 6)))
    rollagain = input("Do you want to roll again? (Y/N): ")

    if rollagain.lower() == 'n':
        break