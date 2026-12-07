# for loop in list:
"""A for loop goes through:

a range of numbers

a list

a string

a file

any iterable

All of these have a known end. 
"""
# here x is variable and this loop goes one by one
# fruits=["apple","banana","orange"]
# for x in fruits:
#     print(x)


# # now for dictonary for printing both key and value
# a={"1":"ram","2":"roman"}
# for i,j in a.items():
#     print(i,j)


# # now for dictonary for printing  key
# a={"1":"ram","2":"roman"}
# for i in a.keys():
#     print(i)


# # now for dictonary for printing  values
# a={"1":"ram","2":"roman"}
# for i in a.values():
#     print(i)


# for loop in range and this print all 100 numbers
# for i in range(1,101):
#     print(i)

# # one gap num upto 100
# for i in range(1,101,2):
#     print(i)


# a="hello"
# for x in a:
#     print(x)

# sum of 100 numbers
# sum=0
# for i in range(1,101):
#     sum=sum+i
# print("sum=",sum)


# fruits=["apple","banana","cheery"]
# for i,j in enumerate(fruits):
#     print(i,j)


# fruits=["apple","banana","cheery"]
# for i in range(len(fruits)):
#     print(i,":",fruits[i])

# table of 5
# for i in range(1,11):
#     a=5*i
#     print("5 *",i,"=",a)
# a="roman"
# print(len(a))
# for i in range(len(a)):
#     print(a[i],end=" ")

# a="roman is cool"
# for i in a:
#     print(i)
"""shryians ai school"""

# accept a integer and print hello world n times
# num=int(input("enter  a integer number : "))
# for i in range(num):
#     print("hello world")

# print  a NATURAL NUMBER UPTO N
# n=int(input("enter  a integer number : "))
# for i in range(1,n+1):
#     print(i)
# reverse for loop print n to 1
# n=int(input("enter  a integer number : "))
# for i in range(n,0,-1):
#     print(i)
# sum up to n terms
# n=int(input("enter  a integer number : "))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
# print(f"ur sum is {sum}")
"""fatorial"""
# n=int(input("enter  a integer number : "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(f"your factorial of {n} is",fact)

"""print sum of all even and odd in range give by user"""

# n=int(input("enter  a integer number : "))
# even_sum=0
# odd_sum=0
# for i in range(0,n+1):
#     if i%2==0:
#         even_sum=even_sum+i
#     else:
#         odd_sum+=i

# print(f"Sum of all even numbers from 0 to {n}: {even_sum}")
# print(f"Sum of all odd numbers from 0 to {n}: {odd_sum}")


"""factor"""
# n=int(input("enter  a integer number : "))
# for i in range(1,n+1):
#     if n%i==0:
#         print(f"{i} is factor of {n}")
#     else:
#         print(f"{i} is not a factor of {n}")

"""accept a number and check if it is a perfecy==t number or not"""
# n=int(input("enter  a integer number : "))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         print(i)
#         sum=sum+i
# if sum==n:
#     print("your number is perfect")

"""reverse a string by two ways"""
# a="string"
# print(len(a))
# print(a[::-1])
# a="STRING"
# b=""
# for i in range(len(a)-1,-1,-1):
#     b=b+a[i]
# print(b)

"""check a string is a palindrome or not
# palindrome= entered and reverse is equall or same we can say it is a PALINDROME"""
# a="STRING"
# b=""
# for i in range(len(a)-1,-1,-1):
#     b=b+a[i]
# if b==a:
#     print("it is palindrome number")
# else:
#     print("it is not palindrome")