CheckEven = lambda No : True if No % 2 == 0 else False

def main():
    no = int(input("Enter number :"))
    Result = CheckEven(no)

    if(Result == True):
        print("Even number")
    else: 
        print("Odd MNumber")    
    

if __name__ == "__main__":
    main()  