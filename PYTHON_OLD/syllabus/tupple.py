"""tuple is ordered,immutable collection of elements
defined by ()
similar to list but cannot be changed
tuple are faster then list(performance)
ideal for fixed data(location,days of week)
list methods like insert,append,exteend,etc doesnot work.
but count(),index(),list() works
note: convert tuple into list and use such methods and finally bring back to tuple.
"""


tle=(1,3,4,5,6)
# bracket not necessary
newlist=list(tle)
newlist.append(2)
"""note: convert tuple into list and use such methods and finally bring back to tuple."""
print(newlist)
# two=tuple[1] 
# print(type(tuple))
"""tuple operation:
1)concatination:
a="manjil","roman"
b=3,5
print(a+b)

2) repition
a=(2,2)
print(a*10)

"""
""" two methods:
count and index()"""



"""tuple unpacking
a,b,c,d=(1,2,3,4)"""