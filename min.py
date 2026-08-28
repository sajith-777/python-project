import array
n=int(input())
a=array.array('i')
for i in range(n):
    data=int(input())
    a.append(data)
deva=a[0]
for n in a:
    if n<deva:
        deva=n
print("minimum is",deva)