d = input().split()
numbers = map(int , d)
count = len(d)
total = sum(numbers)
mean = total/count
print('calculated mean :'  , mean)