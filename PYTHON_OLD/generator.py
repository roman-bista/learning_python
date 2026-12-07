# import sys
# def crea():
#     list=[]
#     i=1
#     while i<=200:
#         list.append(i)
#         i+=1
#     return list
# print(crea())

# z=sys.getsizeof(list)
# print(z)
# print([num+10 for num in crea()])


def create():
    i=1
    while i<=100:
        yield i
        i+=1
print(create())
x=create()
print(next(x))
print(next(x))
print(next(x))
print(list(x))