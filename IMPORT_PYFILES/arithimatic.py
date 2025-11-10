def add(*args):
    return sum(args)
def sub(*args):
    return sub(args)
def mul(*args):
    return mul(args)
def div(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        return 'you cannot divide by zero : '
