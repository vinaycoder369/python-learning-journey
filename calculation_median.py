t = input().split()
O = list(t)
O.sort()
P = map(int , O)
p = tuple(P)
Length = len(p)
C = int((len(p) + 1)/2)
if len(p)%2 != 1 :
    print((p[C-1] + p[C])/2)
    
else :
    print(p[C-1])
