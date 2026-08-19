unit = int(input("Enter units: "))

if unit <= 100:
    print("Total Bill = ", unit * 10)
elif unit <= 200:
    print("Total Bill =", unit * 15)
elif unit <= 300:
    print("Total Bill = ", unit * 20)
else:
    print("Total Bill = ", unit * 25)            