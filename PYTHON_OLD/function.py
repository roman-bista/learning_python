"""a function defintion begins with a def keyword
fn_name(input_values called parameter)

"""
# args:
# def show(*num):
#     z=num[0]+num[1]+num[2]
#     print(z)
# show(1,2,3)


"""kwargs for many keyword argument
collect multiple keyword argument into dictornary"""
# def show(**num):
#     z=num["a"]+num["b"]+num["c"]
#     print(z)
# show(a=1,b=2,c=3)

# def greet():
#     return"hell"+"ok"
# text=greet()
# print(text)
# my_var=2
# def my_func():
#     my_var = 10
#     print(my_var)
# my_func()
# print(my_var)

"""fn palindrome"""

def palindrome(st):  
    rev="" 
    for i in range(len(st)-1,-1,-1):
        rev=rev+st[i]
    if rev==st:
        print("palindrome")
    else:
        print("it is not palindrome")
palindrome("roman")