def isSumTwo(lst, target):
    seen = set()
    for num in lst:
        if target - num in seen:
            return True
        seen.add(num)
    return False