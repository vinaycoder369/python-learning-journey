print("==========WELCOME TO MY MINI CALCULATOR========== \n\n")
print('1.Simple Calculator \n2.continuous adding')

def mini_calculator() :        
    try :
        a = int(input('Enter 1st number : '))
        o = input('use the mathematical operation : ')
        b = int(input('Enter 2nd number : '))
    
        match o :
            case "+" :
                print(a+b)
                
            case "-" :
               print(a-b)
               
            case "x" :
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
           
    except ZeroDivisionError :
        print('cannot divide by zero')
        
    except ValueError :
        print('Please enter valid number')

def decide_category() :
    dc = input("Choose option number to use mini calculator :- ")

    if dc == '1' :
        mini_calculator()
        
    else :
        A = input('Enter your number to sum the items : ')
        numbers = map(int , A.split())
        
        total = sum(numbers)
         
        print('your result : ' , total )  
        
decide_category()
    

def check() :
    
    Reuse = input('Reusing the calculator? '  )   
    
    if Reuse == "yes" :
            while Reuse == 'yes' :
                
                    decide_category()
                    
                    Reuse = input('Reusing the calculator? '  )   
                    print('=====Thanks for using our mini calculator=====')
                              
check()              