#To calculate selling price of book based on cost price and discount
#Take input

costprice=int(input('Enter cost price of book:'))
discount=int(input('Enter discount on book:'))

discount=(discount/100)*costprice

costprice=costprice-discount
print('cost price with discount',costprice)

selling_price=costprice+discount+discount
print('selling price without discount',selling_price)

selling_price=costprice+discount
print('selling price with discount',selling_price)