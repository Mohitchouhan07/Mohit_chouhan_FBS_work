# To find quotient and remainder of two number

#Take input

Divident=int(input('Enter the value of divident:'))
Divisor=int(input('Enter the value of divisor:'))

#for Quotient -floor division
Quotient=Divident//Divisor

#for remainder -modulus operator
Remainder=Divident%Divisor

#Display result

print('The quotient of these two number is:',Quotient)
print('The remainder of these two number is:',Remainder)