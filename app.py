from flask import Flask, render_template, request, redirect, url_for
from questions import questions
from results import calculate_result
import os

app = Flask(__name__)

RESULT_FILE = os.path.join("results", "results.txt")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        student_name = request.form.get("student_name", "").strip()

        if not student_name:
            student_name = "Student"

        return render_template(
            "quiz.html",
            student_name=student_name,
            questions=questions
        )

    return redirect(url_for("home"))


@app.route("/submit", methods=["POST"])
def submit():
    student_name = request.form.get("student_name", "Student").strip()
    if not student_name:
        student_name = "Student"

    score = 0

    for i, question in enumerate(questions):
        answer = request.form.get(f"q{i}")
        if answer == question["answer"]:
            score += 1

    total_questions = len(questions)
    result = calculate_result(score, total_questions)

    os.makedirs("results", exist_ok=True)

    with open(RESULT_FILE, "a", encoding="utf-8") as file:
        file.write(
            f"Student Name: {student_name}\n"
            f"Score: {score}/{total_questions}\n"
            f"Percentage: {result['percentage']:.2f}%\n"
            f"Grade: {result['grade']}\n"
            f"{'-' * 40}\n"
        )

    return render_template(
        "result.html",
        student_name=student_name,
        score=score,
        total_questions=total_questions,
        percentage=result["percentage"],
        grade=result["grade"]
    )


if __name__ == "__main__":
    app.run(debug=True)
