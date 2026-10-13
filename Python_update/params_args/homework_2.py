#def greet(name):
#    return f"Hello, {name}"


#print(greet(name="Ann", lang="en")) 

def greet(name, lang="en"):
    if lang == "en" or lang == "":
        return f"Hello, {name}"
    elif lang == "es":
        return f"Hola, {name}"
    elif lang == "fr":
        return f"Bonjour, {name}"
    else:
        return f"Hi, {name}"

print(greet(name="Ann", lang="en"))

#============

#def total(*args):
#    return sum(args)


#def wrapper(values):
#    return total(values)


#print(wrapper([1, 2, 3]))


def total(*args):
    return sum(args)


def wrapper(values):
    return total(*values)


print(wrapper([1, 2, 3]))
