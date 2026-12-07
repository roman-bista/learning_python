"""dictonary is unordered and mutable stored in form of key and pair
1)direct access:use key to access eg: student["name].but if key doest
exist it gives error.

2)Accessing value using get(): never gives error and we can set default value eg
print(student.get("address","not available"))
3)update:
student["phone"]=982388

"""
# student={"name":"Roman",
#         "class":14}
# print(student["phone"])=982388
# print(student["name"])
# print(student["class"])
# student["class"]=15
# print(student["class"])
# print(student.get("name"))
# student["phone"]=982388

"""merge two dictonary"""

# d1={10:100,20:200}

# d2={30:300,30:300}

# for i in d2:
#     d1[i]=d2[i]
# print(d1)

"""sum"""

# d={10:100,20:200}

# sum=0

# for i in d:
#     sum+=d[i]
#     print(i)
# print(sum)
a=[1,2,1,3,5,7,4,3,2,4,6,3,4,5,6]
d={}
for i in a:
    if i in d.keys():
        d[i]+=1
    else:
        d[i]=1
print(d)