""""
def arithmetic_reader(expression, nums):
    caracters = expression.split()
    if caracters[0] in '*+-/' or caracters[-1] in '*+-/':
        print("This arithmetic expression is not Valid, please try again")
        return None
    for i in range(caracters):
        if caracters[i] not in '*+-/'+nums:
            print("This arithmetic expression is not Valid, please try again")
            return None
        if caracters[i] == '/':
            if caracters[i - 1] % caracters[i + 1] != 0:
                print("This arithmetic expression is not Valid, please try again")
                return None"""

    #valid = {integer: index for integer, index in enumerate(nums)}

""""
def expression_validation(expressions, nums):
    valid = nums[:]
    for expression in expressions:
        ListExpression = expression.split()
        if not ListExpression[0].is_integer() or not ListExpression[2].is_integer() or ListExpression[1] not in '*+-/' or ListExpression[3] != '=' or not ListExpression[4].is_integer():
            print(f"expression '{expression}' is incorrect, because the syntax is wrong, please try again")
            return False
        elif (ListExpression[0] not in valid) or (ListExpression[2] not in valid):
            print(f"expression '{expression}' is incorrect, you can't use one or both of these numbers, please try again")
            return False
        elif compute_validation(ListExpression) != int(ListExpression[-1]):
            print(f"expression '{expression}' is incorrect, because the result is wrong, please try again")
            return False
        else:
            valid.remove(ListExpression[0])
            valid.remove(ListExpression[2])
            valid.append(ListExpression[-1])
    return True"""

"""
def compute_validation(ListExpression):
    if ListExpression[1] == '/':
        if ListExpression[0] % ListExpression[2] != 0:
            print(f"expression '{str(ListExpression)}' is incorrect, because the result need to be an integer, please try again")
            return None
        else:
            return ListExpression[0] / ListExpression[2]
    elif ListExpression[1] == '*':
        return ListExpression[0] * ListExpression[2]
    elif ListExpression[1] == '+':
            return ListExpression[0] + ListExpression[2]
    elif ListExpression[1] == '-':
            return ListExpression[0] - ListExpression[2]"""

print(int('b'))

"""for j in expression_tokenized:
        if isinstance(j, int) and j not in nums:
            print("this expression isn't correct, please try again")
            return False"""