import random as rd

def generate_target():
    """This function returns the target number"""
    return rd.randint(100, 999)

def generate_numbers():
    """This function returns the list of numbers that can be used in the expression"""
    return [rd.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 25, 50, 75, 100]) for _ in range(6)]

def tokenisation(expression):
    """This function returns the tokenized version of the expression, while checking for some non valid characters"""
    expression = expression.replace(" ", "")
    expression_tokenized = []
    pile = ""
    for i in range(len(expression)):
        try:
            int(expression[i])
            pile += expression[i]
        except ValueError:
            if expression[i] in '*/+-':
                if pile != "":
                    expression_tokenized.append(int(pile))
                    pile =""
                expression_tokenized.append(expression[i])
            else:
                raise ValueError(f"expression incorrect: {expression[i]} is not valid")
    if pile != "":
        expression_tokenized.append(int(pile))
    return expression_tokenized

print(tokenisation("75+3"))
def numbers_score(expressions, target):
    """This function computes the score of the player for the numbers round"""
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
