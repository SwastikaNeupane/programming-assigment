# import math
# radius = float(input('enter radius'))
# Area = (math.pi*radius**2)
# print(f'area is: {Area:.2f}')
# # #wap to enter the radius of circle as a floating point nummber and calcuklate its are by rounding to two decimal number


# #wap to enter the price of a single item as a floating point number and the quantity purchased as an integer calculate the sub totatl and add 13% vat and print the final totaal amount payable rouned to two decimal places
# price = float(input("enter price of a single item"))
# quantity = int(input("enter quantity "))
# subtotal = price*quantity
# vat = (13/100)*subtotal
# total =subtotal + vat
# print(total)

#wap to enter employees hourly wage as a floating point number and the number of hours they worked this week as an integer calculate their total weekly salary using the forrmula salary = wage * hours
# wage = float(input('enter wage'))
# hours = int(input('enter hours'))
# salary = wage * hours
# print(salary)

#wap a program that prompts the user to enter their weight in kilogram and their height in meters both as floating point number . calculate their body 
#mass index (bmi) using the formula bmi= weight/(height**2) .store he result in a variable and print the final BMI to one decimal place
 # weight = float(input('enter weight in kg'))
# height = float(input('enter height in meters'))
# bmi = weight/(height**2)
# print(f'the bmi is: {bmi:.1f}')

#wap to check wheather a number is prime or not
# import math
# a = int(input('enter a number'))
# if a <= 1:
#     print('invalid')
# else:
#     for i in range(2 ,int(math.sqrt(a)) + 1):
#         if(a % i== 0):
#             print('not prime')
#             break
#     else:
#         print('prime')

            
# wap to print odd form 1 to 20
# i = 1
# for i in range(1, 20, 2):
#     print(i)

# # wap to print table of 57
# # for i in range(1,11):
# #     print(i*57)


# take two integer a and b , find and print numbers between 1 to 1000 which is divisible by both numbers
# a = int(input('enter a number'))
# b = int(input('enter a number'))
# for i in range(1,1001):
#     if(i%a==0 and i%b==0):
#         print(i)

# import keyword
# print(len(keyword.kwlist))

#diff types of formatting string
# name = "jpt"
# marks= 99
# print('hello' , name, '\n your marks is', marks)
# print('hello' + name+ '\n your marks is'+ str(marks))
# print('hello %s your marks is %d' %(name, marks))
# print('hello {} your marks is {}'.format (name, marks))
# print(f'hello {name} your marks is {marks}')




# customer_name= "krishna rana"
# amount = 7000
# txn_date = "02-dec-2026"
# bank_name = "siddhartha bank"
# print(f'dear {customer_name} \n your account has been credited by NPR {amount} \n on {txn_date} \n thankyou for banking with {bank_name}')



# bank_name = 'siddartha'
# reslt = bank_name.center(20,"*")
# print(reslt)  # center method works on (n+1}/2 and (n-1)/2 on right and left side repectively
# print(bank_name.rjust(10,"*"))
# print(bank_name.ljust(10,"*"))



# customer_name= "krishna rana"
# amount = 7000
# txn_date = "02-dec-2026"
# bank_name = "siddhartha bank"
# transaction = "transaction receipt"
# print(bank_name.upper().center(40))
# print(transaction.upper().center(40))
# print("*" * 40)
# print(f"account holder: {customer_name.rjust(20)}")
# print(f"date: {txn_date.rjust(29)}" )
# print(f"credited amount: {str(amount).rjust(11)}")
# print("*" * 40)




# battery = 15
# if battery < 20:
#     print('charge your phone')


# age = int(input('enter ur age'))
# if age >= 18:
#     print('u can watch')
# else:
#     print('u cant watch')



# marks = 98
# if marks >= 40:
#     print('pass')
# else:
#     print('fail')



# uhave = 5000
# withdraw = 3000
# if uhave > withdraw:
#     print('successfull withdraw')
#     print('remaining balance', uhave)
# else:

#     print('issuficient balance')





# marks = 40
# if marks<0 or marks > 100:
#     print('invalid marks')
# elif marks >= 90:
#     print('A+')
# elif marks >=80:
#     print('A')
# elif marks >=60:
#     print('B+')
# elif marks >=40:
#     print('B')
# else:
#     print('fail')





# firstname = input('enter first name').strip()
# lastname = input('enter last nanme').strip()
# email = input('enter email').strip()
# reemail = input('eneter re email').strip()
# password = input('enter password')
# if firstname == '':
#     print('this field canntot be empty')
# elif not firstname.isalpha():
#     print('this field contains only alphabet')
# elif lastname =='':
#      print('this field canntot be empty') 
# elif not lastname.isalpha():
#     print('this field contains only alphabet')
# elif "@" not in email or '.' not in email:
#     print('emial must contain both charcters')
# elif reemail != email:
#     print('email doesnot match first email')
# elif len(password)<6:
#     print('password must be greater than 6 char')
# else:
#     print('account created succefully')




# number = int(input('enter a number'))
# if number > 0:
#     print('positive')
# elif number < 0:
#     print('negative')
# else:
#     print('zero')



# character = input('enter character').lower()
# if character in 'aeiou':
#         print('vowel')
# else:
#         print('consonent')


# num = int(input('enter a number'))
# if num > 0 and num < 100:
#     print('the number is between 1 nd 100')
# else:
#     print('it is not')

# num = int(input('enter a number'))
# if num % 2 ==0:
#     print('even')
# else:
#     print('odd')


# num1 = int(input('enter first number'))
# num2 = int(input('enter second number'))
# operator = input('enter operator')
# if operator == '+': 
#    print(num1+num2)
# elif operator == '-':
#    print(num1-num2)
# elif operator== '*':
#    print(num1*num2)
# elif operator == '/':
#    print(num1/num2)
# else:
#    print('invalid operator')




# num = input('enter a number')
# if num %7 == 0 :
#     print('the number is divisible by 7')
# else:
#     print('it is not')


# currentfloor = 5
# userfloor = 3
# if currentfloor < userfloor:
#     print('the lift should go up')
# elif currentfloor > userfloor:
#     print('the lift should go down')
# else:
#     print('stay at current')


# light = input('enter traffic light color')
# if light == ' red':
#     print('stop')
# elif light == 'yellow':
#     print('wait')
# elif light =='green':
#     print('go')
# else:
#     print('invalid color')




# age = int(input('enter your age'))
# monthlyincome = float(input('enter your monthly income'))
# creditscore = float(input('enter your credit score'))
# if not (age >= 21 and age <= 60):
#     print('invalid age')
# elif not monthlyincome >= 30000:
#     print('invalid income')
# elif not creditscore >= 700:
#     print('invalid creditscore')
# else:
#     print('loan approved')




# salary = float(input('enter salary'))
# year = int(input('enter your year of service'))
# if year > 5:
#     bonus= (5/100)*salary
#     print('your bonus is:', bonus)
# else:
#     print('no bonus')




