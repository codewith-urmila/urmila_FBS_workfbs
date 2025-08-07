num=int(input("enter a three digit number :"))
 
if(num>100 and num<999):
    third=num%10
    num=num//10
    second=num%10
    first=num//10
    if(first==second*2 and third/2==first):
       print("Yes , You have done it.")
    else:
       print("Please try next time.")

else:
   print("Enter three digit number ")


 
