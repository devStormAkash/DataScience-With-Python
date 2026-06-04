# Fibonacci series 
# 0 1 1 2 3 5 8 13 21 34 55 89 144 233 377
# 0 1 2 3 4 5 6 7  8  9  10 11 12  13  14
def fibonacci(n):
    if(n == 0 or n == 1):
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(14))