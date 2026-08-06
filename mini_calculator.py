a = int(input())
o = input()
b = int(input())

match o :
    case "+" :
        print(a+b)
        
    case "-" :
       print(a-b)
       
    case "*" :
       print(a*b)
       
    case "/" :
       print(a/b)
       
    case "//" :
       print(a//b)
       
    case "%" :
       print(a%b)
       
    case "**" :
       print(a**b)   
       
    case _:
       print('invalid operator')
              
print('thanks for using calculator')