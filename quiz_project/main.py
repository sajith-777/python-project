from questions import questions
from results import calculate_result


def start_quiz():
    print("=" * 40)
    print("        QUIZ TEST ENGINE")
    print("=" * 40)

    student_name = input("Enter student name: ").strip()

    if student_name == "":
        student_name = "Student"

    score = 0

    print(f"\nWelcome, {student_name}!")
    print("Answer each question by entering A, B, C, or D.\n")

    for i, question in enumerate(questions, start=1):
        print("-" * 40)
        print(f"Question {i}: {question['question']}")

        for option, answer in question["options"].items():
            print(f"{option}. {answer}")

        while True:
            user_answer = input("Your answer: ").strip().upper()

            if user_answer in question["options"]:
                break

            print("Invalid answer. Please enter A, B, C, or D.")

        if user_answer == question["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer is {question['answer']}.")

    print("\n" + "=" * 40)
    print("           QUIZ COMPLETED")
    print("=" * 40)

    total_questions = len(questions)
    result = calculate_result(score, total_questions)

    print(f"Student Name : {student_name}")
    print(f"Score        : {score}/{total_questions}")
    print(f"Percentage   : {result['percentage']:.2f}%")
    print(f"Grade        : {result['grade']}")

    print("=" * 40)


if __name__ == "__main__":
    start_quiz()
