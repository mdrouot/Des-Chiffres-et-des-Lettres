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
            if expression[i] in '()*/+-':
                if pile != "":
                    expression_tokenized.append(int(pile))
                    pile =""
                expression_tokenized.append(expression[i])
            else:
                raise ValueError(f"expression incorrect: {expression[i]} is not valid")
    if pile != "":
        expression_tokenized.append(int(pile))
    return expression_tokenized

def verifier(tokens, nums):
    """This function verifies if the expression is correctly written"""
    remaining = nums[:]
    expecting_number = True
    parenthesis =0
    for i in tokens:
        if isinstance(i, int) and expecting_number:
            if i not in remaining:
                raise ValueError(f"expression incorrect: {i} is not valid")
            remaining.remove(i)
            expecting_number = False
        elif i in ['*', '-', '+', '/'] and not expecting_number:
            expecting_number = True
        elif i== '(' and expecting_number:
            parenthesis += 1
        elif i == ')' and not expecting_number and parenthesis > 0:
            parenthesis -= 1
        else:
            raise ValueError(f"expression incorrect: {i} is not valid")
    if parenthesis != 0:
        raise ValueError("expression incorrect: the parenthesis are not valid")
    elif expecting_number:
        raise ValueError("expression incorrect, the end is missing a term")
    return True

def operation(operator, a, b):
    if operator == "*":
        result = a * b
    elif operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator == "/":
        if a % b != 0:
            raise ValueError(f"expression incorrect, the calculation{a} {operator} {b} does not return an integer")
        result = a//b
    if result <= 0:
        raise ValueError(f"expression incorrect, the calculation {a} {operator} {b} does not return a strictly positive result")
    else:
        return result

def apply_last_operator(numbers, operators):
    """This function uses the lists of the operators and numbers to compute the result of one calculation"""
    numbers.append(operation(operators[-1], numbers[-2], numbers[-1]))
    numbers.pop(-2)
    numbers.pop(-2)
    operators.pop(-1)

def expression_computation(tokens):
    """This function computes the result of the expression"""
    strength = {
        '*': 2,
        '/': 2,
        '+': 1,
        '-':1,
        '(': 0
    }
    operators = []
    numbers = []
    for t in tokens:
        if isinstance(t, int):
            numbers.append(t)
        elif t in ['*', '-', '+', '/']:
            while len(operators) != 0 and strength[operators[-1]] >= strength[t]:
                apply_last_operator(numbers, operators)
            operators.append(t)
        elif t =='(':
            operators.append(t)
        elif t == ')':
            while operators[-1] != '(':
                apply_last_operator(numbers, operators)
            operators.pop(-1)
    while len(operators) !=0:
        apply_last_operator(numbers, operators)
    return numbers[0]

def read_expression(nums):
    """This function prompts the user until the expression is valid, and return the result using the previous functions"""
    while True:
        user_exrpession = input("Your expression: ")
        try:
            tokenized_expression = tokenisation(user_exrpession)
            verifier(tokenized_expression, nums)
            return expression_computation(tokenized_expression)
        except ValueError as e:
            print(e)

def feedback(guess, target):
    """This function gives feedback to the user on how close he was from the target and returns the gap beetween the guess and the target"""
    gap = abs(target - guess)
    if gap == 0:
        print("You got the perfect number !")
    else:
        print(f" You were {gap} points away from the target")
    return gap

def numbers_score(gap):
    """This function computes the score of the player for the numbers round"""
    score = 100 - gap//10
    if score < 0:
        return 0
    return score