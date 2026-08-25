#calclating mode
i = input()
data = list(map(int , i.split()))
data.sort()
mode = max(data, key=data.count)
print('calculate mode : ' , mode)

