# To find roots for quadratic equations

#Take input 

a=int(input('Enter the value for a:'))
b=int(input('Enter the value for b:'))
c=int(input('Enter the value of c:'))

# The expression for q.e is  ax**2+bx+c=0

#perform operations 

p=(b**2-(4*a*c))
q=-b+(p)**(1/2)
x1=q/(2*a)

r=-b-(p)**(1/2)
x2=r/2*a

# display result

print('First root for given eqation is:',x1)
print('Second root for given equation is:',x2)
