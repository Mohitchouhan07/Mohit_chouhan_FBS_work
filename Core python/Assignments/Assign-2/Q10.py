# To reverse three digit number
#Take input

num=int(input('Enter the number:'))

#perform operations
hundreds=num//100
tens=(num//10)%10
ones=num%10

reverse=(ones*100)+(tens*10)+(hundreds*1)

print(f'The reverse of {num} is {reverse}')