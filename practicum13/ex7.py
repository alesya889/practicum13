from itertools import permutations
line = list(map(int, input().split()))
line.sort()
for perm in permutations(line):
    print(' '.join(map(str, perm)))