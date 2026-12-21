import random

DEFAULT_OPTIONS = ["rock", "paper", "scissors"]


def load_rating(name: str, filename: str = "rating.txt") -> int:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 2 and parts[0] == name:
                return int(parts[1])
    return 0


def get_defeated_options(option: str, options: list[str]) -> list[str]:
    index = options.index(option)
    rotated = options[index + 1 :] + options[:index]
    half = len(rotated) // 2
    # Первая половина побеждает option, вторая побеждается option
    return rotated[half:]


def main() -> None:
    name = input("Enter your name: ").strip()
    print(f"Hello, {name}")

    rating = load_rating(name)

    raw_options = input().strip()
    if raw_options:
        options = [item.strip() for item in raw_options.split(",") if item.strip()]
    else:
        options = DEFAULT_OPTIONS.copy()

    print("Okay, let's start")

    while True:
        user_choice = input().strip()

        if user_choice == "!exit":
            print("Bye!")
            break

        if user_choice == "!rating":
            print(f"Your rating: {rating}")
            continue

        if user_choice not in options:
            print("Invalid input")
            continue

        computer_choice = random.choice(options)

        if user_choice == computer_choice:
            print(f"There is a draw ({computer_choice})")
            rating += 50
        elif computer_choice in get_defeated_options(user_choice, options):
            print(f"Well done. The computer chose {computer_choice} and failed")
            rating += 100
        else:
            print(f"Sorry, but the computer chose {computer_choice}")


if __name__ == "__main__":
    main()