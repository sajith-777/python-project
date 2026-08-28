n=int(input("enter num"))
a=[]
for i in range(n):
    i=int(input("enter num"))
    a.append(i)
sum=0
for i in a:
    sum+=i
print(sum)