import os

import ai
import db

db.DB = "test.db"              # a separate file, so real data is safe
if os.path.exists(db.DB):
    os.remove(db.DB)
db.setup()

db.add_question("What is 2+2?", "4", "3", "5", "22", "Maths")
qs = db.rows("SELECT * FROM questions")
assert len(qs) == 1, "question was not saved"
assert qs[0]["correct"] == "4", "correct answer is wrong"

# the correct answer must not also be a wrong answer
for q in qs:
    assert q["correct"] not in (q["wrong1"], q["wrong2"], q["wrong3"])

# bad questions must be refused
for bad in [("", "a", "b", "c", "d"), ("Q?", "a", "a", "c", "d"), ("Q?", "a", "b", "", "d")]:
    try:
        db.add_question(*bad)
        raise AssertionError("bad question was accepted: " + str(bad))
    except ValueError:
        pass

# add_many skips bad items and counts the good ones
saved = db.add_many([("Q1?", "a", "b", "c", "d", "x"), ("Q2?", "a", "a", "c", "d", "x")])
assert saved == 1, "add_many should save only the valid question"

# explanations (the plain fallback needs no AI)
assert ai.fallback_explain("Water") == "The correct answer is Water."
db.set_explanation(qs[0]["id"], "Because 2+2 is 4.")
assert db.rows("SELECT explanation FROM questions")[0]["explanation"] == "Because 2+2 is 4."

db.delete_question(qs[0]["id"])
assert len(db.rows("SELECT * FROM questions")) == 1, "question was not deleted"

os.remove(db.DB)
print("All tests passed")