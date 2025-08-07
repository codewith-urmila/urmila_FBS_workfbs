#    * * * * *  
#          *    
#        *
#      *
#    * * * * * 

#for specific row and column

# for i in range(1,6):
#     for j in range(1,6):
#         if(i==1 or i==5 or i+j==6 ):
#           print("*",end=" ")
#         else:
#            print(" ",end=" ")
#     print(" ")

# rows and c by user


row=int(input("Enter row : "))
c=int(input("enter c : "))
for i in range(1,row+1):
    for j in range(1,c+1):
        if(i==1 or i==c or j==row+1-i ):
          print("*",end=" ")
        else:
           print(" ",end=" ")
    print(" ")