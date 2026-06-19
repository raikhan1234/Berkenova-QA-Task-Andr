from utils import (
    check_number,
    check_name,
    get_multiples_of_three
)


def main():
    try:
        number = int(input("Enter a number: "))

        result = check_number(number)

        if result:
            print(result)

    except ValueError:
        print("Invalid number entered.")

    print()

    name = input("Enter a name: ")

    print(check_name(name))

    print()

    try:
        numbers = list(
            map(
                int,
                input(
                    "Enter array elements separated by spaces: "
                ).split()
            )
        )

        multiples = get_multiples_of_three(numbers)

        print("Numbers divisible by 3:")

        for num in multiples:
            print(num)

    except ValueError:
        print("Invalid array input.")


if __name__ == "__main__":
    main()