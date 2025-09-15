def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    return (
        is_length_valid(s) and
        starts_with_two_letters(s) and
        valid_characters(s) and
        numbers_at_end(s)
    )


def is_length_valid(s):
    return 2 <= len(s) <= 6


def starts_with_two_letters(s):
    return s[0:2].isalpha()


def valid_characters(s):
    return s.isalnum()


def numbers_at_end(s):
    for i, c in enumerate(s):
        if c.isdigit():
            if not s[i:].isdigit():
                return False
            if s[i] == "0":
                return False
            break
    return True


main()
