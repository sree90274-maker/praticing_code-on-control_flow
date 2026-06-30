#conditional statements
#check whether a number is positive or negative
number=int(input("enter a number:"))
if number>0:
	print("positive number")
elif number<0:
	print("Negative number")
else:
	print("Zero")
#check whether a number is even or odd
num=int(input("enter a number:"))
if num%2==0:
	print("even number")
if num%2!=0:
	print("odd number")
print("_______________________")
marks=int(input("enter a marks:"))
if marks>=95:
	print("grade S")
if marks>=90:
	print("grade A")
elif marks>=75:
	print("grade B")
elif marks>=48:
	print("grade c")
else:
	print("student is fail")
#check whether a person is eligible for vote or not
age=int(input("enter a person_age:"))
if age>=18:
	print("eligible for vote:")
if age<=18:
	print("not eligible for vote:")
#check whether a number is divisible or not
num=12
if num%10==0:
	print("the number is divisible")
else:
	print("the number is not divisible")
#find the greater of two number
a=int(input("enter a number:"))
b=int(input("enter a number:"))
if a>b:
	print("a:is greater")
else:
	print("b:is greater")
print("___________________________")
a=int(input("enter a number:"))
b=int(input("enter a number:"))
if a<b:
	print("a:is greater")
else:
	print("b:is greater")
#Check whether a character is a vowel or a consonant.
text=input("enter a text:")
if text in "aeiouAEIOU":
	print("vowel")
else:
	print("consonent")
	
print("___________________________")
#check whether a year is leap year
year=int(input("enter a yearnumber:"))
if year%4==0:
	print("it is a leap year")
elif year%400==0:
	print("it is a leap year")
elif year%100==0:
	print("it is not a leap year")
else:
	print("not a leap year")
print("_____________________________________")
#check whether password correct or not
password=input("Enter password: ")
if password=="durga@123":
	print("Login Successfully")
else:
	print("Incorrect Password")
#check whether character is upper or lowercases
word=input("Enter a character: ")
if word.isupper():
	print("Uppercase")
elif word.islower():
	print("Lowercase")
else:
	print("not charecter")
#using ASII Value comparision
character=input("Enter a character:")
print(ord(character)) #value of a charecter
print("_________________________")
#display the day of the week
print("___________________________")
day=int(input("enter a daynumber:"))#1week=7days
if day==1:
	print("monday")
elif day==2:
	print("tuesday")
elif day==3:
	print("wednesday")
elif day==4:
	print("thursday")
elif day==5:
	print("friday")
elif day==6:
	print("saturday")
elif day==7:
	primt("sunday")
else:
	print("invalid day")
#create a simple calucator
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
operator=input("Enter operator (+,-,*,/):")
if operator=="+":
	print(num1+num2)
elif operator=="-":
	print(num1-num2)
elif operator=="*":
	print(num1 * num2)
elif operator == "/":
	print(num1 / num2)
else:
	print("Invalid operator")
#ATM pin verification
pin=int(input("Enter ATM PIN:"))
if pin==248789:
	print("PIN Verified")
else:
	print("Invalid PIN")
#bank withdrawal
balance=5000
amount=int(input("Enter withdrawal amount:"))
if amount<=balance:
	print("Withdraw amount Successful")
else:
	print("Insufficient Balance")
















