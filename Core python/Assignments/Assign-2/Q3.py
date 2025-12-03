# convert feet and inche into meter and centimeter
#1 feet =12 inch 
#1 meter=39.37 inches
#1 inch =2.54cm

f=float(input('Enter no. of feet:'))
inch=float(input('Enter no. of inches:'))

inches=f*12
total_inches=inches+inch

meter=total_inches//39.37
print('in meters is:',meter)

meter=total_inches%39.37
cm=meter*2.54
print('in cm is:',cm)
