"""set is unordered collection of unique elements
-defined by {} or set() constructor
-indexing slicing is not possible
-no repetition of value allowed
"""

a={1,2,3,3,4,"manjil"}  
print(a)
a.add(5)
a.update({6,7,8},[9,10])
a.remove(2)
b=a.copy()
b.remove(4)
print(a.union(b))
print(a|b)
print(b)
print(a)
# b={} empty curly bracket means dictonary
# print(type(b))   
# no duplicate value can be written
# b=set()
# print(type(b))

"""basic operations:
1) no repition allowed
2)len()
3)3 in a or 3 not in a
4)for loop in set allowed
5)add(): add only one element(value) to a set and ignores duplicate
6)update(): add iterable value like list,tuple or set. merge hunxa
7)remove(): remove one element give error if not present
8)discrad(): remove one element but no error if not present 
9)pop():delete one rnd variable 
10)copy():copy the value but in different mwmory location
11)clear():clear all data

math function:
1)union(){similar to or operator}: merge all data but only one duplicated data
2)intersection(){and}:common term only
3)difference():
4)symmetric_difference(): remove common then add remaings
5)issubset():check if one set is completly in another
6)isuperset(): 
7)isdisjoint(): true if set have no common elements


"""