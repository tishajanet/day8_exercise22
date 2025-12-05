"""Ask the user for three numbers as strings (e.g., "12", "5", "100").
Store them in a list.
Then convert each element to an int *without loops* (explicit index assignments only).
Finally, compute and print their total."""

import sys


def main():

    try:

#ask the user to enter 3 numbers
        numbers = input("Enter three numbers: ")
        numbers = numbers.split()

#check if the user entered only 3 numbers
        if len(numbers) != 3:
            print("enter only three numbers")
            return 1

        print(numbers)

#convert the numbers into integers
        first_number = int(numbers[0])
        second_number = int(numbers[1])
        third_number = int(numbers[2])

        new_list = [first_number, second_number, third_number]

#total of thr numbers in the list
        sum_of_numbers = sum(new_list)
        print(f"The sum of numbers is: {sum_of_numbers}")

#returns an error if the string cannot be converted into an integer
    except ValueError:
        print("error")
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())