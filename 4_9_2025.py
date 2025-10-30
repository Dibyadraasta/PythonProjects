# Program to print name 10 times
# i= 1
# while i<=10:
#     print("S")
#     i+=1
# Program to print 1 to 10
# i=1
# while i<11:
#     print(i)
#     i+=1
# Program to print 10 to 1
# i=10
# while i>0:
#     print(i)
#     i-=1
# Program to print table of any number
# i=1
# x=eval(input("enter the number : "))
# while i<=10:
#     print(f"{x} * {i} = {x*i}")
#     i+=1
# Program to print the total number of digit
# x=eval(input("enter your number :"))
# i=0
# if x==0:
#     print("Single didgit")
# else:
#     while(x>0):
#         x//=10
#         i=i+1
# print(i)
#Add n numbers
# x=eval(input("enter the number :"))
# i=0
# sum=0
# while(i<=x):
#     sum=sum+i
#     i=i+1
# print(sum)
# Program to reverse a number
# num=eval(input("Enter a numbber : "))
# rev=0
# while(num>0):
#     rem=num%10
#     rev=rev*10+rem
#     num=num//10
# print(rev)    
# TO check number is Paliandrom or not
# x=eval(input("enter the number"))
# temp=x
# rev=0
# while(x>0):
#     rem=x%10
#     rev=rev*10+rem
#     x=x//10
# if(rev==temp):
#     print("Pallian")
# else:
#     print("not palian")        
# For factorial of a number
# x=eval(input("enter the number :"))
# i=1
# Fac=1
# if(x==0):
#     print("Fac is 1")
# else:
#    while(i<=x):
#      Fac=Fac*i
#      i=i+1
# print(Fac)
"""Print the  series of Table"""
# x=eval(input("enter the number"))
# i=1
# while(y<x):
#       y=1
#       while(i<=10):
#          T=y*i
#        i=i+1
#        print(T)
    
# y=y+1

# f = eval(input("Enter the 1st number: "))
# l = eval(input("Enter the last number: "))
# while(f<=l):
#     i = 1
#     print(f"table of {f}")
#     while(i<=10):
#         print(f"{f} * {i} = {f*i}")
#         i= i +1
    # f = f+1
# Program to find the single digited value of a number
# x=eval(input("enter number"))
# while(x>9):
#     sum=0
#     while(x>0):
#         sum=sum+(x%10)
#         x=x//10
#     x=sum
# print(x)
# Fibonaci Series
# x=eval(input("Enter the term : "))
# fn,sn=0,1
# c=0
# while(c<x):
#     print(fn)
#     # fn,sn=sn,fn+sn
#     # c=c+1
#     t=fn+sn
#     fn=sn
#     sn=t
#     c=c+1
# Armstrong Number
num = int(input("Enter a number: "))
original_num = num
sum_of_powers = 0
num_digits = 0

while num > 0:
    num //= 10
    num_digits += 1

num = original_num  

while num > 0:
    digit = num % 10
    sum_of_powers += digit ** num_digits
    num //= 10


if sum_of_powers == original_num:
    print(f"{original_num} is an Armstrong number.")
else:
    print(f"{original_num} is not an Armstrong number.")

