# To convert days into years,weeks and day

#Take input

days=int(input('Enter days:'))

#perform operation

years=days//365    #floor division
print('years',years)
days=days%365      #modulus 


weeks=(days//7)
print('weeks:',weeks)
days=days%7

days=days//1
print ('days',days)