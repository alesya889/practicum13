from itertools import combinations
numbers = list(map(int, input().split()))
K = int(input())
numbers.sort()
for subset in combinations(numbers, K):
    print(subset)
