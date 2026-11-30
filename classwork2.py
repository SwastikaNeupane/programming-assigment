noodles_quantity =3
juice_quantity = 2
biscuit_quantity = 1
noodles_price = 25
juice_price = 80
biscuit_price = 120
noodlestotal = noodles_quantity * noodles_price 
juicetotal = juice_quantity * juice_price 
biscuittotal = biscuit_quantity * biscuit_price
grandtotal = noodlestotal+juicetotal+biscuittotal
print('the total price is', grandtotal)
customermoney = int(input('enter ur money'))
print('does customer has? ', customermoney == 500)
remainingmoney = customermoney - grandtotal
print('remaining money is', remainingmoney)
customerneed = grandtotal - customermoney
print('customer needs', customerneed)


# pythonmarks = 75
# mathmarks = 65
# databasemarks = 80
# networkingmarks = 45
# total = pythonmarks + mathmarks+ databasemarks + networkingmarks
# print('total is', total)
# average = total/4
# print('average is', average)
# print('is average greater than 40', average>=40)
# print('has student scored more than 70 in py', pythonmarks > 70)
# print('has student scored more than 50 in networking', networkingmarks > 50)


# numberofchoco = 97
# numberofstudent = 12
# chocolatereceived = 97 % 12
# print(chocolatereceived)
# chocolateremaining = numberofchoco-chocolatereceived
# print(chocolateremaining)

# stored_username = 'ram'
# stored_password = 'python123'
# username = input('enter username')
# password = input('enter password')
# print('are both correct',\
#       stored_password ==password and stored_username == username)
# print('is username incorrect',\
#       stored_username != username)
# print('is password incorrect',\
#       stored_password != password)



# shoppingamount = int(input('enter shopping amount'))
# discount = shoppingamount >= 5000
# print('eligible for discount')
# delivery = shoppingamount >= 2000
# print('free delivery')
# membership = input('do u have it? (yes/no:)')
# print('additonal benefit',\
#       membership == 'yes')
# benefit = discount or delivery or membership=='yes'

# registered_users = ['ram','sita','hari','gita']
# username = input('enter a username')
# if username in registered_users:
#     print('user already exist')
# else:
#     print('username available')

# numberofstu= 52
# student_in_each = 3
# benches_full = 52 //3
# print(benches_full)
# leftover = 52 % 3
# print(leftover)
# additional_stu = 3 - leftover
# print(additional_stu)

# momopr = 150
# pizzapr = 400
# cokepr = 80
# momoqn = 4
# pizzaqn = 2
# cokeqn = 3
# momo_total= momopr *momoqn
# pizza_total = pizzapr * pizzaqn
# coke_total = cokepr * cokeqn
# total = momo_total + pizza_total + coke_total
# if total > 1000:
#     discount = (10/100)*total
#     subtotal = total - discount
#     vat = (13/100)*subtotal
#     subtotal1 = subtotal + vat
#     pph = subtotal1 /3
#     print(f'pph: {pph} ')
# else:
#     vat2 = (13/100)*total
#     subtotal2 = total + vat2
#     pph = subtotal2 /3
#     print(f'pph: {pph} ') 

# if cokeqn > 0:
#     print('customer ordered coke')
# else:
#     print('customer did not order coke')
# cashuserhas = int(input('enter ur cash'))
# if cashuserhas >= subtotal1:
#     print('user has enough money')
# else:
#     print('user dont have enough money')
# ppph = 1001 /3
# print('each person pays',ppph)        
