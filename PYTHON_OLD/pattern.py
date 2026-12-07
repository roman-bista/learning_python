"""****
   ****
   ****
   ****
"""
# for i in range(4):
#     for j in range(4):
#         print("*",end=" ")
#     print()

"""*
**
***
****"""

# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()
# another way
n=4
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

""" ****
    ***
    **
    *"""
# for i in range(5,1,-1):
#     for j in range(i-1):
#         print("*",end=" ")
#     print()

"""*1234
  ***
 *****
*******"""
# for i in range(1,5):
#     print(" "*(4-i),end="")
#     print("*"*(2*i-1))
"""*******4321
 *****
  ***
   *"""
# for i in range(4,0,-1):
#     print(" "*(4-i),end="")
#     print("*"*(2*i-1))
#    *
#   ***
#  *****
# *******
#  *****
#   ***
#    *
r=4
for i in range(1,r+1):
    print(" "*(r-i),end="")
    print("*"*(2*i-1))
    
for i in range(4,0,-1):
    print(" "*(4-i),end=" ")
    print("*"*(2*i-1))