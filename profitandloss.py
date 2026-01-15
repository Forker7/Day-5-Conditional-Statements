cp = int(input("Enter the CP: "))
sp = int(input("Enter the SP: "))

if sp>cp:
    p = sp-cp
    print("The Profit is ",p)
elif sp<cp:
    l = cp-sp
    print("The loss is",l)

else:
    print("The Profit is 0 and loss is 0")

