# WAP to get minimum number of notes for that amount
#Take input

a=int(input('Enter amount:'))

#perform operations

note2000=a//2000             #1000//2000=0
a=a%2000                     #1000%2000

note500=a//500
a=a%500

note200=a//200
a=a%200

note100=a//100
a=a%100

note50=a//50
a=a%50

note20=a//20
a=a%20

note10=a//10
a=a%10

notes=note2000+note500+note200+note100+note50+note20+note10
print(notes)
