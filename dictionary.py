set1 = {'a','b','c','e','f'}
set2 = {'a','c'}
set3 = {"False", "True","Hi","Good Morning"}
print(set1)
print(set2)
print(set3)
A = set1.union(set2)
z= set2.issubset(set1)
print(z)
l = set1.difference(set2)
print(l)

for y in set1:
    print(y)
