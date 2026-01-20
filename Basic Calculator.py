def menu():
    print("------Basic Calculator-----")
    print("1.Addition")
    print("2.subtration")
    print("3.multiplication")
    print("4.Division")
    print("5.Exit")

while True:
    menu()

    choice=int(input("Enter your choice:"))

    if choice==1:
        a=float(input("Enter the first number:"))
        b=float(input("Enter the second number:")) 
        print("Result:",a+b)
    elif choice==2:
        a=float(input("Enter the first number:"))
        b=float(input("Enter the second number:")) 
        print("Result:",a-b)
    elif choice==3:
        a=float(input("Enter the first number:"))
        b=float(input("Enter the second number:")) 
        print("Result:",a*b)
    elif choice==4:
        a=float(input("Enter the first number:"))
        b=float(input("Enter the second number:")) 
        print("Result:",a/b)
    elif choice==5:
        print("Exiting.....")
    
        break
    else:
        print("Invalid choice!!!!!")
    







