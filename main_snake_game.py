import random

computer = random.choice([-1, 0, 1])

youstr = input("Enter your choice (s for snake, w for water, g for gun): ")

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}

you = youDict[youstr]

print(f"You chose {reverseDict[you]}")
print(f"Computer chose {reverseDict[computer]}")

if computer == you:
    print("It is a Draw")

elif computer == -1 and you == 1:
    print("You Win!")

elif computer == 1 and you == -1:
    print("You Lose")

elif computer == 0 and you == -1:
    print("You Win!")

elif computer == -1 and you == 0:
    print("You Lose")

elif computer == 1 and you == 0:
    print("You Win!")

elif computer == 0 and you == 1:
    print("You Lose")

else:
    print("Something went wrong")
