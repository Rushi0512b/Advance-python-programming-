
# Fibonacci using Memoization

def fibonacci(n, memo={}):
    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]

# Accept input
N = int(input("Enter N: "))

# Generate sequence
result = []

for i in range(N):
    result.append(fibonacci(i))

print("Fibonacci Sequence:")
print(result
