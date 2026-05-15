line1 = set(map(int, input().split()))
line2 = set(map(int, input().split()))
n = int(input())
if n in (line1 & line2):
    print('принадлежит')
else:
    print('не принадлежит')