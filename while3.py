'''n=int(input("Natural numbers"))
sum=0
i=1
while i<=n:
    sum=sum+i
    i=i+1
    print(sum)'''

n=int(input("Natural numbers"))
i=1
sum=0
while i<=n:
    sum+=i
    i+=1
print("Sum:",sum)
