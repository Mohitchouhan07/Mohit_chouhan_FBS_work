# To convert time from hours,minutes and seconds into seconds
#Take input 
hours=float(input('Enter no. of hours:'))
minutes=float(input('Enter no.of minutes:'))
seconds=float(input('Enter no. of seconds'))

#perform operations
hours=hours*60*60
minutes=minutes*60
seconds=seconds*1

Total_seconds=hours+minutes+seconds
#display result
print('total sconds are:',Total_seconds)
