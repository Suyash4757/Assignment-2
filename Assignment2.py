#Q1. Pos,Neg or Zero

def check_num():
    if num>0:
        print("This is Positive Number")
    elif num<0:
        print("This is Negative Number") 
    else:
        print("This is Zero")

num=int(input("Enter any Number:")) 

check_num()

#Q2. Even or Odd

def check_eveodd():
    if num%2==0:
        print("This is Even Number")
    else:
        print("This is Odd Number")

num=int(input("Enter any Number:"))

check_eveodd()

#Q3. accept and return Greater number

def greaternum():
    a=int(input("Enter 1st Number:"))
    b=int(input("Enter 2nd Number:"))

    if a>b:
        return a
    else:
        return b
    
print(greaternum())    

#Q4. voting

def eligible_vote():
    if age>=18:
        print("You are Eligible to Vote")
    else:
        print("You are not Eligible to Vote")


age=int(input("Enter your Age:"))
eligible_vote()            

#Q5 check number divisiblity

def numdivisible():
    if num%5==0:
        print("This Number can be Divisible by 5")
    else:
        print("This Number is not Divisible by 5")

num=int(input("Enter any number:"))
numdivisible()

#Q6 Leap year

def check_leap():
    if (year%400==0) or (year%4==0 and year%100!=0):
        print("This is Leap Year")
    else:
        print("This is not Leap year") 

year=int(input("Enter Year:"))
check_leap()

#Q7 check vow or con

def check_vowcon():
    if a=="aeiou":
        print("This is Vowel")
    else:
        print("This is Consonant")

a=input("Enter any Character:").lower()
check_vowcon()

#Q8 largest among 3

def largest():
    if a>b:
        if a>c:
            print(f"{a} is Greater than {b} and {c}")
        else:
            print(f"{c} is Greater than {a} and {b}") 
    else:
        if b>c:
            print(f"{b} is Greater than {a} and {c}")
        else:
            print(f"{c} is Greater than {a} and {b}") 

a=int(input("Enter 1st Number:"))
b=int(input("Enter 2nd Number:"))
c=int(input("Enter 3rd Number:")) 

largest()

#Q9 Sum of nums from 1 to 100

def son():
    total=0
    for i in range(1,101):
        total+=i
    print(total)

son()

#Q10 Multiplication Table

def Mult_table():
    num=int(input("Enter number for Table:"))

    for i in range(num,num*10,num):
        print(i)

Mult_table()        

#Q11 Square of Number

def son():
    num=int(input("Enter number:"))
    return num*num

print(son())

#Q12 Factorial 

def facto():
    num=int(input("Enter Number for Factorial:"))
    fact=1

    for i in range(1,num+1):
        fact*=i
    print(fact)    

facto()

#Q13 Prime 

def check_prime():
    num=int(input("Enter number:"))

    for i in range(2,num):
        if num%i==0:
            print("Not Prime Number")
            break
        else:
            print("Prime Number")

check_prime()                

#Q14 sum of digit of num

def sod():
    num=int(input("Enter a Number:"))
    sum = 0
    while num > 0:
        digit=num%10
        sum=sum+digit
        num = num // 10
        
    print(sum)

sod()        

#Q15 accepts n and return sum of 1 to n

def son():
    n=int(input("Enter a Number:"))
    total=0
    for i in range(1,n+1):
        total+=i
    print(total)

son()

# -------------------------------Listtt-----------------------------------------

#Q1 list of 10 nums and print

a=[1,2,3,4,5,6,7,8,9,10]

for i in a:
    print(i)

#Q2 largest

a=[24,56,83,22,55]

largest=a[0]

for i in a:
    if i>largest:
        largest=i
print("Largest:",largest)        

#Q3 Smallest

a=[24,56,83,22,55]

smallest=a[0]

for i in a:
    if i<smallest:
        smallest=i
print("smallest:",smallest) 

#Q4 Sum of all elements

a=[10,20,30,40]
total=0

for i in a:
    total+=i
print(total)    

#Q5 Average

a=[10,20,30,40]
total=0

for i in a:
    total+=i
avg=total/len(a)
print(avg)

#Q6 count even nums
a=[1,4,6,8,3]
count=0

for i in a:
    if i%2==0:
        count+=1
print(count)        

#Q7 new list with odd nums
a=[1,2,3,7,9]
odd=[]

for i in a:
    if i%2!=0:
        odd.append(i)
print(odd)        

#Q8 check element exist or not

a=[1,2,4,7,9]

num=int(input("Enter a Number:"))

if num in list:
    print("Number Found")
else:
    print("Number Not Found")    

#Q9 Reverse a list

a=[1,3,5,7,8]
reverse=[]

for i in range(len(a)-1,-1,-1):
    reverse.append(a[i])
print(reverse)

#Q10 2nd largest element

a=[2,4,6,8,9]

largest=a[0]
for i in a:
    if i>largest:
        largest=i
second=a[0]
for i in a:
    if i>second and i!=largest:
        second=i
print(second)                

#-------------------------------Dictionaryy--------------------------------------------------

#Q1 create dictionary
a={"Name":"Suyash","Age":20,"City":"Dombivali"}
print(a)

#Q2 Print all keys

a={"Name":"Suyash","Age":20,"City":"Dombivali"}
for i in a:
    print(i)


#Q3 print all Values

a={"Name":"Suyash","Age":20,"City":"Dombivali"}
for i in a:
    print(a[i])

#Q4 Add key-value pair to existing dict

a={"Name":"Suyash","Age":20,"City":"Dombivali"}

a["ID"]=66
print(a)

#Q5 Update value of existing dict
a={"Name":"Suyash","Age":20,"City":"Dombivali","ID":66}

a["ID"]=67
print(a)

#Q6 chech given key is exists

a={"Name":"Suyash","Age":20,"City":"Dombivali"}

key=input("Enter key:")
if key in a:
    print("Key Exists")
else:
    print("Key Not Found")

#Q7 remove a pair

a={"Name":"Suyash","Age":20,"City":"Dombivali"}

del a["Age"]
print(a)

#Q8 count total no. of pairs
a={"Name":"Suyash","Age":20,"City":"Dombivali"}
count=len(a)
print(count)

#Q9 print all pairs of keys and values

a={"Name":"Suyash","Age":20,"City":"Dombivali"}

for key,value in a.items():
    print(key,":",value)

#Q10 find Student with highest marks
students={"Yash":43,"Yashwardhan":78,"Yashoman":55}
high_stud=""
high_marks=0

for i in students:
    if students[i]>high_marks:
        high_marks=students[i]
        high_stud=i 
print("1st Rank:",high_stud)
print("Highest Score:",high_marks)        