start=int(input("Enter a starting number : "))
end=int(input("Enter a stopping number  : "))

def factorial(start,end):
   if start >end:
     return ""
   else:
     
     fact=1
     for i in range(1,start+1):
      fact=fact*i

     print(start,"=",fact)
     factorial(start+1,end)
factorial(start,end)





