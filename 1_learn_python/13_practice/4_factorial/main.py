def factorial(num):
    factorial = 1
    if num == 0:
        factorial = 1
        return factorial
    for i in range(num, 0, -1):
        factorial = factorial * i
    return factorial
