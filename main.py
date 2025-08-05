num=int(input("Enter a number to be checked:"))
flag=False
if num>1:
    # check for factors
    for i in range(2,num):
        if(num%i)==0:
            flag=True

if flag:
    print(num,"is not a prime")
else:
    print(num, "is a prime number")