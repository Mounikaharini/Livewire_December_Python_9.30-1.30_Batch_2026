'''
#print("Mounika")
Mounika = 10
print(Mounika)
print(10)
print(52.36)
help("keywords")

#Data types
a = 10
print(a)
print(type(a))
a = 10.8975
print(a)
print(type(a))
a = False
print(a)
print(type(a))
a = "False"
print(a)
print(type(a))
a = [1,1,"hi",[1,2,3],True]
print(a)
print(type(a))
a = (1,1,"hi",[1,2,3],True)
print(a)
print(type(a))
a = {1,1,"hi",True}
print(a)
print(type(a))
a = {1:"one",2:"two",1:"three"}
print(a)
print(type(a))

#Arithmetic operator -> + - * / // % **
a = 10
b = 25
print(10+10)
print(a+39)
print(a+b)
print(a-b)
print(a*b)
print(b/a)
print(b//a)
print(b%a)
print(2**3)

#Assignment Operator -> = == -= *= /= //= %= **=
a = 10
a+=20
print(a) # a = 30
a-=10  
print(a) # a = 20
a*=2
print(a) # a = 40
a/=10
print(a) # a = 4
a//= 3
a = int(a)
print(a) # a = 1
a%=2
print(a) # a = 1
a**=4
print(a) # a = 1

#comparision operator -> == != < > <= >=
print(10==10)
print(10!=90)
print(52<52)
print(52<=52)
print(658>78)
print(250>=63)

#logical operator -> and or not
print((10==10) and (20==90))
print((10==10) and (20!=90))
print((10==10) or (20==90))
print(not(10==10))

#membership operator -> in not in
a = ['a','e','i','o','u']
x = input("Enter a character : ")
print(x in a)
print(x not in a)

#identity operator -> is is not

x = 10
y = 10
z = 90
print(x is y)
print(x is z)
print(x is not y)
print(x is not z)

'''
print(204&85)
print(204|85)
print(204^85)
print(153<<2)
print(153>>2)
print(~5)
print(~(-5))
