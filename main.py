"""
This assignment is by Artem and Eduard
"""

from sys import exit
from time import sleep
from quiz1 import quiz_one
from quiz2 import quiz_two
from quiz3 import quiz_three

user_score = 0

# Prints the user about the quiz
print("Hello there. This is a quiz project that will")

# Asking the user data (name, age, and country they live in)
user_name = input("\nEnter your name: ")
user_age = input("Enter your age: ")
if not user_age.isdigit(): # Checks if user age is a digit not a string ore something else
    user_age = input("Enter your age: ")
country = input("Enter the country you live in: ")

# Confirmimng the user data
print(f"\nHello {user_name}, you are {user_age} years old and you live in {country}.")
confirm = input("Confirm? (y/n) ")

if confirm == "y":
    print("\nAlright let's begin!\n")
else:
    print("Then enter your information again: \n")
    user_name = input("Enter your name: ")
    user_age = input("Enter your age: ")
    country = input("Enter the country you live in: ")
    print("\nAlright let's begin!")

sleep(2)

# Prints the user about the quiz
print(f"Hi {user_name} welcome to a quiz game!")
print("There is going to be 3 quizes.")
print("Quiz 1: Hollow Knight")
print("Quiz 2: Python")
print("Quiz 3: Computer Parts\n")
print("To each quiz you get 3 questions.")
print("First question is multiple choice.")
print("Second question is short answer.")
print("Third question is true or false.\n")

# The quiz starts here
while True:
    is_user_ready = input("Are you ready? (y/n) ")

    if is_user_ready.lower() == "y":
        print("Great let's begin!")
        break
    elif is_user_ready.lower() == "n":
        exit_choice = input("Do you want to exit? (y/n) ")

        if exit_choice.lower() == 'y':
            print("Alright see you next time!")
            exit()
        elif exit_choice.lower() == 'n':
            continue
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
    else:
        print("Invalid input. Please enter 'y' or 'n'.")
    
print("\nBefore we start you'll get 3 seconds to prepare yourself.")

sleep(1)

# Quiz 1: Hollow Knight
print("\nQuiz 1: Hollow Knight")
sleep(3)
user_score = quiz_one(user_score, user_name)

# Quiz 2: Python
print("\nQuiz 2: Python")
sleep(3)
user_score = quiz_two(user_score, user_name)

# # Quiz 3: Computer Parts
print("\nQuiz 3: Computer Parts")
sleep(3)
user_score = quiz_three(user_score, user_name)

# Calculating final score and average
total_questions = 9
average_score = user_score / total_questions * 100

print(f"\nYour final score is {user_score}/{total_questions}.")
print(f"Your average score is {average_score:.0f}.")