d={"a":1,"b":4}
d1={}
print(d)
print(d1)
d2={}
d2["yes"]=1
d2["no"]=2
print(d2)
d3={"red":4,"black":6}
print(d3["red"])
print(d3["black"])
d4={"mango":4,"berry":6}
print(d4.get("berry"))
print(d4.get("banana"))
print("apple" in d4)
for key in d4:
    print (key)    
for key,value in d4.items():
    print(key,value)
a="coconut"
count={}
for ch in a:
    count[ch]=count.get(ch,0)+1
print(count)
print(sum(d4.values()))
print(d4.values())
print(d4.keys())
d6={"u":1,"t":6,"a":3}
print(dict(sorted(d6.items())))
d7={"b":21}
d6.update(d7)
print (d6)
print(d6==d7)
print(min(d6,key=d6.get))
print(len(d6))
print(list(d6.items()))
d15={"a":4,"b":8}
print(set(d15.values())) 