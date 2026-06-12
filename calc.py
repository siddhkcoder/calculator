
class calc:
    def  add(self,first,second):
        return second + first
    
    def multi(self,first,second):
        return first * second
    
    def div(self,first,second):
        if(second==0):
            print("Cannot  divid by Zero")
            return
        return first/second
    
    def  diff(self,first,second):
        return first - second
    
x = calc()

while True:

    print("\n1.Add\n","2.Difference\n","3.Multiply\n","4.Division\n","5.Exit\n")
    ch = str(input("Enter the choice(1-5)  - "))
    match ch:
        case "+":
            a = float(input(("Enter the first Number  -  ")))
            b = float(input(("Enter the second Number  -  ")))

            print("Addition - ",x.add(a,b))
        case "-":
            a = float(input(("Enter the first Number  -  ")))
            b = float(input(("Enter the second Number  -  ")))

            print("Difference - ",x.diff(a,b))
        case "*":
            a = float(input(("Enter the first Number  -  ")))
            b = float(input(("Enter the second Number  -  ")))
            print("Multiplication - ",x.multi(a,b))
        case "/":
            
            a = float(input(("Enter the first Number  -  ")))
            b = float(input(("Enter the second Number  -  ")))

            print("Division - ",x.div(a,b))
        case 5:
            print("Exist\n")    
            break
        case _:
            print("Invalid\n")
    



