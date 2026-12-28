import random as rd

def generate_target():
    return rd.randint(100, 999)

def generate_numbers():
    return [ rd.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 25, 50, 75, 100]) for _ in range(6)]

def arithmetic_validation(expression, nums):
    for i in range(len(expression)):
        if type(expression[i])expression[i] not in '(*+-/)'


def numbers_score(expressions, target):
    guess = expressions[-1][-1]
    score = 100 - (target - guess)//10
    if 0 <= score <= 100:
        return score
    else:
        return 0

def main_numbers_round():
    target = generate_target()
    nums = generate_numbers()
    expressions = []
