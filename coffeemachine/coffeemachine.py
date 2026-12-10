class CoffeeMachine:
    RECIPES = {
        "1": {"water": 250, "milk": 0, "beans": 16, "cups": 1, "cost": 4},
        "2": {"water": 350, "milk": 75, "beans": 20, "cups": 1, "cost": 7},
        "3": {"water": 200, "milk": 100, "beans": 12, "cups": 1, "cost": 6},
    }

    def __init__(
        self,
        water: int = 400,
        milk: int = 540,
        beans: int = 120,
        cups: int = 9,
        money: int = 550,
    ) -> None:
        self.water = water
        self.milk = milk
        self.beans = beans
        self.cups = cups
        self.money = money
        self.state = "choosing_action"
        self.is_running = True
        self._prompt_action()

    def _prompt_action(self) -> None:
        print("Write action (buy, fill, take, remaining, exit):")

    def _print_remaining(self) -> None:
        print("The coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")

    def _handle_buy(self, choice: str) -> None:
        if choice == "back":
            return
        recipe = self.RECIPES.get(choice)
        if not recipe:
            return

        if self.water < recipe["water"]:
            print("Sorry, not enough water!")
            return
        if self.milk < recipe["milk"]:
            print("Sorry, not enough milk!")
            return
        if self.beans < recipe["beans"]:
            print("Sorry, not enough coffee beans!")
            return
        if self.cups < recipe["cups"]:
            print("Sorry, not enough disposable cups!")
            return

        print("I have enough resources, making you a coffee!")
        self.water -= recipe["water"]
        self.milk -= recipe["milk"]
        self.beans -= recipe["beans"]
        self.cups -= recipe["cups"]
        self.money += recipe["cost"]

    def process_input(self, user_input: str) -> None:
        text = user_input.strip()

        if self.state == "choosing_action":
            if text == "buy":
                self.state = "choosing_coffee"
                print(
                    "What do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back to main menu:"
                )
            elif text == "fill":
                self.state = "filling_water"
                print("Write how many ml of water do you want to add:")
            elif text == "take":
                print(f"I gave you {self.money}")
                self.money = 0
                self._prompt_action()
            elif text == "remaining":
                self._print_remaining()
                self._prompt_action()
            elif text == "exit":
                self.is_running = False

        elif self.state == "choosing_coffee":
            self._handle_buy(text)
            self.state = "choosing_action"
            self._prompt_action()

        elif self.state == "filling_water":
            self.water += int(text)
            self.state = "filling_milk"
            print("Write how many ml of milk do you want to add:")

        elif self.state == "filling_milk":
            self.milk += int(text)
            self.state = "filling_beans"
            print("Write how many grams of coffee beans do you want to add:")

        elif self.state == "filling_beans":
            self.beans += int(text)
            self.state = "filling_cups"
            print("Write how many disposable coffee cups do you want to add:")

        elif self.state == "filling_cups":
            self.cups += int(text)
            self.state = "choosing_action"
            self._prompt_action()


def main() -> None:
    machine = CoffeeMachine()
    while machine.is_running:
        machine.process_input(input("> "))


if __name__ == "__main__":
    main()