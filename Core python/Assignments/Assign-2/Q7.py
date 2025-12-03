# sum of three digit number
#Take input 

num=int(input('Enter the three digit number:'))
temp=num

#perform operations

d1=num%10
num=num//10


d2=num%10
num=num//10


d3=num%10
num=num//10


sum=d1+d2+d3
print(f'Sum of {temp} digits is {sum}')
