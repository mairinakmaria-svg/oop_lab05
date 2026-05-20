from rational import Rational


def parse_expression(line):
    """
    Розбирає рядок виду:
    4 - 92
    -79 + 59
    96/16 + 75
    -55 * 82/41
    """
    parts = line.split()

    if len(parts) != 3:
        raise ValueError(f"Неправильний формат виразу: {line}")

    left = Rational(parts[0])
    operator = parts[1]
    right = Rational(parts[2])

    return left, operator, right


def calculate(left, operator, right):
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        return left / right

    raise ValueError(f"Невідома операція: {operator}")


def main():
    input_file = "input01.txt"
    output_file = "output.txt"

    results = []

    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            expression = line.strip()

            if not expression:
                continue

            try:
                left, operator, right = parse_expression(expression)
                result = calculate(left, operator, right)
                results.append(f"{expression} = {result}")
            except Exception as error:
                results.append(f"{expression} = Помилка: {error}")

    with open(output_file, "w", encoding="utf-8") as file:
        for result in results:
            print(result)
            file.write(result + "\n")


if __name__ == "__main__":
    main()
