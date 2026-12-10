import random

player_1 = "Alex"
player_2 = "Artem"

pencils = 0
while True:
    pencils_input = input("How many pencils would you like to use:\n")
    if not pencils_input.isdigit():
        print("The number of pencils should be numeric")
        continue
    pencils = int(pencils_input)
    if pencils == 0:
        print("The number of pencils should be positive")
        continue
    break

while True:
    current_player = input(f"Who will be the first ({player_1}, {player_2}):\n")
    if current_player not in (player_1, player_2):
        print(f"Choose between '{player_1}' and '{player_2}'")
        continue
    break

print("|" * pencils)
print(f"{current_player} is going first!")

while pencils > 0:
    print(f"{current_player}'s turn:")

    taken = 0
    if current_player == player_2:
        if pencils % 4 == 0:
            taken = 3
        elif pencils % 4 == 3:
            taken = 2
        elif pencils % 4 == 2:
            taken = 1
        else:
            taken = random.randint(1, 3)
        print(taken)
    else:
        while True:
            move_input = input()
            if move_input not in ("1", "2", "3"):
                print("Possible values: '1', '2' or '3'")
                continue
            candidate = int(move_input)
            if candidate > pencils:
                print("Too many pencils were taken")
                continue
            taken = candidate
            break

    pencils -= taken

    if pencils == 0:
        winner = player_2 if current_player == player_1 else player_1
        print(f"{winner} won!")
        break

    print("|" * pencils)
    current_player = player_2 if current_player == player_1 else player_1