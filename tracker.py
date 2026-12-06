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

def get_due(problems):
    due = []
    today = date.today()
    for p in problems:
        review_date = date.fromisoformat(p["next_review"])
        if review_date <= today:
            due.append(p)
    return due

def mark_reviewed(problems, name, success):
    for p in problems:
        if p["name"] == name:
            if success:
                p["stage"] += 1
            else:
                p["stage"] = 0
            schedule(p)
            return True
    return False

problems = load_problems()

def main():
    while True:
        print("Choose from the following: ")
        print("1.Add Problem 2.Due Today 3.Mark Review 4.List All 5.Quit")
        choice = input('Choose: ')
        if choice == '1':
            name = input('Problem Name: ')
            pattern = input('Pattern: ')
            difficulty = input('Difficulty: ')
            add_problem(problems, name, pattern, difficulty)
            save_problems(problems)
        elif choice == '2':
            due = get_due(problems)
            if len(due) == 0:
                print("Nothing is due.")
            else:
                for problem in due:
                    print(problem['name'], '|', problem['pattern'], '|', problem['difficulty'])
        elif choice == '3':
            name = input('Name of the problem: ')
            answer = input('Mark for review(y/n): ')
            if answer == 'y':
                success = True
                mark_reviewed(problems, name, success)
                if not mark_reviewed:
                    print("Problem not found")
        elif choice == '4':
            list_problems(problems)
        elif choice == '5':
            break
        else:
            break

if __name__ == '__main__':
    main()