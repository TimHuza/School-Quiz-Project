from time import sleep

# Computer Parts Quiz
def quiz_three(user_score, user_name):
    # Question 1
    print("Question 1: What family is this processor belongs to (Intel Core i7-11700k)?")

    print_answers = ["a) Intel", "b) Core", "c) i7", "d) 11700k"]

    for answer in print_answers:
        print(answer)

    user_answer1 = input("Answer: ").lower()

    valid_answers1 = ["b", "core"]

    if user_answer1 in valid_answers1:
        print(f"\nGood job {user_name}!")
        user_score += 1
        sleep(2)
    else:
        print("\nWrong. You don't get the point.")
        sleep(2)
    
    # Question 2
    print(f"\nQuestion 2: What does CPU stand for? ")

    user_answer2 = input("Answer: ").lower()

    valid_answers2 = ["central processing unit"]

    if user_answer2 in valid_answers2:
        print(f"\nYou're an expert {user_name}!")
        user_score += 1
        sleep(2)
    else:
        print("\nWrong. You don't get the point.")
        sleep(2)

    # Question 3
    print(f"\nQuestion 3: RAM stands for Random Access Motherboard. ")

    print_answers = ["a) True", "b) False"]

    for answer in print_answers:
        print(answer)

    user_answer3 = input("Answer: ").lower()

    valid_answers3 = ["b", "false"]

    if user_answer3 in valid_answers3:
        print("\nGood job!")
        user_score += 1
        sleep(1)
    else:
        print("\nWrong. You don't get the point.")
        sleep(1)

    print(f"\nCongratulations you've complete Python quiz!")

    return user_score