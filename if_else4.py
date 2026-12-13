Age = int(input("Enter yor age :"))

if((Age >= 0) and (Age <= 10)):
    print("Ticket price : free")
elif((Age >= 11) and (Age <= 40)):
    print("Ticket price : 1000")
elif((Age >= 41) and (Age <= 65)):
    print("Ticket price : 700")    
else:
    print("Ticket price : 500")


