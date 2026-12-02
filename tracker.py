def add_problem(problems, name, pattern, difficulty):
    problem = {"name": name, "pattern": pattern, "difficulty": difficulty, "stage": 0, "next_review": ""}
    problems.append(problem)

def list_problems(problems):
    for problem in problems:
        print(problem["name"], "|", problem["pattern"], "|", problem["difficulty"])

problems = []
add_problem(problems, "Two Sum", "hashmap", "Easy")
add_problem(problems, "Valid Anagram", "hashmap", "Easy")
add_problem(problems, "3Sum", "two pointers", "Medium")
list_problems(problems)