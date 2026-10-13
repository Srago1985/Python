set1 = {1, 2, 3, 4, 5}
set2 = set([4, 5, 6])
set3 = set1.union(set2)
print(set3) 
set4 = set1.intersection(set2)
print(set4)
set5 = set1.difference(set2)
print(set5)
set6 = set2.difference(set1)
print(set6)
set7 = set1.symmetric_difference(set2)
print(set7)
set8 = set1 - set2
print(set8)