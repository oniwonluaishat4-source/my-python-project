#Write a loop that calculates the sum of numbers from 1 to 100.
total = 0
index = 0
while index <= 100:
    total = total + index
    index = index + 1
print ("The sum of a number is : ",total)


#Print all even numbers between 1 and 50 using a `for` loop.
total = 0
for i in range(1,101):
    total += i
    print ("current total:", total)
print ("The sum of number from 1 to 100 is:", total)
   

#Print all even numbers between 1 and 50 using a `for` loop.
for i in range(0, 50, 2):
    print (f"Even numbers between 1 to 50: {i}")
    
 

#Take a number like 12345 and print it backwards using a `while` loop
num = 12345
reversed_number = 0
 
while num != 0:
     digit = num % 10
     reversed_number = reversed_number *10 +digit
     num = num // 10
print("reversed_number : ", reversed_number)
     
    
#Take a number like 12345 and print it backwards using a `while` loop
num = int(input("enter a number of rows:"))
row = 0
while row<num:
    space = num-row-1
    while space>0:
        print(end=" ") 
        space = space-1
    star = row+1
    while star>0:
        print("*",end=" ") 
        star = star-1
    row = row+1
    print()