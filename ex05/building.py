import sys


def count_chars(text: str) -> None:
    """
    Analyze and count the diffirent type of characters in the given text:
    total characters, upper-case letters, lower-case letters,
    punctuation marks, spaces, digits.
    It prints the results.
    """

    total = len(text)
    upper = 0
    lower = 0
    digits = 0
    spaces = 0
    punctuation = 0

    for char in text:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char.isdigit():
            digits += 1
        elif char == " " or char == "\n":
            spaces += 1
        else:
            punctuation += 1

    print(f"The text contains {total} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main() -> None:
    """
    Starting function of the program.
    Expect text from argument vector(argv) if none is provided,
    asks for input from stdin.
    If more than one argumen is provided it raises an AssertionError.
    Call count_chars function.
    """

    args = sys.argv[1:]
    if len(args) == 0:
        print("What is the text to count?")
        text = sys.stdin.read()
    else:
        if len(args) > 1:
            raise AssertionError("More than one argument is provided")
        text = args[0]

    count_chars(text)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
