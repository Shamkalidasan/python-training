def first_and_last(s):
    if len(s) == 1:
        return s + s
    elif len(s) == 0:
        return ""
    else:
        return s[0] + s[-1]


print(first_and_last("python"))
print(first_and_last("a"))  
