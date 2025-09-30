from time import sleep

# Python Quiz
def quiz_two(user_score, user_name):
    # Question 1
    print("Question 1: Which of this data types is int? ")

    print_answers = ["a) \"20\"", "b) 20.0", "c) 20"]

    for answer in print_answers:
        print(answer)

    user_answer1 = input("Answer: ").lower()

    valid_answers1 = ["c", "20"]

    if user_answer1 in valid_answers1:
        print("\nGood job!")
        user_score += 1
        sleep(2)
    else:
        print("\nWrong. You don't get the point.")
        sleep(2)
    
    # Question 2
    print(f'\nQuestion 2: What is the name of this data type "hello"?')

    user_answer2 = input("Answer: ").lower()

    valid_answers2 = ["str", "string"]

    if user_answer2 in valid_answers2:
        print(f"\nGreat job {user_name}!")
        user_score += 1
        sleep(2)
    else:
        print("\nWrong. You don't get the point.")
        sleep(2)

    # Question 3
    print(f"\nQuestion 3: You can use _ (underscore) as part of a Python variable name.")

    print_answers = ["a) True", "b) False"]

    for answer in print_answers:
        print(answer)

    user_answer3 = input("Answer: ").lower()

    valid_answers3 = ["a", "true"]

    if user_answer3 in valid_answers3:
        print("\nGood job!")
        user_score += 1
        sleep(1)
    else:
        print("\nWrong. You don't get the point.")
        sleep(1)

    print(f"\nCongratulations you've complete Python quiz!")

    return user_score