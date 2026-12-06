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
        if p["name"].lower() == name.lower():
            if success:
                p["stage"] += 1
            else:
                p["stage"] = 0
            schedule(p)
            return True
    return False

def problem_exist(problems, name):
    for problem in problems:
        if problem['name'].lower() == name.lower():
            return True
    return False

def stats(problems):
    counts = {}
    for problem in problems:
        pattern = problem['pattern']
        counts[pattern] = counts.get(pattern, 0) + 1
    for pattern, count in counts.items():
        print(pattern, count)

problems = load_problems()

def main():
    while True:
        print("Choose from the following: ")
        print("1.Add Problem 2.Due Today 3.Mark Review 4.List All 5.Stats 6.Quit")
        choice = input('Choose: ')
        if choice == '1':
            name = input('Problem Name: ').strip()
            if name == '':
                print("Enter a name!")
                continue
            if problem_exist(problems, name):
                print("Problem already exist")
                continue
            pattern = input('Pattern: ')
            difficulty = input('Difficulty: ')
            add_problem(problems, name, pattern, difficulty)
            save_problems(problems)
            print('Added', name)
        elif choice == '2':
            due = get_due(problems)
            if len(due) == 0:
                print("Nothing is due.")
            else:
                for problem in due:
                    print(problem['name'], '|', problem['pattern'], '|', problem['difficulty'])
        elif choice == '3':
            name = input('Name of the problem: ').strip()
            answer = input('Solved it again?(y/n): ').lower()
            if answer!='y' and answer!='n':
                print("Type y or n")
                continue
            found = mark_reviewed(problems, name, answer=='y')
            if found:
                save_problems(problems)
                print("Updated", name)
            else:
                print("Problem not found")
        elif choice == '4':
            list_problems(problems)
        elif choice == '5':
            stats(problems)
        elif choice == '6':
            break        
        else:
            print("Invalid Choice!")
            continue

if __name__ == '__main__':
    main()