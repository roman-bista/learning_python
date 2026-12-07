""" mutable : can be changed eg: list set dictonary but memory adress remains same
    : cannot be changed. eg  string,int,tupple bool.. but different memory address
eg:a=["a","d",2]
    print(id(a))
a.append("g")
print(a)
print(id(a))
    """

# a=[1,2,3,4,5]
# a[0]=3
# print(a)

"""stri="abcdef"
stri[0]="f"        this is wrong because string cannot be chANGED
print(stri)"""


"""id() fn give the memory address of data """
# ab="dldld"
# print(ab)
# print(id(ab))

# x=10
# print(x)
# print(id(x))
# x=x+1
# print(x)
# print(id(x))  

"""is function check identity memory adress check garxa
give true or false 
but
a==b check the value is equall"""
# a=[1,32,34]
# print(id(a))
# b=[3,55,00]
# print(id(b))
# print(a is b)
# print(a==b)

""" == value equality : are value same?
    is  identity(memory): are they same objects?
"""