# def func (a,b):
#     print(a)
#     print(b)
#     return a+b
# c = func(2,20)
# print(c)

# def func(a=10,b=20):
#     print(a)
#     print(b)
#     return a+b
# c = func(21)
# print(c)
# print("\n")

# c = func(5,25)
# print(c)
# print("\n")

# c = func(b=29)
# print(c)

def add(*args):
    print(type(args))
    return sum(args)

print(add(1,2,3))
print(add(1,2,30,40,50))

    