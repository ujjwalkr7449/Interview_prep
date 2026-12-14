"""
#SWAPping 
a=int(input("ENTER A NUMBER A: "))
b =int(input("enter a value of B :"))
temp=a
a=b 
b=temp
print(a, b)"""


#armstrong 
a=int(input("ENTER A NUMBER "))
len1=len(str(a))
cube=0
while a>0:
    rem=a%10
    cube=rem**len1+cube 
    a=a//10
print(cube)
