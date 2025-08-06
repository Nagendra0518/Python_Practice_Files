
a = 0
b = 1
c = 0
l1 = []
while c < 10 :
#     print(a,end=" ")
    l1 = l1 + [a]
    a,b = b,a+b
    c = c + 1
print(l1)