n = int(input())
all_courses = None

for _ in range(n):
    courses = input().strip()
    if courses:
        st_courses = set(courses.split())
    else:
        st_courses = set()
    if _ == 0:
        all_courses = st_courses
    else:
        all_courses &= st_courses

print(len(all_courses))