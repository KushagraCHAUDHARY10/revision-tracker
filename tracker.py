import json
FILE = "problem.json"

def add_problem(problems, name, pattern, difficulty):
    problem = {"name": name, "pattern": pattern, "difficulty": difficulty, "stage": 0, "next_review": ""}
    problems.append(problem)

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

problems = load_problems()
#add_problem(problems, "Two Sum", "hashmap", "Easy")
save_problems(problems)
list_problems(problems)
