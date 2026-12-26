#serial proceassing 

def Add(A,B):
    Ans = A+B
    print("Addition is : ",Ans)

def Sub(A,B):
    Ans = A-B
    print("Substraction is : ",Ans)

def main():
    print("Main thread started")

    Add(11,10)
    Sub(11,10)

    print("Main thread terminated")

if __name__ == "__main__":
    main()        