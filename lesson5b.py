# functions with parameters

def greet(name):
    print(f"Good afternoon {name}")

greet("Mor")    
greet("Lucy")


def add(num1,num2):
    sum=num1+num2
    print(f"The sum is {sum}")
add(20,89)    
add(30,40)

def sub(num1,num2):
    difference=num1-num2
    print(f"The difference is {difference}")

sub(40,10)  


def interest(p,r,t):
    prt=p*r/100*t
    return prt

p=int(input("Entr principle amount: "))
r=float(input("Enter rate: "))
t= int(input("Enter time: "))

si= interest(p,r,t) 
print(si)

   

