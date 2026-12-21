FORMATTERS = [
    "plain",
    "bold",
    "italic",
    "header",
    "link",
    "inline-code",
    "ordered-list",
    "unordered-list",
    "new-line",
]
SPECIAL_COMMANDS = ["!help", "!done"]


def format_header():
    while True:
        level = int(input("Level: "))
        if 1 <= level <= 6:
            text = input("Text: ")
            return "#" * level + " " + text + "\n"
        print("The level should be within the range of 1 to 6")


def format_link():
    label = input("Label: ")
    url = input("URL: ")
    return f"[{label}]({url})"


def format_list(ordered):
    while True:
        rows = int(input("Number of rows: "))
        if rows > 0:
            break
        print("The number of rows should be greater than zero")

    items = []
    for i in range(1, rows + 1):
        row = input(f"Row #{i}: ")
        prefix = f"{i}. " if ordered else "* "
        items.append(prefix + row)
    return "\n".join(items) + "\n"


def main():
    result = []

    while True:
        formatter = input("Choose a formatter: ")
        if formatter == "!help":
            print("Available formatters:", " ".join(FORMATTERS))
            print("Special commands:", " ".join(SPECIAL_COMMANDS))
            continue
        if formatter == "!done":
            with open("output.md", "w", encoding="utf-8") as f:
                f.write("".join(result))
            break
        if formatter not in FORMATTERS:
            print("Unknown formatting type or command")
            continue

        if formatter == "plain":
            result.append(input("Text: "))
        elif formatter == "bold":
            result.append(f"**{input('Text: ')}**")
        elif formatter == "italic":
            result.append(f"*{input('Text: ')}*")
        elif formatter == "inline-code":
            result.append(f"`{input('Text: ')}`")
        elif formatter == "header":
            result.append(format_header())
        elif formatter == "link":
            result.append(format_link())
        elif formatter == "ordered-list":
            result.append(format_list(True))
        elif formatter == "unordered-list":
            result.append(format_list(False))
        elif formatter == "new-line":
            result.append("\n")

        print("".join(result))


if __name__ == "__main__":
    main()