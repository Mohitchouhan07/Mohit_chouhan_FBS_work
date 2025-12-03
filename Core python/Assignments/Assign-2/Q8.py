# swapping using third variable
#Take input

x=float(input('Enter the value of x:'))
y=float(input('Enter the value of y:'))
z=0
print(f'Before swapping- x : {x} & y : {y}' )

z=x
x=y
y=z

print(f'After swapping- x : {x} & y : {y}')
