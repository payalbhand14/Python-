CheckOdd = lambda No : True if No % 2 != 0 else False

def main():
    no = int(input("Enter number :"))
    Result = CheckOdd(no)

    if(Result == True):
        print("Odd number")
    else: 
        print("Even Number")
    

if __name__ == "__main__":
    main()   