import sys

def main() -> None:
    if len(sys.argv) == 1:
        return

    assert len(sys.argv) == 2, "more than one argument is provided"

    try:
        nbr = int(sys.argv[1])
    except ValueError:
        raise AssertionError("argument is not an integer")

    if nbr % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")


try:
    main()
except Exception as e:
    print(f"AssertionError: {e}")