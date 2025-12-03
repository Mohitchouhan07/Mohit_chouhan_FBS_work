# Percentage calculate for five subjects

#Take input

sub1 = float(input('Enter marks for subject 1:'))
sub2 =float(input('Enter marks for subject 2:'))
sub3 =float(input('Enter marks for subject 3:'))
sub4 =float(input('Enter marks for subject 4:'))
sub5 =float (input('Enter marks for subject 5:'))

Total_marks=float(input('Enter total marks:'))

#perform operation

Obtained_marks=sub1+sub2+sub3+sub4+sub5

percentage =(Obtained_marks /Total_marks)*100

#display result
print('percentage is:',percentage)