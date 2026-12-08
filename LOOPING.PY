#while loop

#REQUIREMENTS:0 1 1 2 3 5 8 13 ...<=50

a = 0
b = 1

while a < 50:
    print(a,end=' ')
    c = a + b
    a = b
    b = c

#REQUIREMENTS:1 1 2 3 3 5 4 7 5 9 6 11... <=50

count1 = 1
count2 = 1

while count1 <= 50:
    print(count1,' ',count2,' ',end=' ')
    count1 +=1
    count2 +=2
    
#while loop for print 1 to 10

count = 1

while count <=10:
    print(count)
    count += 1
    
    
#while loop for print 10 to 1

count = 10

while count >=1:
    print(count)
    count -= 1