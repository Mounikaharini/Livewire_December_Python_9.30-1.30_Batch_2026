'''
#sequence control
-> step by step execution .. there is no loop , selection ctl
#selection control
-> block of code executes based on the condition .. one block only execute
->simple if
->if - else
-> if - elif - else
-> nested if

print("Program started...")
a = int(input("Enter a number : "))
b = int(input("Enter a number : "))
c = a+b
print("The output is :",c)
print("Program Ended")

x = int(input("Enter a number : "))
if x==2027:
    print("Happyyy New Year....!!")

x = int(input("Enter a number : "))
if x==2027:
    print("Happyyy New Year....!!")
else:
    print("Wish you a Happy day")

x = int(input("Enter a number : "))
if x==2027:
    print("Happyyy New Year....!!")
elif x>2027:
    print("Advance Happy New Year...!!!")
else:
    print("Have a great year...!!!")

age = int(input("Enter Your Age : "))
if age>=10 and age<=45:
    ticket = input("DO You Have Ticket ?? (yes/no) :")
    if ticket=="yes":
        print("Allowed To Ride")
    elif ticket=="no":
        print("Not allowed to ride")
    else:
        print("Invalid option")
else:
    print("Not eligible due to age criteria")


a = 90
b = 89
if a<b:
    print(a)
else:
    print(b)

a = -90
if a>=0:
    print(a)
else:
    print(-a)

b = 981
if b%2==0:
    print("even")
else:
    print("odd")

#multiple of 5 , 8 , 10 -> yes / no
a = 40 
if a%5==0 and a%8==0 and a%10==0:
    print("yes")
else:
    print("no")   

a = int(input("Enter number  1: "))
b = int(input("Enter number  2: "))
c = input("Enter the operator (+,-,*,/):")
if c=="+":
    print(a+b)
elif c=="-":
    print(a-b)
elif c=="*":
    print(a*b)
elif c=="/":
    print(a/b)
else:
    print("Invalid operator")

#iterative control
#loop -> entry -> for , while

for i in range(1,10,1):
    print(i)

for i in range(10,0,-1):
    print(i)

#2 4 6 8 10
for i in range(2,11,2):
    print(i)
#2 x 1 = 2
for i in range(1,11,1):
    print(f"2 x {i} =",2*i)

for i in range(10,0,-1):
    print(f"2 x {i} =",2*i)

# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *

for j in range(1,6,1):
    for i in range(1,6,1):
        print("*",end=" ")
    print()

for j in range(1,6,1):
    for i in range(1,6,1):
        if i%2==0:
            print("-",end=" ")
        else:
            print("*",end=" ")
    print()





for j in range(1,6,1):
    for i in range(1,6,1):
        if i%2!=0:
            print("-",end=" ")
        else:
            print("*",end=" ")
    print()



for j in range(1,6,1):
    for i in range(1,6,1):
        if j%2==0:
            print("-",end=" ")
        else:
            print("*",end=" ")
    print()

for j in range(1,6,1):
    for i in range(1,6,1):
        if j%2!=0:
            print("-",end=" ")
        else:
            print("*",end=" ")
    print()

for j in range(1,6,1):
    for i in range(1,6,1):
        if j%2!=0 and i%2==0:
            print("*",end=" ")
        elif j%2==0 and i%2!=0:
            print("*",end=" ")
        else:
            print("-",end=" ")
    print()

for j in range(1,6,1):
    for i in range(1,6,1):
        if j%2!=0 and i%2==0:
            print("-",end=" ")
        elif j%2==0 and i%2!=0:
            print("-",end=" ")
        else:
            print("*",end=" ")
    print()

s = 0
for i in range(1,11,1):
    s = s + i
print(s)
'''
#given prime or not

f = 0
m = int(input("Enter a number : "))
for i in range(1,m+1,1):
    if m%i==0:
        f+=1
if f==2:
    print("prime")
else:
    print("Not a prime")

#1 2 3 5 6 10 15 30
#1 5 11 55
#250 - 1 2 5 10 25 50 125 250
#for i in range(2,n,1) -> f =0
#for i in range(2,n/2+1,1)-> f=0
#if even ? -> not a prime ... odd -> loop check -> f=0


n = 10 ->
O(n) => 1 to 10
O(n-2) => 2 to 9
O(log n) => 2 to 5







