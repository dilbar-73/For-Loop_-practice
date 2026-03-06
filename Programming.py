#1.Wap to check given number is prime number or not using function.
# and-->
# def  prime(num):
#     if num>1:
#         for val in range(2,int(num**0.5)+1):
#             if num%val==0:
#                 return 'not prime number'
#         return 'prime number'
#     return 'not prime number'
# num=10
# print(prime(num))
#2.Wap to check given number is armstrong number or not using function.
# and-->
# def armstrong(num,sum=0):
#     power=len(str(num))
#     dup=num
#     while num>0:
#         rem=num%10
#         sum+=rem**power
#         num//=10
#     if sum==dup:
#         return 'armstrong number'
#     return 'not armstrong number'
# num=153
# print(armstrong(num))
#3.create a to addd all the digits in a number using function?
# and-->
# def digits(num,sum=0):
#     while num>0:
#         sum+=num%10
#         num//=10
#     return sum  
# num=1234
# print(digits(num))
#4.Wap to find the factorial of a number using function?
# and-->
# def factorial(num,fact=1):
#     while num>0:
#         fact*=num%10
#         num//=10
#     return fact 
# num=1234
# print(factorial(num))
# 5.crate a fucntion to reverse a number
# and-->using place value
# def reverse(num,rev=0):
#     place=10 ** (len(str(num))-1)
#     while num>0:
#         rem =num%10
#         rev+=rem*place
#         place//=10
#         num//=10
#     return rev
# num=234
# print(reverse(num))
# and-->without using place value
# def reverse(num,place=1,rev=0):
#     while num>0:
#         rem=num%10
#         rev+=rem*place
#         num//=10
#         place*=10
#     return rev
# num=234     
# print(reverse(num))
#6.create a function to check given number is strong number or not?
# and-->
# def factorial(num,fact=1):
#     if num>0:
#         for val in range(1,num+1):
#             fact*=val
#         return fact
#     return 'not possible'
# def digits(num,sum=0):
#     while num>0:
#         rem =num%10
#         sum+=factorial(rem)
#         num//=10
#     return sum
# def strong(num):
#     if num==digits(num):
#         return 'strong number'
#     return 'not strong number'
# num=145
# print(strong(num))
#7.crate a function to check given number is palyprime or not?
# and-->
def prime(num):
    if num>1:
        for val in range(2,int(num**0.5)+1):
            if num%val==0:
                return False
        return True
    return False
def palindrome(num,rev=0,place=1):
    while num>0:
        rem=num%10
        rev+=rem*place
        num//=10
        place*=10
    return rev
def palyprime(num):
    if prime(num) and num==palindrome(num):
        return 'palyprime number'
    return 'not palyprime number'       
num=131
print(palyprime(num))


