import random as rd

def generate_target():
    return rd.randint(100, 999)

def generate_numbers():
    return [rd.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 25, 50, 75, 100]) for _ in range(6)]

def tokenisation(expression, nums):
    expression = expression.replace(" ", "")
    expression_tokenized = []
    pile = []
    for i in range(len(expression)):
        try:
            pile.append(int(expression[i]))
        except ValueError:
            if expression[i] in '*/+-':
                expression_tokenized.append(int(pile))
                expression_tokenized.append(expression[i])
            else:
                print("this expression isn't correct, please try again")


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
