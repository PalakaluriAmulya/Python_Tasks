class Calculator:
    def add(self,*args):
        return sum(args)
    def subtraction(self,a,b):
        return a-b
    def multiplication(self,a,b):
        return a*b
    def division(self,a,b):
        if b==0:
            return "Error: Division by zero is not allowed."
        else:
            return round(a/b,3)
    def power(self,a,b):
        return a**b
    def square_root(self,a):
        if a<0:
            return "Error: Square root of a negative number is not defined."
        else:
            return round(a**0.5,3)
n=Calculator()
choice=int(input("Enter your choice: \n 1.Addition\n 2.Subtraction\n 3.Multiplication\n 4.Division\n 5.Power\n 6.Square Root: \n Enter the number corresponding to the operation you want to perform: "))
if choice==1:
    input_numbers=input("Enter numbers to add separated by space: ")
    numbers=list(map(float, input_numbers.split()))
    print("Addition Result:", n.add(*numbers))
elif choice==2:
    a=float(input("enter 1st number: "))
    b=float(input("enter 2nd number: "))
    print("Subtraction Result:", n.subtraction(a,b))
elif choice==3:
    a=float(input("enter 1st number: "))
    b=float(input("enter 2nd number: "))
    print("Multiplication Result:", n.multiplication(a,b))
elif choice==4:
    a=float(input("enter 1st number: "))
    b=float(input("enter 2nd number: "))
    print("Division Result:", n.division(a,b))
elif choice==5:
    a=float(input("enter 1st number: "))
    b=float(input("enter 2nd number: "))
    print("Power Result:", n.power(a,b))
elif choice==6:
    a=float(input("enter a number: "))
    print("Square Root Result:", n.square_root(a))
else:
    print("Invalid choice. Please select a valid operation.")