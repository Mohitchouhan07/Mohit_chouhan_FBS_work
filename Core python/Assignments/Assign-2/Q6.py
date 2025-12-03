# To calculate allowance of basic salary
#Take input

basic=int(input('Enter basic salary:'))

#perform operations

da10pc= (10/100)*basic
ta12pc =(12/100)*basic
hra15pc =(15/100)*basic

total=da10pc+ta12pc+hra15pc
print(total)
total_salary=basic+total

print(f'Total salary of basic salary {basic} is {total_salary}')