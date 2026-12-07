# a="roman bista "
# print(a)
# print(a.upper())
# print(a.isupper())  
# """ignores special words like #@#$"""
# print(a.capitalize())
# """first letter only capital banaidinxa"""
# print(a.title())
# """first letter and another first letter  capital banaidinxa"""
# print(a.istitle())
# print(a.isalnum())
# """alpha and number check garxa(no space no symbol)"""

# b="44"
# print(b.zfill(6))
# """zero fill to make 6 digits"""
c="basanta"
print(c.count("a"))
"""count :it counts how many times string and numbers """
print(c.find("a"))
"""it check indexing where a located  starts from zero left to right"""
print(c.rfind("a"))
"""it check indexing where a located  starts from  right to left"""
"""index() and rindex similar to find but it gives error while find gives -1"""
print(c.isdigit())
print(c.swapcase())
print(c.rjust(10,"@"))
print(c.replace("b","o"))
print(c.startswith("b"))
print(c.endswith("b"))
print(c.isspace())
print(c.isprintable("basanta"))
print(c.isalpha())