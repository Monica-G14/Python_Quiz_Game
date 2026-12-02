"""
Python Quiz Game
A simple multiple-choice quiz with score tracking.
No extra packages required.

Run:
    python quiz_game.py
"""

QUESTIONS = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. def", "C. function", "D. define"],
        "answer": "B",
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. bool", "D. list"],
        "answer": "C",
    },
    {
        "question": "Which SQL command retrieves data from a table?",
        "options": ["A. SELECT", "B. INSERT", "C. UPDATE", "D. DELETE"],
        "answer": "A",
    },
    {
        "question": "What is the index of the first item in a Python list?",
        "options": ["A. 1", "B. -1", "C. 0", "D. 2"],
        "answer": "C",
    },
    {
        "question": "Which symbol starts a comment in Python?",
        "options": ["A. //", "B. #", "C. <!--", "D. **"],
        "answer": "B",
    },
]


def play_quiz():
    score = 0
    total = len(QUESTIONS)

    print("\n=== PYTHON & SQL QUIZ ===")
    print("Enter A, B, C, or D.\n")

    for number, item in enumerate(QUESTIONS, start=1):
        print(f"{number}. {item['question']}")
        for option in item["options"]:
            print("  " + option)

        while True:
            answer = input("Your answer: ").strip().upper()
            if answer in ("A", "B", "C", "D"):
                break
            print("Please enter A, B, C, or D.")

        if answer == item["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {item['answer']}\n")

    percentage = score / total * 100
    print("=== QUIZ RESULT ===")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.1f}%")

    if percentage == 100:
        print("Excellent! Perfect score!")
    elif percentage >= 60:
        print("Good work! Keep practising.")
    else:
        print("Keep learning and try again!")


def main():
    while True:
        print("\n1. Start quiz")
        print("2. Exit")
        choice = input("Choose (1-2): ").strip()

        if choice == "1":
            play_quiz()
        elif choice == "2":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Please choose 1 or 2.")


if __name__ == "__main__":
    main()
