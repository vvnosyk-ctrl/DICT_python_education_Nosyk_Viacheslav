EMPTY = {"_", " "}


def print_board(grid: list[list[str]]) -> None:
    print("---------")
    for row in grid:
        shown = [" " if ch in EMPTY else ch for ch in row]
        print(f"| {shown[0]} {shown[1]} {shown[2]} |")
    print("---------")


def parse_coords(raw: str) -> tuple[int, int] | None:
    parts = raw.strip().split()
    if len(parts) == 1 and len(parts[0]) == 2:
        a, b = parts[0][0], parts[0][1]
        if not (a.isdigit() and b.isdigit()):
            print("You should enter numbers!")
            return None
        col, row = int(a), int(b)
    elif len(parts) == 2:
        try:
            col, row = int(parts[0]), int(parts[1])
        except ValueError:
            print("You should enter numbers!")
            return None
    else:
        print("You should enter numbers!")
        return None

    if not (1 <= col <= 3 and 1 <= row <= 3):
        print("Coordinates should be from 1 to 3!")
        return None

    return col, row


def is_winner(grid: list[list[str]], symbols: set[str]) -> bool:
    for i in range(3):
        if all(grid[i][j] in symbols for j in range(3)):
            return True
        if all(grid[j][i] in symbols for j in range(3)):
            return True

    if all(grid[i][i] in symbols for i in range(3)):
        return True
    if all(grid[i][2 - i] in symbols for i in range(3)):
        return True

    return False


def check_end_state(grid: list[list[str]]) -> str | None:
    if is_winner(grid, {"X"}):
        return "X wins"
    if is_winner(grid, {"0", "O"}):
        return "0 wins"
    if all(grid[r][c] not in EMPTY for r in range(3) for c in range(3)):
        return "Draw"
    return None


def make_move(grid: list[list[str]], player: str) -> None:
    while True:
        coords = parse_coords(input("Enter the coordinates: "))
        if coords is None:
            continue

        col, row = coords
        r_idx = row - 1
        c_idx = col - 1

        if grid[r_idx][c_idx] not in EMPTY:
            print("This cell is occupied! Choose another one!")
            continue

        grid[r_idx][c_idx] = player
        break


def main() -> None:
    grid = [[" " for _ in range(3)] for _ in range(3)]
    print_board(grid)

    current_player = "X"
    while True:
        make_move(grid, current_player)
        print_board(grid)

        result = check_end_state(grid)
        if result is not None:
            print(result)
            break

        current_player = "0" if current_player == "X" else "X"


if __name__ == "__main__":
    main()