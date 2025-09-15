num=int(input("enter a number: "))
temp = num
count = 0
while temp > 0:
    temp //= 10
    count=count+1
print("total number of digits",count)