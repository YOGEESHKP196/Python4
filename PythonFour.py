# Tuple and Set Datatype
a=(1,2,3,4,5)
print(a)

print(type(a))

a1 = {1,2,3,4,5}
print(a1)

print(type(a1))

a1.add(6)
print(a1)

a1.remove(3)
print(a1)

b1={5,6,2,3,5}
b2={1,2,3,4,7}
c=b1.union(b2)
print(c)

c1=b1.intersection(b2)
print(c1)

