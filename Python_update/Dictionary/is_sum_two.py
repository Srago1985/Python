from my_set import MySet

def is_sum_two(numbers, sum):
    helper = MySet()
    indx = 0
    res = False
    length = len(numbers)
    while indx < length and not res:
        if sum - numbers[indx] in helper:
            res = True
        else:
            helper.add(numbers[indx])
            indx += 1
    return res

def is_sum_two_2(numbers, sum):
    seen = set()
    for num in numbers:
        if sum - num in seen:
            return True
        seen.add(num)
    return False

def is_sum_two_3(numbers, sum):
    res = False
    for i in range(len(numbers)):
        sub = sum - numbers[i]
        if sub in numbers[i+1:]:
            res = True
            break
    return res