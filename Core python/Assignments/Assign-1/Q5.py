# To calculate compound interest

#Take input

Principle=float(input('Enter the principle amount:'))
r=float(input('Enter the rate of interest:'))
Time=float(input('Enter the time of interest:'))
n=float(input('Number of times the interest compunded in a year:'))


#perform operations
a=n*Time
c=(1+(r/n))**a

total_amount=Principle *c

Compound_interest=total_amount-Principle

#display result

print('compund interest is:',Compound_interest)