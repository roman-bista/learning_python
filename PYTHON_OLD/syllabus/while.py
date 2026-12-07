"""A while loop repeatedly executes a block of code as long as a Boolean condition remains true. It is ideal when the number of iterations is not known in advance."""

# num=int(input("enter number u want table of "))
# x=1

# while x<=10:
#     print(f"{num} * {x}= {num*x} ")
#     x=x+1

# a=256
# while a>0:
    # print(a%10) modulus return remainder
    # a=a//10 floor division

"""accept a number and print reverse"""
# a=int(input("enter a number u wnat to reverse"))
# rev=0
# while a>0:
#     rev=rev*10+a%10"""modulus extract last digit number"""
#     a=a//10  """last digit remove garza"""
# print(rev)

"""palindrome check : reverse and non reverse is equall"""
# a=int(input("enter a number u wnat to reverse"))
# b=a
# rev=0
# while a>0:
#     rev=rev*10+a%10
#     a=a//10  

# if rev==b:
#     print(" it is a palindrome number")

"""game"""
import random
num=random.randint(1,10)
tries=0
while True:
    guess=int(input("please guess your number between 1 and 10: "))
    if num==guess:
        tries=tries+1
        print(f"u r right you guess the num is {tries} tries")
        break
    elif num<guess:
        print("go a lower")
        tries+=1
    elif num>guess:
        print("go to a little higher")
        tries+=1
    else:
        tries=tries+1
        print("u r wrong")
    