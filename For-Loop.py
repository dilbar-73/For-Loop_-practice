# For loop and For-else loop Practice

#1.write a program to print even number in a given range
# ans-->
    # sn=2
    # en=20
    # for val in range(sn,en+1):
    #     if val%2==0:
    #         print(val)

#2. waite program to print factor for a given  number?
#ans-->
# num=20
# for val in range(1,num+1):
#     if num%val==0:
#         print(val)

#3.write a program to check given number is prime or not?
# ans-->
# 1st way-->
# num=7
# count=0
# for val in range(1,num+1):
#     if num%val==0:
#         count+=1
# if count==2:
#     print('prime number')
# else:
#     print('not a prime number')
# 2nd way--> 50% of iterations
# num=5
# count=0
# for val in range(2,(num//2)+1):
#     if num%val==0:
#         count+=1
#         break
# if count==0:
#     print('prime number')
# else:
#     print('not a prime number')
# 3rd way--> with less iterations
# num=11
# if num>1:
#     for val in range(2,int(num**0.5)+1):
#         if num%val==0:
#             print('not a prime number')
#             break
#     else:
#         print('prime number')

#4.write a program to print factorial of a given number?
# ans-->
# num=5
# fact=1
# for val in range(1,num+1):
#     fact*=val
# print(fact)

#5.write a program to print composite number?
# ans-->
# num=6
# count=0
# for val in range(1,num):
#     if num%val==0:
#         count+=1
# if count>2:
#     print('composite number')
# else:
#     print('not a composite number')

#6.write a program to print given number is perfect or not?
# ans-->
# num=6
# sum_fact=0
# for val in range(1,num): 
#     if num%val==0:
#         sum_fact+=val
# if sum_fact==num:
#     print('perfect number') 
# else:
#     print('not a perfect number')

#                or
# for val in range(1,num//2+1):
#     if num%val==0:
#         sum_fact+=val
# if sum_fact==num:
#     print('perfect number')
# else:
#     print('not a perfect number')