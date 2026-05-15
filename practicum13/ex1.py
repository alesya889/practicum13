a = list(map(int, input().split()))
x = int(input())
unique = set()
duplicates = set()

for num in a:
    if num in unique:
        duplicates.add(num)
    else:
        unique.add(num)

if x in duplicates:
    print('принадлежит')
else:
    print('не принадлежит')