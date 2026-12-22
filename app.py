import ai
import api
import db

MENU = """
1 Add question   2 List questions   3 Delete question
4 Import from the web (5 questions)   5 Export to JSON   0 Quit
6 Add explanations (optional AI)"""


def main():
    db.setup()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            try:
                db.add_question(input("Question: "), input("Correct answer: "),
                                input("Wrong answer 1: "), input("Wrong answer 2: "),
                                input("Wrong answer 3: "), input("Category: "))
                print("Saved.")
            except ValueError as e:
                print("Not saved:", e)
        elif choice == "2":
            for q in db.rows("SELECT * FROM questions"):
                print(f"{q['id']}. [{q['category']}] {q['question']}  -> {q['correct']}")
        elif choice == "3":
            try:
                db.delete_question(int(input("Question id: ")))
            except ValueError:
                print("Please type a number.")
        elif choice == "4":
            print("Saved", db.add_many(api.import_questions()), "questions.")
            print("(The quiz site allows one import every 5 seconds.)")
        elif choice == "5":
            print("Saved", db.export())
        elif choice == "6":
            todo = db.rows("SELECT * FROM questions WHERE explanation IS NULL OR explanation = ''")
            print(len(todo), "question(s) need an explanation.")
            for q in todo:
                text, used_ai = ai.explain(q["question"], q["correct"])
                db.set_explanation(q["id"], text)
                print(("AI: " if used_ai else "Plain: ") + text)
        elif choice == "0":
            break
        else:
            print("Please choose a number from the menu.")


if __name__ == "__main__":
    main()