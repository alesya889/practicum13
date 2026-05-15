for _ in range(100, 1000):
    if (3 * _) < 1000:
        numb = set(str(_))
        res = set(str(3 * _))
        if (len(numb) == 3) and (len(res) == 3) and ((res & numb) == set()):
            print(str(_), '+', str(_), '+', str(_), '=', str(_ * 3))