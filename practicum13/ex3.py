line1 = input()
sl_pref = set(line1.split())
n = int(input())
all_pref = None

for _ in range(n):
    pref = input().strip()
    if pref:
        fr_pref = set(pref.split())
    else:
        fr_pref = set()
    if _ == 0:
        all_pref = fr_pref
    else:
        all_pref.update(fr_pref)

print(len(sl_pref - all_pref))




