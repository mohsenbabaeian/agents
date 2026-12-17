def read_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def format_number(value: float) -> str:
    return str(int(value)) if value == int(value) else str(value)


def main() -> None:
    a = read_number("Enter the first number: ")
    b = read_number("Enter the second number: ")
    print(f"{format_number(a)} + {format_number(b)} = {format_number(a + b)}")


if __name__ == "__main__":
    main()
