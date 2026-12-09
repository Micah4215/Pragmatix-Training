#lEETcODE 2520

num=int(input("Enter a number: "))
count=0
temp=num
while num>0:
    lastDigit=num%10
    if temp%lastDigit == 0:
        count+=1
    num//=10
print(count)