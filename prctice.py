'''n=int(input("enter the number"))
a=0
b=1
for i in range(n):
    print(a,end=" ")
    c=a+b
    a=b
    b=c
x=[1,3,4,5,6,6,6,6,6,6,6,3,6,6,6,6,]
x.clear()
print(x)
x=int(input("enter the number:"))
y=int(input("enter the second number:"))
print(x+y)
r=float(input("enter the radius of circle:"))
print(r*3.14*r)
x=int(input("enter the age:"))
if(x<18):print("enjoy your life")
elif(x==20):print("aa gye ga... marane")
for i in range(5):
    print()
    for j in range(5):
        print("*",end='')
x=int(input("enter the number:"))
tot=0
while(x>0):
   dig=x%10
   tot=tot+dig
   x//10
print("the sum of all digit of x:",tot)
x=int(input("enter the number:"))
fact=1
while(x>0):
    fact=fact*x
    x=x-1
print(fact)    
n=int(input("enter the number"))
a=0

b=1
print(a,b,end="")

while(n-2):
    c=a+b
    a=b
    b=c
    print(c,end="")
    n=n-1
for i in range(5):
    if i==2:
        continue
    else:print(i)
str="skyyadav"'''
'''print(str.capitalize())
print(str.upper())
print(str.lower())
print(str.title())
print(str.count("y"))
print(str[7:0])
str="hey how are you are you fine"
word=str.split()
print(word)
str1="sky,yadav,hey,hey,python"
wor='''
'''name=['sky','yadav','shivam']
name.append('yadav')
print(name)
name.insert(2,"yes")
print(name)
print(name.index('yes'))
print(name.pop(2))
print(name.count("sky"))
name.remove("yadav")
print(name)
name.sort()
print(name)
name.reverse()
print(name)
#name.clear()
print(name)
print(name[2])
number=[1,2,3,4]
num=number+name
print(num)
name.extend([1,23,"sky"])
print(name)
square=[x*x for x in range(1,6)]
print(square)
str="sKy yadav"
print(str.count("y"))
print(str.index("y"))
str.casefold
#print(str)
#print(str.center(50,"_"))
#data=str.encode()
#print(type(data))
print(str.find("y"))#after given value is not found it return -1
print(str.index("v"))#after give substring is not found it returns valueError
name="sky"
age=18
print("name: {},age:{}".format(name,age))
tup=(1,2,"sky")
x,y,z=tup
print(x,y,z)
print(len(tup))
print('yadav' in tup)
#add number 90 in tuple whereus tuple is immutable
lists=list(tup)
lists.append(90)
lists.extend([1,4,2,3,4])
tup=tuple(lists)
print(tup)
print(type(tup))
print(tup.index('sky'))
print(tup.count(4))


def sky(name):
    print(name)
sky("shivam") 
def result(x,y):
    print(x+y)
result(20,45)



def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
result=fact(5)
print(result) 



def compute(x):
    return [i**2 for i in x if i%2==0]
print(compute([1,2,3,4,5]))
tup=(1,)#single value in a tuple not a tuple without ,
print(tup)
print(type(tup))333333




x=float(input("enter first number:"))
op=input("enter operators(+,-,/,*):")
y=float(input("enter the second number:"))
if op == "+":print(x+y)
elif op == "-": print(x-y)
elif op == "*": print(x*y)
elif op == "/": print(x/y)
else:
    print("invalid input please enter valid input")'''
def char_frequency(text: str) -> dict[str, int]:
    
    counts: dict[str, int] = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return counts

print(char_frequency("shivam yadav"))

















        
             
        
        
        


    
    


    

    

    