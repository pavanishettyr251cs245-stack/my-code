a=float(input("Enter a number:"))
b=float(input("Enter another number:"))
choice=input("Enter any operation:")
if choice=="+":
   print(a+b)
elif choice=="-":
   print(a-b)
elif choice=="*":
   print(a*b)
elif choice=="/":
   if b!="0":
      print(a/b)
   else:
      print("Operation not possible")
else:
   print("Invalid input")
      
