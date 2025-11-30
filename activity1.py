def customeramountdue(billamount,payedamount):
    result=billamount-payedamount
    return result

num1=int(input("Enter the bill amount"))
num2=int(input("Enter the payed amount"))
print(f"The customer due amount is {customeramountdue(num1,num2)}")