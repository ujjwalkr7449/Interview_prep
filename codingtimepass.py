"""
#SWAPping 
a=int(input("ENTER A NUMBER A: "))
b =int(input("enter a value of B :"))
temp=a
a=b 
b=temp
print(a, b)"""


"""#armstrong 
a=int(input("ENTER A NUMBER "))
len1=len(str(a))
cube=0
while a>0:
    rem=a%10
    cube=rem**len1+cube 
    a=a//10
print(cube)"""

"""#palirome
a=int(input("ENTER A NUMBER "))
rev=0
ans=a
while a>0:
    rem=a%10
    rev=rem+rev*10
    a=a//10
if rev==ans:
    print("palirome")
else:  
    print("not a palirome")"""
#HCF
a=int(input("ENTER A NUMBER A: "))
b =int(input("enter a value of B :"))
s=[]
for i in range(1, min(a, b) + 1):
    if a%1==0 and b%i==0:
        s.append(i)
print("HCF of", a, "and", b, "is", max(s))