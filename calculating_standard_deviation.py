I = input()
Data = list(map(int , I.split()))
Data.sort()
A = sum(Data)
L = len(Data)
ß = A/L

d = list()
for j in Data :
    i= ß - j
    d.append(i)
           
W = list()           
for s in d :
    p = s*s
    B = W.append(p)
    
variance = sum(W)/len(Data)
standard_deviation = variance**0.5
print('calculated standard deviation : ' , standard_deviation)