import html

import requests

URL = "https://opentdb.com/api.php?amount=5&type=multiple"
SAMPLE = [
    ("What is H2O?", "Water", "Salt", "Gold", "Air", "Science"),
    ("How many days are in a week?", "7", "5", "6", "8", "General"),
    ("Which language runs inside web browsers?", "JavaScript", "SQL", "Bash", "C", "Computers"),
]


def import_questions():
    """Return a list of question tuples. Falls back to samples if the API fails."""
    try:
        r = requests.get(URL, timeout=5)
        if r.status_code != 200:
            print("Server said:", r.status_code, "- using sample questions")
            return SAMPLE
        out = []
        for item in r.json()["results"]:
            wrong = [html.unescape(w) for w in item["incorrect_answers"]]
            out.append((html.unescape(item["question"]),
                        html.unescape(item["correct_answer"]),
                        wrong[0], wrong[1], wrong[2],
                        html.unescape(item["category"])))
        return out
    except (requests.exceptions.RequestException, KeyError, ValueError, IndexError) as e:
        print("Could not import:", e, "- using sample questions")
        return SAMPLE