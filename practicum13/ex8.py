from itertools import combinations
numbers = sorted(map(int, input().split()))
subsets = []

for r in range(len(numbers) + 1):
    subsets.extend(combinations(numbers, r))

for subset in subsets:
    print(subset)