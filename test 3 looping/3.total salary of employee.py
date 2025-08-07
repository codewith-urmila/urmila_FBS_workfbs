n=int(input("Enter a value of n : "))
sum=0
for i in range(1,n+1):
    salary=int(input("Enter a salary of employee : "))

    if(salary<20000):
        da=(10*salary)/100
        ta=(12*salary)/100
        hra=(15*salary)/100
        total=salary+da+ta+hra
        print("Total salary of person ",i,"is : ",total)
        sum+=total
    else:
        

        if(salary>20000):
         da=(15*salary)/100
         ta=(18*salary)/100
         hra=(20*salary)/100
         total=salary+da+ta+hra
         print("Total salary of person ",i,"is : ",total)
         sum+=total
print()
print("Total salary of ",n, "employee is ",sum)