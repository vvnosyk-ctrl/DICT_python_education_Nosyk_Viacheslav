import random

while True:
    print("Which level do you want? Enter a number:")
    print("1 - simple operations with numbers 2-9")
    print("2 - integral squares of 11-29")
    user_level = input("> ")
    try:
        level = int(user_level)
        if level in (1, 2):
            break
        print("Incorrect format.")
    except ValueError:
        print("Incorrect format.")

right_count = 0

for _ in range(5):
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(["+", "-", "*"])
        print(f"{a}{op}{b}")
        if op == "+":
            expected = a + b
        elif op == "-":
            expected = a - b
        else:
            expected = a * b
    else:
        num = random.randint(11, 29)
        print(num)
        expected = num ** 2

    while True:
        user_input = input("> ")
        try:
            answer = int(user_input)
            break
        except ValueError:
            print("Incorrect format.")

    if answer == expected:
        print("Right!")
        right_count += 1
    else:
        print("Wrong!")

print(f"Your mark is {right_count}/5.")

save = input("Would you like to save your result to the file? Enter yes or no.\n> ")
if save in ("yes", "YES", "y", "Yes"):
    name = input("What is your name?\n> ")
    if level == 1:
        desc = "simple operations with numbers 2-9"
    else:
        desc = "integral squares of 11-29"
    with open("results.txt", "a", encoding="utf-8") as f:
        f.write(f"{name}: {right_count}/5 in level {level} ({desc}).\n")
    print('The results are saved in "results.txt".')