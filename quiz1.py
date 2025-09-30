from time import sleep

# Hollow Knight Quiz
def quiz_one(user_score, user_name):
    # Question 1
    print("Question 1: What is the currency used in Hollow Knight to buy items and upgrades? ")

    print_answers = ["a) Silk", "b) Soul", "c) Geo", "d) Masks"]

    for answer in print_answers:
        print(answer)

    user_answer1 = input("Answer: ").lower()

    valid_answers1 = ["c", "geo"]

    if user_answer1 in valid_answers1:
        print("\nGood job!")
        user_score += 1
        sleep(2)
    else:
        print("\nWrong. You don't get the point.")
        sleep(2)
    
    # Question 2
    print(f"\nQuestion 2: What is the name of the main character you control in Hollow Knight?")

    user_answer2 = input("Answer: ").lower()

    valid_answers2 = ["knight", "the knight"]

    if user_answer2 in valid_answers2:
        print(f"\nNice one {user_name}!")
        user_score += 1
        sleep(2)
    else:
        print("\nWrong. You don't get the point.")
        sleep(2)

    # Question 3
    print(f"\nQuestion 3: True or False: Soul is the main resource used to cast spells in Hollow Knight.")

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
        print(f"\nWrong {user_name}. You don't get the point.")
        sleep(1)

    print(f"\nCongratulations you've complete Python quiz!")

    return user_score