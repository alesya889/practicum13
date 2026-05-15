n = int(input())
numbers = set(range(2, n))
composites = set()

for i in range(2, int(n ** 0.5) + 1):
    if i not in composites:
        for multiple in range(i * i, n, i):
            composites.add(multiple)

primes = numbers - composites
print(primes)