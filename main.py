## if Statement
## Do some code if the condition is True, otherwise skip the code block.
# age = int(input("Enter Your Age Bro :) : "))
# if age <= 18:
#     print("You are a Teenager Bro :)")
# else:
#     print("You are an Adult Bro :)")

# is_likeed = bool(input("Do You Like Pizza ? True/False : "))
# if is_likeed:
#     print("You Like Pizza Bro :)")
# else:
#     print("You Don't Like Pizza Bro :(")

## if-elif-else Statement
# marks = int(input("Enter Your Marks Bro :) : "))
# if marks >= 90:
#     print("You Got A+ Grade Bro :)")
# elif marks >= 80:
#     print("You Got A Grade Bro :)")
# elif marks >= 70:
#     print("You Got B Grade Bro :)")
# elif marks >= 60:
#     print("You Got C Grade Bro :)")
# elif marks >= 50:
#     print("You Got D Grade Bro :)")
# else:
#     print("You Are fail Bro :(")

## Exercise 1: Simple Calculater
# num1 = float(input("Enter First Number Bro : "))
# num2 = float(input("Enter Second Number Bro : "))
# operation = input("Enter Operation (+, -, *, /) Bro : ")

# if operation == "+":
#     result = num1 + num2
#     print(f"The Result is : {result}")
# elif operation == "-":
#     result = num1 - num2
#     print(f"The Result is : {result}")
# elif operation == "*":
#     result = num1 * num2
#     print(f"The Result is : {result}")
# elif operation == "/":
#     if num2 != 0:
#         result = num1 / num2
#         print(f"The Result is : {result}")
#     else:
#         print("Error: Division by zero is not allowed Bro :(")
# else:
#     print("Invalid Operation Bro :(")

## Exercise 2: Weight Converter
# weight_kg = float(input("Enter Your Weight in Kilograms Bro : "))
# unit = input("Convert to Pounds or Grams ? (P/G) Bro : ")
# if unit.upper() == "P":
#     weight_pounds = weight_kg * 2.20462
#     print(f"Your Weight in Pounds is : {weight_pounds} lbs Bro :)")
# elif unit.upper() == "G":
#     weight_grams = weight_kg * 1000
#     print(f"Your Weight in Grams is : {weight_grams} g Bro :)")
# else:
#     print("Invalid Unit Bro :(")

## Exercise 3: Temperature Converter
# temperature_c = float(input("Enter Temperature in Celsius Bro : "))
# convert_to = input("Convert to Fahrenheit or Kelvin ? (F/K) Bro : ")

# if convert_to.upper() == "F":
#     temperature_f = (temperature_c * 9/5) + 32
#     print(f"Temperature in Fahrenheit is : {temperature_f} °F Bro :)")
# elif convert_to.upper() == "K":
#     temperature_k = temperature_c + 273.15
#     print(f"Temperature in Kelvin is : {temperature_k} K Bro :)")
# else:
#     print("Invalid Option Bro :(")

## Logical Operators
# and, or, not Operators
# Evaluate Multiple Conditions
# is_raining = bool(input("Is it Raining Bro ? True/False : "))
# has_umbrella = bool(input("Do You Have an Umbrella Bro ? True/False : "))

# if is_raining and has_umbrella:
#     print("You Can Go Outside Bro :)")
# elif is_raining and not has_umbrella:
#     print("You Should Stay Inside Bro :(")


## Conditional Expressions (Ternary Operator)
## A one-liner if-else statement
## Formla: value_if_true if condition else value_if_false

# num = int(input("Enter a Number Bro : "))
# result = "Even Bro :)" if num % 2 == 0 else "Odd Bro :("
# print(result)

# user_role = "admin"
# access_level = "Full Access" if user_role == "admin" else "Limited Access"
# print(f"Your Access Level is : {access_level} Bro :)")

## String Methods
# full_name = input("Enter Your Full Name Bro : ")

## .len() Method
# name_length = len(full_name) # Get the length of the string
# print(f"Your Name has {name_length} Characters Bro :)")

## .upper() Method
# upper_name = full_name.upper() # Convert to Uppercase
# print(f"Your Name in Uppercase is : {upper_name} Bro :)")

## .lower() Method
# lower_name = full_name.lower() # Convert to Lowercase
# print(f"Your Name in Lowercase is : {lower_name} Bro :)")

## .strip() Method
# stripped_name = full_name.strip()  # Remove Leading and Trailing Whitespaces
# print(f"Your Name without Extra Spaces is : '{stripped_name}' Bro :)")

## .find() Method
# first_name = full_name.split()[0]  # Get the First Name
# index_of_a = first_name.find('a')  # Find the index of 'a' in First Name
# if index_of_a != -1:
#     print(f"The letter 'a' is found at index {index_of_a} in your First Name Bro :)")
# else:
#     print("The letter 'a' is not found in your First Name Bro :(")

## .capitalize() Method
# capitalized_name = full_name.capitalize()  # Capitalize the First Letter
# print(f"Your Name with Capitalized First Letter is : {capitalized_name} Bro :)")

## .isdigit() Method
# if full_name.isdigit(): # Check if the string contains only digits
#     print("Your Name contains only Digits Bro :(")
# else:
#     print("Your Name contains Non-Digit Characters Bro :)")

## .isalpha() Method
# if full_name.replace(" ", "").isalpha(): # Check if the string contains only alphabetic characters (ignoring spaces)
#     print("Your Name contains only Alphabetic Characters Bro :)")

# phone_number = input("Enter Your Phone Number Bro : ")

## .count() Method
# digit_count = phone_number.count('1')  # Count occurrences of digit '1'
# print(f"The digit '1' appears {digit_count} times in your Phone Number Bro :)")

## .replace() Method
# formatted_number = phone_number.replace("-", "").replace(
#     " ", ""
# )  # Remove dashes and spaces
# print(f"Your Formatted Phone Number is : {formatted_number} Bro :)")

## help() Function
# help(str)  # Get help on string methods
# help(int)  # Get help on integer methods
# help(float)  # Get help on float methods


## Exercise 4: User Input Validation
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

# username = input("Enter Your Username Bro : ")
# if len(username) > 12:
#     print("Username must be no more than 12 characters Bro :(")
# elif " " in username:
#     print("Username must not contain spaces Bro :(")
# elif any(char.isdigit() for char in username): 
#     # string variable is a set of chars, check each char by isdigit() method
#     print("Username must not contain digits Bro :(")
# else:
#     print("Username is Valid Bro :)")

### Today I Learned:
# - How to use if, elif, and else statements to control the flow of a program based on conditions.
# - How to use logical operators (and, or, not) to evaluate multiple conditions.
# - How to use conditional expressions (ternary operator) for concise if-else statements.
# - Various string methods such as 
#   len(), upper(), lower(), strip(), find(), capitalize(), isdigit(), isalpha(), count(), and replace()
#   to manipulate and analyze strings.
# - How to validate user input based on specific criteria using conditional statements and string methods.

## Happy Coding Bro :)
## This is the end of today's lesson.
## Alawys remember: "The Continued Practice is the Key to Mastery!"
## Alhamdulillah for everything Bro :)
## See you in the next lesson Bro :)