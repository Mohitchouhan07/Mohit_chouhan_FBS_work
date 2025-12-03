# To calculate simple interest

#Take input

Principle=int(input('Enter the principle amount:'))
Rate=int(input('Enter the rate of interest:'))
Time=int(input('Enter the time of interest:'))

#perform operation 

Simple_interest=(Principle*Rate*Time)/100

#display result
print('simple interest is:',Simple_interest)