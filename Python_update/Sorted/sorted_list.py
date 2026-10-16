from sortedcontainers import SortedList, SortedKeyList

# Example usage
sl = SortedList([5, 1, 3])
sl.add(2)
print(sl)  # Output: SortedList([1, 2, 3, 5])

# Removing an element
sl.remove(3)
print(sl)  # Output: SortedList([1, 2, 5])

# Accessing elements by index
print(sl[0])  # Output: 1
print(sl[-1])  # Output: 5

# Finding the index of an element
print(sl.index(2))  # Output: 1

# Checking if an element exists
print(2 in sl)  # Output: True
print(3 in sl)  # Output: False

# Iterating over the sorted list
for item in sl:
    print(item)

# Slicing the sorted list
print(sl[:2])  # Output: SortedList([1, 2])
print(sl[1:])  # Output: SortedList([2, 5])

# Clearing the sorted list
sl.clear()
print(sl)  # Output: SortedList([])

# Example usage of SortedKeyList
skl = SortedKeyList([{'name': 'Alice', 'age': 30},
                     {'name': 'Bob', 'age': 25},
                     {'name': 'Charlie', 'age': 35}],
                    key=lambda x: x['age'])
print(skl)  # Output: SortedKeyList([{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}])

# Adding an element
skl.add({'name': 'David', 'age': 28})
print(skl)  # Output: SortedKeyList([{'name': 'Bob', 'age': 25}, {'name': 'David', 'age': 28}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}])

# Removing an element
skl.remove({'name': 'Alice', 'age': 30})
print(skl)  # Output: SortedKeyList([{'name': 'Bob', 'age': 25}, {'name': 'David', 'age': 28}, {'name': 'Charlie', 'age': 35}])
# Accessing elements by index
print(skl[0])  # Output: {'name': 'Bob', 'age': 25}
print(skl[-1])  # Output: {'name': 'Charlie', 'age': 35}

# Finding the index of an element
print(skl.index({'name': 'David', 'age': 28}))  # Output: 1

# Checking if an element exists
print({'name': 'David', 'age': 28} in skl)  # Output: True
print({'name': 'Alice', 'age': 30} in skl)  # Output: False

# Iterating over the sorted key list
for item in skl:
    print(item)

# Slicing the sorted key list
print(skl[:2])  # Output: SortedKeyList([{'name': 'Bob', 'age': 25}, {'name': 'David', 'age': 28}])
print(skl[1:])  # Output: SortedKeyList([{'name': 'David', 'age': 28}, {'name': 'Charlie', 'age': 35}])

# Clearing the sorted key list
skl.clear()
print(skl)  # Output: SortedKeyList([])