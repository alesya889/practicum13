nums = list(map(int, input().split()))
num3 = []
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        for k in range(j + 1, len(nums)):
            lst = []
            if (i != j) and (i != k) and (j != k):
                if nums[i] + nums[j] + nums[k] == 0:
                    lst.append(nums[i])
                    lst.append(nums[j])
                    lst.append(nums[k])
            lst.sort()
            if (len(lst) == 3) and (lst not in num3):
                num3.append(lst)

print(num3)


