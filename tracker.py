import json
from datetime import date, timedelta
FILE = "problem.json"
INTERVALS = [1, 3, 7, 14]
def add_problem(problems, name, pattern, difficulty):
    problem = {"name": name, "pattern": pattern, "difficulty": difficulty, "stage": 0, "next_review": ""}
    problems.append(problem)
    schedule(problem)

def list_problems(problems):
    for problem in problems:
        print(problem["name"], "|", problem["pattern"], "|", problem["difficulty"])


def save_problems(problems):
    with open(FILE, "w") as f:
        json.dump(problems, f, indent=2)

def load_problems():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def schedule(problem):
    stage = min(problem["stage"], len(INTERVALS) - 1)
    days = INTERVALS[stage]
    problem["next_review"] = str(date.today() + timedelta(days = days))

problems = load_problems()
add_problem(problems, "Two Sum", "hashmap", "Easy")
save_problems(problems)
list_problems(problems)