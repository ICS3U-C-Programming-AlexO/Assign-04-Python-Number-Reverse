#!/usr/bin/env python3
# Created by: Alex OBrien
# Created on: December 10, 2026
# This program prompts the user to input an
# integer and then outputs the number
# with the digits reversed.

# prompt the user to enter an integer
try:
    number = int(
        input("Welcome! Please input a group of numbers and I will reverse them: ")
    )

    # reverse the numbers
    reversed_number = int(str(number)[::-1])

    # display result back to user
    print(f"The reverse of {number} is: {reversed_number}")

# catch if user enters invalid input
except ValueError:
    print("Invalid input! Please enter a valid integer.")
