#python Demo.py -h  -> help
#pyhton Demo.py -u  -> usage
import sys

def main():
    if(len(sys.argv)==1):
        print("Unable to proceed")
        print("Use --h for getting help")
        print("Use --u for grtting the usage of automation script")
        return
    
    if(len(sys.argv)==2):
        if(sys.argv[1]=="--h" or sys.argv[1]=="--H"):
            print("For division enter 2 numbers seprated by space")
            print(f"Example :python {sys.argv[0]} 21 7")
            return
        
        elif(sys.argv[1]=="--u" or sys.argv[1]=="--U"):
            print(f"Usage :python {sys.argv[0]} 21 7")
            print("First argument : Any integer")
            print("Second argument : Any integer")
            return
        
        else:
            print("Invalid flag : use either --h or --u")
            return

    if(len(sys.argv)!=3):
        print("Invalid number of arguments")
        return

    print("-"*40) 
    print("----- Marvellous Automation System -----")
    print("-"*40) 

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is :",Ans)

    print("-"*40) 
    print("-------------- Thank You ---------------")
    print("-"*40)

if __name__ == "__main__":
    main();    