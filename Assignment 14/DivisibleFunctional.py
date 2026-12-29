Divide = lambda No : True if No % 5 == 0 else False

def main():
    no = int(input("Enter number :"))
    Result = Divide(no)

    if(Result == True):
        print("Divisible by 5")
    else:
        print("Not Divisible by 5")    
    

if __name__ == "__main__":
    main()